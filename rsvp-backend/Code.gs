/**
 * E & L Wedding — RSVP backend (Google Apps Script)
 * ---------------------------------------------------------------------------
 * Bind this to YOUR EXISTING guest-list spreadsheet (Extensions ▸ Apps Script
 * from inside that sheet). It reads the guest tab in place — there is no
 * second copy of the guest list to keep in sync, and nothing about your
 * guests ever goes into the website repo, which is public.
 *
 * WHAT IT READS
 *   Your guest tab, found automatically by looking for a header row with a
 *   "Group ID" cell. Columns are matched by header name, so you can move them
 *   around. Expected headers: Main, Group ID, Email, Child?, Drinker?,
 *   Friend Only Events, Host, Group.
 *
 *   A blank Group ID means "same party as the row above" — which is how your
 *   sheet is already filled in. 135 people resolve to 72 parties that way.
 *   The first person in each party is its leader.
 *
 * WHAT IT WRITES (new tabs, in this same spreadsheet — your columns untouched)
 *   RSVP Responses  append-only log, one row per guest per submission.
 *                   Nothing here is ever edited or deleted, so you can always
 *                   see what was said and when, even after a party is reopened.
 *   RSVP Latest     one row per guest, the current answer. Read this for
 *                   headcounts.
 *   RSVP Parties    one row per code: locked, when it was submitted, count.
 *                   To let a party RSVP again, clear the LOCKED cell.
 *
 * DEPLOY
 *   Deploy ▸ New deployment ▸ Web app ▸ Execute as: Me ▸
 *   Who has access: Anyone ▸ copy the /exec URL into js/config.js (ENDPOINT).
 *   After editing this file: Deploy ▸ Manage deployments ▸ pencil ▸
 *   Version: New version ▸ Deploy. The URL stays the same.
 */

/* Bump this whenever you change this file. Then open your /exec URL with
 *   ?action=version
 * and you can see at a glance which version is actually deployed — the
 * commonest failure here is editing the script, saving, and never pushing a
 * new version, so the old code keeps serving under the same URL. */
var SCRIPT_VERSION = 'v7 — shared password retired';

var CONTACT_EMAIL = 'elizakeale@gmail.com';

// Guest-facing copy, kept together so it reads as one voice.
var MSG_LOCKED    = 'This party has already RSVP\u2019d, please message Eliza & Lucas at '
                  + CONTACT_EMAIL + ' to change your response.';
var MSG_NOT_FOUND = 'This code is not valid, please check spelling and use all caps.';

// The shared password is RETIRED for phase 2: it used to show the whole,
// unfiltered itinerary, and 'rockpiles' is now a public hotel/rental-car
// discount code, so it must never open anything. Leave this empty. (If you ever
// need a back door again, set a NEW word that appears nowhere on the site.)
var MASTER_PASSWORD = '';
function isMaster_(code) { return !!MASTER_PASSWORD && key_(code) === key_(MASTER_PASSWORD); }

/* A code you can use over and over while testing.
 *
 * It is not in the guest list, it never locks, and submitting it writes
 * nothing to any tab — so you can run the whole flow as many times as you
 * like without leaving rows to clean up or burning a real party's one RSVP.
 * It sees the full itinerary, so you can check every event renders.
 *
 * Set it to '' before you send codes out, and redeploy. */
var TEST_CODE = 'TESTME';

var TEST_PARTY = {
  code: TEST_CODE,
  leader: 'Test Leader',
  guests: [
    { id: 'test|leader',    name: 'Test Leader',       child: '' },
    { id: 'test|plusone',   name: 'Test Plus-One',     child: '' },
    { id: 'test|longname',  name: 'Testasaurus Rex-Hyphenated', child: '' },
    { id: 'test|child',     name: 'Test Child',        child: 'Yes' }
  ]
};

function isTest_(code) { return !!TEST_CODE && key_(code) === key_(TEST_CODE); }

var ITINERARY_TAB = 'Itinerary';

