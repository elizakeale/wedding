/* E & L Wedding — the itinerary, fetched per party.
 *
 * This page ships empty on purpose. The events come from the Apps Script,
 * already filtered to the party whose code was used at the gate, so an event
 * someone isn't invited to never reaches their browser — it isn't hidden with
 * CSS, it simply isn't sent. Reading the page source shows nothing.
 *
 * That's the whole reason this page is dynamic while the rest of the site is
 * static: hiding the Welcome BBQ client-side would have left its details in
 * the HTML for anyone who looked, which is worse than not hiding it at all.
 *
 * Someone who came in on the shared password sees everything.
 */
(function () {
  'use strict';

  var mount = document.getElementById('itinerary');
  if (!mount) return;

  var CFG = window.ELW || {};
  var session = CFG.session ? CFG.session() : null;

  function note(text) {
    mount.innerHTML = '';
    var p = document.createElement('p');
    p.className = 'row__text itinerary__note';
    p.textContent = text;
    mount.appendChild(p);
  }

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  }

  /* Links. The sheet marks a link as [words](https://address) — the Apps Script
   * writes that for any hyperlinked words in a cell, and it can be typed by
   * hand too. Only http(s) addresses become links; everything else stays plain
   * text, and nothing from the sheet is ever inserted as HTML. Links open in a
   * new tab. */
  var LINK = /\[([^\]]+)\]\((https?:\/\/[^)\s]+)\)/g;

  /* Optional stand-ins (js/config.js) for a phrase that should be a link even
   * if the cell itself carries no hyperlink yet. */
  function withFallbacks(text) {
    (CFG.LINK_FALLBACKS || []).forEach(function (f) {
      if (text.indexOf(f.phrase) === -1 || LINK.test(text)) { LINK.lastIndex = 0; return; }
      LINK.lastIndex = 0;
      text = text.replace(f.phrase, f.phrase.replace(f.words, '[' + f.words + '](' + f.url + ')'));
    });
    return text;
  }

  function fill(node, text) {
    text = withFallbacks(text);
    var last = 0, m;
    LINK.lastIndex = 0;
    while ((m = LINK.exec(text))) {
      if (m.index > last) node.appendChild(document.createTextNode(text.slice(last, m.index)));
      var a = document.createElement('a');
      a.href = m[2];
      a.target = '_blank';
      a.rel = 'noopener noreferrer';
      a.textContent = m[1];
      node.appendChild(a);
      last = m.index + m[0].length;
    }
    if (last < text.length) node.appendChild(document.createTextNode(text.slice(last)));
  }

  /* A cell's own line breaks become separate paragraphs, and a closing
   * sentence that carries a link ("Book tickets here.") goes on a line of its
   * own so the call to action is easy to find. */
  function paragraphs(text) {
    var out = [];
    withFallbacks(text).split(/\n+/).forEach(function (chunk) {
      chunk = chunk.trim();
      if (!chunk) return;
      var m = chunk.match(/^(.*[.!?])\s+([^.!?]*\[[^\]]+\]\(https?:\/\/[^)\s]+\)[^.!?]*[.!?]?)$/);
      if (m) { out.push(m[1]); out.push(m[2]); } else { out.push(chunk); }
    });
    return out;
  }

  function render(events) {
    mount.innerHTML = '';
    if (!events.length) {
      note('The week’s plans are still coming together — check back soon.');
      return;
    }

    var day = null;
    events.forEach(function (ev) {
      if (ev.day && ev.day !== day) {
        day = ev.day;
        mount.appendChild(el('h3', 'day', day));
      }

      var wrap = el('div', 'event');
      wrap.appendChild(el('p', 'event__time', ev.time || ''));
      wrap.appendChild(el('div', 'event__rule'));

      var body = el('div', 'event__body');
      var name = el('h3', 'event__name');
      if (ev.optional) name.appendChild(el('span', 'opt', 'Optional:'));
      name.appendChild(document.createTextNode((ev.optional ? ' ' : '') + ev.name));
      body.appendChild(name);

      if (ev.body) paragraphs(ev.body).forEach(function (txt) {
        var p = el('p', 'event__text');
        fill(p, txt);
        body.appendChild(p);
      });

      /* Location, getting there and the rest each get their own line, in a
       * fixed order so every event reads the same way — and only the lines
       * that have something to say appear. Each is its own <p> (not one
       * <br>-joined block) so .event__text + .event__text's spacing gives
       * them the same blank-line-apart rhythm as the rest of the page,
       * matching the Figma frame. */
      var DETAILS = [
        ['Location:', ev.location],
        ['Getting there:', ev.transportation],
        ['Parking:', ev.parking],
        ['Directions:', ev.directions],
        ['Attire:', ev.attire]
      ].filter(function (d) { return d[1]; });

      DETAILS.forEach(function (d) {
        var p = el('p', 'event__text');
        p.appendChild(el('span', 'k', d[0]));
        p.appendChild(document.createTextNode(' '));
        fill(p, d[1]);
        body.appendChild(p);
      });

      wrap.appendChild(body);
      mount.appendChild(wrap);
    });
  }

  if (!CFG.request || !CFG.ENDPOINT) {
    note('The itinerary isn’t published yet — check back soon.');
    return;
  }

  note('Loading…');

  CFG.request('itinerary', { code: (session && session.code) || '' })
    .then(function (data) {
      if (!data || !data.ok) {
        note('We couldn’t load the itinerary. Please try again in a moment.');
        return;
      }
      render(data.events || []);
    })
    .catch(function () {
      note('We couldn’t reach the server. Please try again in a moment.');
    });
})();