var RESPONSES_TAB = 'RSVP Responses';
var LATEST_TAB    = 'RSVP Latest';
var PARTIES_TAB   = 'RSVP Parties';

// Header cell that identifies your guest tab. Change only if you rename it.
var CODE_HEADER = 'group id';


/* ---------------------------------------------------------------- helpers */

function ss_() { return SpreadsheetApp.getActiveSpreadsheet(); }

function norm_(v) { return String(v == null ? '' : v).trim(); }
function key_(v)  { return norm_(v).toLowerCase(); }

/* Google Sheets turns "Monday, October 18" into a Date (guessing the wrong
 * year) and "10 PM" into a time in 1899. The seed file pastes these as text so
 * it shouldn't happen — but if a cell is ever retyped by hand it will, and a
 * wrong date on the itinerary is worse than almost any other bug here. So the
 * day is printed without a year, which is how the design shows it anyway, and
 * a bare time is printed as a time. */
function dayText_(v) {
  if (Object.prototype.toString.call(v) !== '[object Date]') return norm_(v);
  return Utilities.formatDate(v, Session.getScriptTimeZone(), 'EEEE, MMMM d');
}

function timeText_(v) {
  if (Object.prototype.toString.call(v) !== '[object Date]') return norm_(v);
  return Utilities.formatDate(v, Session.getScriptTimeZone(), 'h:mm a');
}

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

function sheet_(name, headers) {
  var s = ss_().getSheetByName(name);
  if (!s) {
    s = ss_().insertSheet(name);
    s.appendRow(headers);
    s.setFrozenRows(1);
    s.getRange(1, 1, 1, headers.length).setFontWeight('bold');
  }
  return s;
}

/** Find the guest tab: the first sheet with a "Group ID" header cell. */
function guestSheet_() {
  var sheets = ss_().getSheets();
  for (var i = 0; i < sheets.length; i++) {
    var rows = sheets[i].getRange(1, 1, Math.min(10, sheets[i].getLastRow() || 1),
                                  sheets[i].getLastColumn() || 1).getValues();
    for (var r = 0; r < rows.length; r++) {
      for (var c = 0; c < rows[r].length; c++) {
        if (key_(rows[r][c]) === CODE_HEADER) {
          return { sheet: sheets[i], headerRow: r + 1 };
        }
      }
    }
  }
  throw new Error('No guest tab found — no sheet has a "Group ID" header.');
}

/**
 * Read the guest list into parties.
 * Blank Group ID continues the party above; first person in a party leads it.
 */
function loadParties_() {
  var found = guestSheet_();
  var values = found.sheet.getDataRange().getValues();
  var head = values[found.headerRow - 1].map(key_);

  function col(name) { return head.indexOf(name); }
  var cName  = col('main');
  var cCode  = col(CODE_HEADER);
  var cEmail = col('email');
  var cChild = col('child?');
  if (cName < 0 || cCode < 0) throw new Error('Guest tab needs "Main" and "Group ID" headers.');

  // Every other column is kept as a possible event gate. The Itinerary tab
  // names one of these headers in its `audience` cell — today only
  // "Friend Only Events" — and the event is shown to a party only if somebody in it
  // has a Yes there. Invitations therefore stay where you already manage
  // them: in the guest list, not in a second place that can disagree.

  var parties = {};   // code(lower) -> { code, leader, guests: [...] }
  var current = '';

  for (var r = found.headerRow; r < values.length; r++) {
    var name = norm_(values[r][cName]);
    if (!name) continue;                       // skip spacer rows

    var code = norm_(values[r][cCode]);
    if (code) current = code;                  // a code starts a new party
    if (!current) continue;                    // nothing above it yet

    var k = key_(current);
    if (!parties[k]) parties[k] = { code: current, leader: name, guests: [], invited: {} };
    parties[k].guests.push({
      id:    k + '|' + key_(name),             // stable across row reordering
      name:  name,
      child: cChild >= 0 ? norm_(values[r][cChild]) : '',
      email: cEmail >= 0 ? norm_(values[r][cEmail]) : ''
    });

    // A party is invited to something if ANY of its members is.
    for (var c = 0; c < head.length; c++) {
      if (key_(values[r][c]) === 'yes') parties[k].invited[head[c]] = true;
    }
  }
  return parties;
}

/**
 * The itinerary, from the Itinerary tab.
 * Columns: day | time | event | optional | audience | body | location | parking |
 *          transportation | directions | attire
 *
 * `audience` is blank (or "all") for events everyone sees, or the exact header
 * of a guest-list column — today only "Friend Only Events" — for ones that are not
 * for everybody. Nothing here is filtered in the browser: an event a party
 * isn't invited to never leaves this script, so it can't be found by reading
 * the page source.
 */
function loadItinerary_(party) {
  var sh = ss_().getSheetByName(ITINERARY_TAB);
  if (!sh) return [];
  var rng = sh.getDataRange();
  var values = rng.getValues();
  var rich = rng.getRichTextValues();
  if (values.length < 2) return [];

  // Hyperlinked words in a cell come through as [words](https://address), which
  // the page turns into a real link. Plain cells are returned as typed.
  function cell_(r, c) {
    if (c < 0) return '';
    var rt = rich[r][c];
    var runs = rt ? rt.getRuns() : [];
    var hasLink = runs.some(function (run) { return !!run.getLinkUrl(); });
    if (!hasLink) return norm_(values[r][c]);
    return norm_(runs.map(function (run) {
      var url = run.getLinkUrl();
      return url ? '[' + run.getText() + '](' + url + ')' : run.getText();
    }).join(''));
  }

  var head = values[0].map(key_);
  function col(n) { return head.indexOf(n); }
  // Accepts either header spelling for this one column, since it's been
  // renamed on the sheet from "Transportation" to "Getting there" -- this
  // way neither name nor a future switch back breaks the site.
  function colAny(names) {
    for (var i = 0; i < names.length; i++) {
      var idx = col(names[i]);
      if (idx >= 0) return idx;
    }
    return -1;
  }
  var cDay = col('day'), cTime = col('time'), cEvent = col('event');
  var cOpt = col('optional'), cAud = col('audience'), cBody = col('body');
  var cLoc = col('location'), cPark = col('parking');
  var cTrans = colAny(['getting there', 'transportation']);
  var cDir = col('directions'), cAttire = col('attire');

  var out = [];
  for (var r = 1; r < values.length; r++) {
    var name = norm_(values[r][cEvent]);
    if (!name) continue;

    var audience = cAud >= 0 ? key_(values[r][cAud]) : '';
    if (audience && audience !== 'all') {
      // party === null means the shared password was used: show everything.
      if (party && !party.invited[audience]) continue;
    }

    out.push({
      day:      cDay  >= 0 ? dayText_(values[r][cDay])  : '',
      time:     cTime >= 0 ? timeText_(values[r][cTime]) : '',
      name:     name,
      optional: cOpt  >= 0 ? key_(values[r][cOpt]) === 'yes' : false,
      body:     cell_(r, cBody),
      location: cell_(r, cLoc),
      parking:  cell_(r, cPark),
      transportation: cell_(r, cTrans),
      directions:     cell_(r, cDir),
      attire:         cell_(r, cAttire)
    });
  }
  return out;
}

/** code(lower) -> { locked: bool, row: n } */
function partyState_() {
  var s = sheet_(PARTIES_TAB, ['code', 'locked', 'submitted', 'attending', 'party size', 'note']);
  var v = s.getDataRange().getValues();
  var out = {};
  for (var i = 1; i < v.length; i++) {
    var c = key_(v[i][0]);
    if (c) out[c] = { locked: key_(v[i][1]) === 'yes', row: i + 1 };
  }
  return out;
}


/* -------------------------------------------------------------------- GET */

/** GET ?action=lookup&code=XXXX */
function doGet(e) {
  try {
    var action = (e && e.parameter && e.parameter.action) || 'lookup';
    var code = norm_(e.parameter.code);

    if (action === 'version') {
      return json_({ ok: true, version: SCRIPT_VERSION, testCode: TEST_CODE || null });
    }

    /* GET ?action=debug&code=XXXX
     *
     * Shows exactly what the server read for that code: which guest rows it
     * grouped together, and which "invited" flags came back true (and would
     * therefore unlock a friend-only event). Doesn't touch anything. Use this
     * instead of guessing when a party sees an event it shouldn't — it tells
     * you straight away whether the guest-list data is the problem or
     * whether the browser is testing under a different session than you
     * think (the itinerary page always uses whatever code got you PAST THE
     * GATE, never a code you've only typed into the RSVP form). */
    if (action === 'debug') {
      if (!code) return json_({ ok: false, error: 'Add &code=XXXX to the URL.' });
      var dbgParty = loadParties_()[key_(code)];
      if (!dbgParty) return json_({ ok: false, error: 'No party found for that code.' });
      return json_({
        ok: true,
        code: dbgParty.code,
        leader: dbgParty.leader,
        guestCount: dbgParty.guests.length,
        guestNames: dbgParty.guests.map(function (g) { return g.name; }),
        invited: dbgParty.invited,   // {} means not flagged for anything special
        note: 'invited being {} means the guest-list data is clean for this ' +
              'code. If the itinerary still shows friend-only events for it, ' +
              'the browser went through the gate with a different code (or ' +
              'the shared password) than the one you’re checking here.'
      });
    }

    /* The front door. Returns only whether the value is good and which kind
       it is — never the code list, and never anything about other parties. */
    if (action === 'auth') {
      if (!code) return json_({ ok: false });
      if (isMaster_(code)) {
        return json_({ ok: true, kind: 'master' });
      }
      if (isTest_(code)) return json_({ ok: true, kind: 'party', code: TEST_CODE });
      var p = loadParties_()[key_(code)];
      return p ? json_({ ok: true, kind: 'party', code: p.code })
               : json_({ ok: false });
    }

    /* The itinerary, filtered to this party before it leaves the server. */
    if (action === 'itinerary') {
      // No code, or a code that isn't a party, gets NOTHING: a blank code used
      // to mean "everything", which is how a stray password could show every
      // event. Only a real party (filtered), the test code or the optional
      // master (everything) get an itinerary.
      var forParty = null;
      if (!isMaster_(code) && !isTest_(code)) {
        forParty = code ? (loadParties_()[key_(code)] || null) : null;
        if (!forParty) return json_({ ok: false, error: MSG_NOT_FOUND });
      }
      return json_({ ok: true, events: loadItinerary_(forParty) });
    }

    if (action !== 'lookup') return json_({ ok: false, error: 'Unknown action.' });

    if (!code) return json_({ ok: false, error: 'Please enter your party code.' });

    if (isTest_(code)) {
      return json_({ ok: true, party: {
        code: TEST_PARTY.code,
        leader: TEST_PARTY.leader,
        guests: TEST_PARTY.guests.map(function (g) {
          return { id: g.id, name: g.name, child: g.child, attending: false, dietary: '' };
        })
      }});
    }

    var party = loadParties_()[key_(code)];
    if (!party) {
      return json_({ ok: false, error: MSG_NOT_FOUND });
    }

    var state = partyState_()[key_(code)];
    if (state && state.locked) {
      return json_({
        ok: false,
        locked: true,
        error: MSG_LOCKED
      });
    }

    return json_({
      ok: true,
      party: {
        code: party.code,
        leader: party.leader,
        greeting: 'Found you — ' + party.leader + '’s party.',
        guests: party.guests.map(function (g) {
          return { id: g.id, name: g.name, child: g.child, attending: false, dietary: '' };
        })
      }
    });
  } catch (err) {
    return json_({ ok: false, error: 'Server error: ' + err });
  }
}


/* ------------------------------------------------------------------- POST */

/** POST { code, songs, guests: [ { id, attending, dietary } ] } */
function doPost(e) {
  var lock = LockService.getScriptLock();
  try {
    lock.waitLock(25000);

    var body = JSON.parse(e.postData.contents);
    var code = norm_(body.code);
    if (!code || !body.guests || !body.guests.length) {
      return json_({ ok: false, error: 'Nothing to save.' });
    }

    if (isTest_(code)) {
      // Behaves exactly like a real submission to the browser, and touches
      // nothing — that is the whole point of the test code.
      var fake = (body.guests || []).filter(function (g) { return g.attending; });
      return json_({ ok: true, attending: fake.length });
    }

    var party = loadParties_()[key_(code)];
    if (!party) return json_({ ok: false, error: MSG_NOT_FOUND });

    // Re-check the lock INSIDE the lock: two people submitting the same code
    // at once must not both get through.
    var states = partyState_();
    var state = states[key_(code)];
    if (state && state.locked) {
      return json_({ ok: false, locked: true, error: MSG_LOCKED });
    }

    var valid = {};
    party.guests.forEach(function (g) { valid[g.id] = g.name; });

    var now = new Date();
    var responses = sheet_(RESPONSES_TAB,
      ['timestamp', 'code', 'leader', 'guest', 'attending', 'dietary']);
    var latest = sheet_(LATEST_TAB,
      ['code', 'leader', 'guest', 'attending', 'dietary', 'updated']);

    var latestValues = latest.getDataRange().getValues();
    var index = {};
    for (var i = 1; i < latestValues.length; i++) {
      index[key_(latestValues[i][0]) + '|' + key_(latestValues[i][2])] = i + 1;
    }

    var attending = 0;
    body.guests.forEach(function (g) {
      var id = norm_(g.id);
      if (!valid.hasOwnProperty(id)) return;          // ignore anything not on the list
      var name = valid[id];
      var yes = g.attending ? 'Yes' : 'No';
      if (g.attending) attending++;
      var diet = norm_(g.dietary).slice(0, 500);

      responses.appendRow([now, party.code, party.leader, name, yes, diet]);

      var k = key_(party.code) + '|' + key_(name);
      if (index[k]) {
        latest.getRange(index[k], 1, 1, 6)
              .setValues([[party.code, party.leader, name, yes, diet, now]]);
      } else {
        latest.appendRow([party.code, party.leader, name, yes, diet, now]);
        index[k] = latest.getLastRow();
      }
    });

    // Lock the party. Clearing the LOCKED cell in RSVP Parties reopens it.
    var parties = sheet_(PARTIES_TAB,
      ['code', 'locked', 'submitted', 'attending', 'party size', 'note']);
    // Song requests (optional, one box per party) live in column G.
    var songs = norm_(body.songs).slice(0, 500);
    if (parties.getRange(1, 7).getValue() === '') parties.getRange(1, 7).setValue('song requests');
    var row = [party.code, 'YES', now, attending, party.guests.length, '', songs];
    if (state) {
      parties.getRange(state.row, 1, 1, row.length).setValues([row]);
    } else {
      parties.appendRow(row);
    }

    return json_({ ok: true, attending: attending });
  } catch (err) {
    return json_({ ok: false, error: 'Server error: ' + err });
  } finally {
    try { lock.releaseLock(); } catch (ignored) {}
  }
}


/* ------------------------------------------------------------------ check */

/**
 * Run this once from the editor (Run ▸ checkGuestList) before you go live.
 * It reads the guest tab and logs what the site will actually see, plus the
 * things worth fixing: parties whose leader has no email can't be sent a code.
 */
function checkGuestList() {
  var parties = loadParties_();
  var codes = Object.keys(parties);
  var people = 0, noEmail = [];
  codes.forEach(function (k) {
    people += parties[k].guests.length;
    if (!parties[k].guests[0].email) noEmail.push(parties[k].code);
  });
  Logger.log('%s people in %s parties', people, codes.length);
  Logger.log('Leaders with no email (%s): %s', noEmail.length, noEmail.join(', '));
  var locked = partyState_();
  Logger.log('Parties already locked: %s',
             Object.keys(locked).filter(function (k) { return locked[k].locked; }).length);
}
