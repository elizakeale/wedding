# -*- coding: utf-8 -*-
"""
E & L Wedding — all site copy and configuration.

This is the ONLY file you edit to change what the site says.
After editing, run:  python3 build.py

Everything in *.html is generated. Do not edit the HTML directly —
the next build will overwrite it.
"""

# ---------------------------------------------------------------------------
# PHASE — the one switch that decides how much of the site is live.
#
#   "save-the-date"  home.html = save-the-date hero + FAQs. No nav, no RSVP.
#                    Itinerary and recommendations are NOT generated at all,
#                    so nothing about the wedding week is discoverable.
#
#   "phase-2"        home.html = hero + nav + RSVP form, with the pinned nav
#                    bar. Itinerary, recommendations and FAQs each get their
#                    own page and the nav appears everywhere.
#
# To launch phase 2: change this to "phase-2", run build.py, commit, push.
# To look at phase 2 without launching it: python3 build.py --phase2
# ---------------------------------------------------------------------------
PHASE = "save-the-date"

# Bump this when css/wedding.css or the favicons change, so browsers don't
# serve a stale copy.
ASSET_VERSION = 104

# The page the password gate sends people to.
ENTRY_PAGE = "home.html"

# ---------------------------------------------------------------------------
# Link previews (iMessage/SMS, WhatsApp, Slack, Facebook, etc.)
#
# SITE_URL must be absolute and must be the domain people will actually be
# given, because og:image is resolved against it. Previews only work once that
# domain resolves — until lucasandeliza.com is live, a shared link will show a
# plain card with no picture.
#
# If you need previews working before the DNS switch, temporarily set this to:
#   SITE_URL = "https://elizakeale.github.io/wedding"
#
# Note: iMessage caches a preview per URL, aggressively. If someone shares the
# link before these tags are live, they may keep seeing the old blank card for
# a while even after this ships.
# ---------------------------------------------------------------------------
SITE_URL = "https://lucasandeliza.com"

META = {
    # What a link preview (iMessage, WhatsApp, Slack) shows: title on the
    # first line, description underneath.
    "title": "E &amp; L Wedding, Save The Date",   # link previews
    "tab_title": "E &amp; L &ndash; 10.22.2027",    # the browser tab
    "description": "10.22.2027",
    "image": "og-image.jpg",     # 1200x630, generated from surfing.jpg
    "image_w": "1200",
    "image_h": "630",
}


# ---------------------------------------------------------------------------
# The wedding
# ---------------------------------------------------------------------------
WEDDING = {
    "date_display": "10.22.2027",          # as shown in the hero and footer
    "date_long": "Friday, October 22, 2027",

    # NOTE: the hero and footer still say Kane’ohe, matching Figma. The
    # ceremony and reception are now at The Plant Place in WAIMANALO; only the
    # Welcome BBQ is in Kane’ohe. Worth deciding whether the site should say
    # O’ahu rather than name the wrong town.
    "place": "Kane’ohe, O’ahu, Hawai’i",
    "names": "E &amp; L Wedding",           # hero wordmark
    # Spaced to match the hero and the bar. Figma has the footer tight
    # ("E&L WEDDING") on both the desktop and mobile frames; that was the
    # oversight, not this.
    "names_short": "E &amp; L Wedding",     # footer wordmark

    # From Figma. Only appears when PHASE == "phase-2".
    "rsvp_deadline": "June 1, 2027",
}

CONTACT = {
    "email": "elizakeale@gmail.com",
    "phone": "+1.808.452.5181",
    "phone_href": "+18084525181",
    "website": "lucasandeliza.com",
}


# ---------------------------------------------------------------------------
# Save-the-date hero (PHASE == "save-the-date" only)
# ---------------------------------------------------------------------------
SAVE_THE_DATE = {
    "label": "Save the date",
    "tagline": "…more details to come. scroll down for FAQs.",
}


# ---------------------------------------------------------------------------
# Navigation (PHASE == "full" only)
# Each entry: (label, filename)
# ---------------------------------------------------------------------------
NAV = [
    ("RSVP", "home.html"),
    ("ITINERARY", "itinerary.html"),
    ("FAQs", "faqs.html"),
    ("TRAVEL", "travel.html"),
    ("RECOMMENDATIONS", "recommendations.html"),
    # ("REGISTRY", "registry.html"),  # hidden for now; page still builds at /registry/
]

# The footer nav uses a different order than the header (matches Figma): it
# reads across in pairs, RSVP/ITINERARY, TRAVEL/REGISTRY, FAQs/RECOMMENDATIONS.
FOOTER_NAV_ORDER = ["RSVP", "ITINERARY", "TRAVEL", "REGISTRY", "FAQs", "RECOMMENDATIONS"]  # labels missing from NAV are skipped


# ---------------------------------------------------------------------------
# FAQs and Recommendations
#
# SOURCE OF TRUTH: the Google doc, not Figma.
#   docs.google.com/document/d/1D7eX9xFn12uT4U-fPNNcf1_s-rUC_rsKL-V4OuG-mSs
# (The itinerary is the other way round — Figma is its source.)
#
# A bare string in these lists is a group heading; a tuple is a question and
# its answer paragraphs.
#
# FAQS_SHORT is the save-the-date page: the doc's "Phase 1" questions, which
# are the only ones that can be answered honestly before invitations go out.
# FAQS and RECOMMENDATIONS are the phase-2 pages.
# ---------------------------------------------------------------------------

_CONTACTS = [
    "Eliza: +1.808.452.5181 | elizakeale@gmail.com",
    "Lucas: +1.206.316.6192 | lucasweyand@gmail.com",
]


# --- Save the date (PHASE == "save-the-date") ------------------------------
FAQS_SHORT = [
    (
        "When will more information be shared?",
        ["We will send out official invites and more information over the coming weeks."],
    ),
    (
        "Is it safe to book travel now?",
        ["We suggest holding off for now unless you are planning to book a specific "
         "accommodation that is already opened up for booking (e.g., a larger luxury Airbnb). "
         "Flights and Airbnbs typically don’t get released until 11 months prior (likely late "
         "November 2026). We also will share hotel blocks and Airbnb recommendations soon."],
    ),
    (
        "What dates do you recommend booking our trip for?",
        ["If you’re planning to come for about a week (we hope you do if you’re flying all "
         "the way!), then we recommend aiming to arrive the week before the wedding, arriving "
         "approximately October 15 weekend and flying out Sunday, October 24. We will be "
         "planning completely optional events throughout October 16 through 23, including a "
         "Welcome BBQ on Wednesday, October 20 and the wedding on Friday, October 22. We "
         "recommend visiting the island for at least 6 nights, but the sweet spot is "
         "10&ndash;12 nights if you can swing some island hopping as well."],
    ),
    (
        "How do I get to the island?",
        ["Fly into Daniel K. Inouye International Airport in Honolulu, Oahu, Hawaii. This is "
         "the only international airport on Oahu. You could also fly in from another island "
         "if more affordable and you’d like to island hop."],
    ),
]


# --- FAQs page (PHASE == "phase-2") ----------------------------------------
# Mirrors the doc's FAQS tab exactly: General, Wedding Day, Other.
FAQS = [
    "General",
    (
        "When is the RSVP deadline? What if I need to change my RSVP?",
        ["We kindly ask you to RSVP by June 1, 2027. If you need to change your RSVP, please "
         "email Eliza and Lucas at "
         "<a href=\"mailto:elizakeale@gmail.com\">elizakeale@gmail.com</a>."],
    ),
    (
        "Is it safe to book travel now?",
        ["Yes. We’ve arranged hotel blocks and Airbnb recommendations "
         "<a href=\"../travel/\">here</a>."],
    ),
    (
        "How can I share my dietary restrictions?",
        ["You can indicate your dietary restrictions in your RSVP. If you already submitted "
         "it, please let Eliza &amp; Lucas know."],
    ),
    (
        "Am I RSVP’ing for my whole party?",
        ["Yes, we will only send communications to one person per party. You can RSVP for "
         "your entire party <a href=\"../rsvp/\">here</a>."],
    ),

    "Wedding Day",
    (
        "What’s the recommended attire?",
        ["Island formal. We suggest lightweight suits and dress shoes for men (ties "
         "optional). For women, any length dress is totally fine. We encourage you to dress "
         "up because why not &ndash; but ultimately wear what you feel most confident in! "
         "PS: the venue requires that heels are wedge-style or have heel caps due to the "
         "real grass (we will provide)."],
    ),
    (
        "Will there be transportation on the day of?",
        ["<span class=\"k\">Getting there:</span> We recommend either a car with a designated "
         "driver (there will be parking), or scheduling an Uber in advance. We would "
         "highly suggest not waiting until the event to schedule an Uber as this can sometimes "
         "be unpredictable and the location is 40–60 minutes from Honolulu depending on "
         "traffic.",
         "<span class=\"k\">Getting back:</span> An optional shuttle will take guests back to "
         "Waikiki. We will message closer to the date to confirm if you would like to take the "
         "shuttle. You can also take a ride back with a designated driver or pre-schedule an "
         "Uber if you don’t prefer the shuttle or are not staying in Waikiki."],
    ),
    (
        "Where are the pickup points and when does the last shuttle leave?",
        ["The shuttle will leave from the parking lot. There is only one shuttle since the "
         "event has a hard stop at 10 PM. It will arrive at 10:15 PM and leave at 10:30 PM."],
    ),
    (
        "Is it outdoors? What if it rains?",
        ["The entire event will take place at one venue set against the Ko’olau "
         "mountains. There will be a large tent and covered lanai so rain will not affect the "
         "event. Hawaii rain usually does not last long."],
    ),

    "Other",
    (
        "When will more information be shared?",
        ["This website has the most up to date information. We will send updates as more "
         "information comes in or if we need information from you on "
         "your preferences post-RSVP."],
    ),
    (
        "Who should guests contact with questions?",
        ["For friends: Don’t hesitate to contact either Eliza or Lucas directly.",
         "<br />".join(_CONTACTS),
         "On the wedding day, please contact the wedding coordinator Shelby: "
         "+1.808.751.5006",
         "Note: Other trip-related recommendations can be found "
         "<a href=\"../recommendations/\">here</a>."],
    ),
]

# --- Recommendations page (PHASE == "phase-2") -----------------------------
# The doc's "Phase 2" set (first half). Travel logistics live on the Travel page.
_MAPS_FOOD = ("We made a shared Google Maps list <a href=\"https://maps.app.goo.gl/"
              "b559afhSrheBSQXp6?g_st=i\">here</a> that you can bookmark.")
# NOTE: the doc uses this same link for beaches AND other tourism; the food link
# is the only other one. If the beach/tourism list should differ, fix it in the doc.
_MAPS = ("We made a shared Google Maps list <a href=\"https://maps.app.goo.gl/"
         "AsrgraooyWq7Zqx59?g_st=i\">here</a> that you can bookmark.")

RECOMMENDATIONS = [
    (
        "Can you share food recommendations?",
        ["Yes! Hawaii has amazing seafood, poke, and asian food. " + _MAPS_FOOD,
         "<span class=\"k\">Our must hit cheap eats are:</span> HanaPa’a Market for "
         "Poke, Pioneer Saloon for quality plate lunch, Rainbow Inn for the classic plate "
         "lunch, Leonard’s for Malasadas donuts, fresh poke + rice at Foodland grocery "
         "stores.",
         "<span class=\"k\">Our top restaurants in Honolulu are:</span> Akasaka Sushi near "
         "Waikiki, Pig &amp; The Lady in Chinatown.",
         "<span class=\"k\">Our top restaurants with views are:</span> Roy’s Hawaii Kai "
         "and Haleiwa Joe’s Haiku Gardens in Kane’ohe."],
    ),
    (
        "Can you share beach recommendations?",
        [("ul", ["For mountain views and bigger waves, Makapu’u Beach Park.",
                 "For calm water and big stretches of beach, Ke’iki on North Shore.",
                 "For fun smaller waves and lots of space for big groups, Waimanalo."]),
         _MAPS],
    ),
    (
        "Other tourism recommendations?",
        [_MAPS,
         ("ul", [
            "Day trip to North Shore for Dole whip, garlic shrimp, shave ice, Acai bowls, and "
            "large stretch beaches.",
            "Day trip to east side and hit Spitting Caves and Makapu’u Tide Pools, the "
            "drive itself is beautiful and winding.",
            "Hike Wiliwilinui (our favourite hike, can be done in a few hours and easy to "
            "access, not too dangerous and awesome cliff payoff).",
            "Surf! We recommend <a href=\"https://www.rvsocean.com/english/\">RV’s Ocean "
            "Sports</a> for lessons.",
            "Snorkel, though you’ll mostly see fish and turtles, not reef unless you take "
            "a boat further out.",
            "Visit Pearl Harbor.",
            "Take a helicopter tour (list <a href=\"https://www.tripadvisor.com/"
            "Attraction_Products-g29222-t12026-zfg11864-a_contentId.195810255825+23840390061-"
            "Oahu_Hawaii.html\">here</a>).",
            "Go cage-free shark diving on the North Shore (list <a href=\"https://www."
            "tripadvisor.com/Attraction_Products-g29222-t12061-zfg12023-a_contentId."
            "195810255585+23840390061-Oahu_Hawaii.html\">here</a>).",
            "ATV Jurassic Park tours at <a href=\"https://www.kualoa.com/tours-and-activities\">"
            "Kualoa Ranch</a>.",
            "Airbnb experiences run by locals, like a luau.",
            "Get a sunset drink at a nice hotel.",
            "Brewery hopping in Kaka’ako.",
            "Visit the shops at SALT Kaka’ako.",
            "For a more lowkey activity, we suggest the Thursday and Sunday Kailua "
            "Farmer’s Market, or the Saturday Kaka’ako Farmer’s Market in "
            "Honolulu. They have tons of local food vendors, not just produce."])],
    ),
    (
        "Good things to know",
        ["<span class=\"k\">Payment:</span> Major credit cards and tap are widely accepted. "
         "Standard tip is 15&ndash;20%. Currency is USD.",
         "<span class=\"k\">Forgot something?</span> Oahu is very developed, so you can buy "
         "anything you need that you forgot (there’s Costco, Target, etc.). ABC stores "
         "are all over Waikiki and sell plenty of helpful things as well (e.g., beach towels, "
         "sunscreen).",
         "<span class=\"k\">In case you are confused:</span> Honolulu is the main town. Oahu "
         "is the island. Hawaii is the state. Waikiki is an area in Honolulu (not a town in "
         "itself).",
         "Please contact Eliza &amp; Lucas should you have any other questions or need more "
         "recommendations!"],
    ),
]

# --- Travel page (PHASE == "phase-2") ---------------------------------------
# SOURCE OF TRUTH: the same Google doc (second half of the Phase 2 set).
TRAVEL = [
    (
        "How do I get to the island?",
        ["Fly into Daniel K. Inouye International Airport in Honolulu, Oahu, Hawaii. This is "
         "the only international airport on Oahu. You could also fly in from another island "
         "if more affordable and/or you’d like to island hop. We also recommend looking at "
         "separate flights through common Hawaii gateway airports like San Francisco, "
         "Vancouver, Calgary, Seattle, and NYC where there are often cheaper direct flights."],
    ),
    (
        "What dates do you recommend booking our trip for?",
        ["If you’re planning to come for about a week, then we recommend arriving the weekend "
         "before the wedding: arriving October 15 weekend and flying out Sunday, October 24. "
         "We will be planning completely optional events throughout the week including a "
         "Welcome BBQ on Wednesday, October 20."],
    ),
    (
        "Where should we stay on island?",
        ["<span class=\"k\">Honolulu:</span> We recommend staying in Honolulu (“in town”) as "
         "it’s a central point to shops, dining, transportation, and where virtually all the "
         "hotels are located. Within Honolulu, we recommend staying in either Diamond Head "
         "(ideal choice, less busy) or Waikiki (both right next to each other). These are the "
         "only locations with hotels. This is also where the wedding day return shuttle will "
         "be dropping people back off.",
         "<span class=\"k\">North Shore:</span> We would not recommend staying on the North "
         "Shore (Haleiwa, Pupukea, etc.) as it’s very isolated, you will spend a lot of time "
         "in traffic.",
         "<span class=\"k\">East Side:</span> The wedding day is mostly on the east (or "
         "“Windward”) side, so you could also consider an Airbnb in this area (e.g., Kane’ohe "
         "or Kailua), but for the rest of your trip, these areas are less central and we would "
         "generally not recommend it."],
    ),
    (
        "What accommodations should we stay at?",
        ["If you plan to rent a car and do not want any parking stress, we recommend an "
         "Airbnb that clearly states it includes parking (or has ample street parking) or "
         "paying for overnight hotel parking lots.",
         "If you plan to rent a car and are okay with a bit of parking-hunting, the best "
         "choice is an Airbnb in Honolulu (but not in the Waikiki area) or a hotel in the "
         "Diamond Head area.",
         "There are many Airbnbs on island, we’ve created an Airbnb shared list "
         "<a href=\"https://www.airbnb.com/wishlists/invite/ce64d937-e21f-4541-bf92-"
         "99468827f63b?s=67&amp;unique_share_id=7fb88308-a175-42dd-8eda-ae890c16ac0c\">here</a>.",
         "<span class=\"k\">Boutique Hotels closer to Diamond Head (our top area "
         "recommendation):</span>",
         ("ul", ["Kaimana Beach Hotel (our top recommendation): The hotel is built on Kaimana "
                 "Beach (a nice and clean beach technically separated from Waikiki Beach). It "
                 "also has a great surf break and a beach sunset restaurant called Hau Tree. "
                 "It’s close to Montsarrat Ave which has overnight parking (you might need to "
                 "do a couple laps) and also has ample daily parking on Kalākaua.",
                 "Lotus Honolulu",
                 "Queen Kapi’olani Hotel"]),
         "<span class=\"k\">Luxury Hotels in Waikiki:</span>",
         ("ul", ["The Royal Hawaiian Resort",
                 "Prince Waikiki Hotel",
                 "Hilton Hawaiian Village",
                 "Moana Surfrider, A Westin Resort &amp; Spa",
                 "Hilton Club Ka Haku Honolulu",
                 "Waikiki Beach Marriott Resort &amp; Spa",
                 "Halepuna Waikiki by Halekulani"]),
         "<span class=\"k\">Budget Hotels 4+ stars in Waikiki:</span>",
         ("ul", ["Tropical Studios at Marine Surf Waikiki Hotel: This location includes "
                 "overnight parking in Waikiki! We’ve arranged for a 5% discount for guests. "
                 "You can make your booking and they will only charge a 1 night non-refundable "
                 "deposit, with the remaining amount due 1 month before stay. Use code: "
                 "<span class=\"k\">rockpiles</span> at booking and then let Eliza &amp; Lucas "
                 "know after you make the booking and the hotel will apply the discount to the "
                 "reservation final invoice. If 10 or more rooms are booked by wedding guests, "
                 "the discount will increase to 10%.",
                 "Hotel La Croix",
                 "The Imperial Hawaii Resort",
                 "Shoreline Hotel Waikiki",
                 "Waikiki Resort Hotel"])],
    ),
    (
        "Do I need a rental car?",
        ["Public transportation is very limited, if you want freedom to explore the island, "
         "we highly recommend getting or sharing a rental car. We’ve arranged a discount on "
         "rental cars with Paradise Rent-A-Car, email Gazelle at "
         "<a href=\"mailto:rentals.premierhi@gmail.com\">rentals.premierhi@gmail.com</a> or "
         "call +1.808.946-7777 and use code: <span class=\"k\">rockpiles</span>. They are a "
         "local company and often have some of the best prices on island.",
         "Uber and Lyft are also prominent for getting around Honolulu but would be costly "
         "for longer distances across the island outside of Honolulu."],
    ),
    (
        "How is parking on island?",
        ["Parking can be very difficult depending on where you stay.",
         "<span class=\"k\">If you’re staying in Waikiki:</span> You’ll need to pay "
         "for overnight parking at your hotel or at a garage, or try your luck on "
         "Montsarrat Ave (you can usually do a couple laps and eventually find a spot).",
         "<span class=\"k\">If you’re staying in Honolulu but not in "
         "Waikiki:</span> Street parking is Airbnb-dependent, check with your host.",
         "<span class=\"k\">If you’re staying outside of Honolulu:</span> Street parking "
         "should not be an issue, but check with your host.",
         "Please look out for parking signs carefully as towing is very common on island."],
    ),
    (
        "What’s the weather like and what should guests pack?",
        ["October is after peak summer humidity and before winter rainy season. Warm and "
         "slightly humid with comfortable daytime highs in the 83&deg;F to 85&deg;F "
         "(28&deg;C to 29&deg;C) and daytime lows of 73&deg;F to 75&deg;F (23&deg;C to "
         "24&deg;C). Water is warm and no wet suit is required. Rain is often brief and "
         "passing, but overall weather in Hawaii has been unpredictable for the past few "
         "years so keep this in mind.",
         "Don’t hesitate to message Eliza &amp; Lucas if you need advice on where to stay! "
         "We will give you detailed advice."],
    ),
]

# --- Registry page (PHASE == "phase-2") -------------------------------------
# SOURCE OF TRUTH: Figma ("Registry" frame), not the Google doc. The row has no
# heading in the design, just the rule and the copy, then "Visit ->".
# REGISTRY_URL is the honeymoon-fund link; it isn't in Figma, so it is blank
# until Eliza supplies it.
REGISTRY_URL = ""
REGISTRY = [
    (
        None,
        ["We are so grateful that you’re taking the time, resources, and effort to "
         "travel to Hawaii to celebrate with us. Having our friends and family together is "
         "all we need, and we can’t wait to see you. If you would still like to gift, "
         "you’re welcome to do so here.",
         "VISIT_LINK"],
    ),
]


# ---------------------------------------------------------------------------
# Itinerary — mirrors the Itinerary tab of the Master Planner sheet (Nov 2026
# sync). THE SHEET IS THE SOURCE OF TRUTH: the live site reads it through the
# Apps Script. This list only feeds rsvp-backend/itinerary-seed.tsv, so do NOT
# paste that seed over the sheet unless you mean to overwrite your sheet edits.
#
# "audience" is blank for events everyone sees, or the EXACT header of a
# guest-list column. Today that is only "Friend Only Events" — a Yes there
# shows the party all three: the beach day, the sunset surf and the sunset
# cruise. If you rename that column in the sheet, change it here in the same
# sitting: a value that matches no column shows the event to nobody, silently.
# ---------------------------------------------------------------------------
ITINERARY = [
    ("Monday, October 18", [
        {
            "time": "12:00 PM – 3:00 PM",
            "name": "Beach Day",
            "optional": True,
            "audience": "Friend Only Events",
            "body": "We’ll have tents up at Makapu’u Beach Park. Bring sunscreen, sun "
                    "protection, and beach towels. Food is not easily accessed so we recommend "
                    "bringing snacks and eating before. Rain permitting.",
            "location": "Makapu’u Beach Park, 501 Kalanianaʻole Hwy, Waimanalo, HI, 96795",
            "parking": "Parking should be easy on the weekday in the parking lot, otherwise "
                       "people park along the curved road and walk down.",
        },
        {
            "time": "4:00 PM – 6:00 PM",
            "name": "Sunset Surf",
            "optional": True,
            "audience": "Friend Only Events",
            "body": "Depending on conditions, we’ll do a chill sunset surf in Waikiki. "
                    "Beginner friendly and very unserious! Text Lucas if you have questions or "
                    "need help (e.g., we’ll help people get surfboards). If you "
                    "don’t want to surf, you can come and hang on the beach! Still "
                    "happening if drizzling.",
            "location": "Will be decided closer to depending on conditions.",
            "parking": "Will be shared once break is decided.",
        },
    ]),
    ("Tuesday, October 19", [
        {
            "time": "4:00 PM – 10:00 PM",
            "name": "Tea Ceremony & Dinner",
            "optional": True,
            "audience": "Family Only Events",
            "body": "Join us for a tea ceremony and casual family dinner.",
            "location": "To be confirmed.",
        },
    ]),
    ("Wednesday, October 20", [
        {
            "time": "5:00 PM – late",
            "name": "Welcome BBQ",
            "body": "Join us at our home in Kane’ohe for casual appetizers, dinner, drinks, "
                    "and our favourite local dessert. Bring a swimsuit and towel if you plan to "
                    "swim in pool/hot tub or risk it with the hammerheads.",
            "location": "Kauhale Beach Cove, 45-180 Mahalani Place, Kane’ohe, HI, 96744",
            "transportation": "We recommend either driving with a designated driver, scheduling "
                              "a taxi, or taking an Uber or Lyft.",
            "parking": "There will be plenty of street parking in the neighborhood. Please do "
                       "not drive through the gates as a code is needed and there is no guest "
                       "parking.",
            "directions": "After arriving, walk through the yellow gates down the hill and head "
                          "to the clubhouse.",
            "attire": "Island chic. For men, we suggest linen (white is okay!) or Hawaiian shirts "
                      "and slippahs (flip flops). For women, we suggest sundresses and sandals "
                      "(wedge or capped heels if you feel like it). Most of the area is grass or "
                      "deck so you can also walk around barefoot.",
        },
    ]),
    ("Friday, October 22", [
        {
            "time": "3:30 – 4:00 PM",
            "name": "Wedding Arrival",
            "body": "We'll paddle out to the surfbreak where we first met. Just kidding. The "
                    "entire event will take place at one venue set against the Ko’olau "
                    "mountains.",
            "location": "The Plant Place, 41-821 Waikupanaha Street, Waimanalo, O’ahu, 96795",
            "transportation": "Please arrive in this time window. Because it is a working plant "
                              "nursery, guests are not permitted to arrive on the property "
                              "before 3:30. Traffic can be very unpredictable and can take "
                              "40–60 minutes to get to the venue from Honolulu. We "
                              "recommend monitoring traffic throughout the day. We also "
                              "recommend taking a car with a designated driver (there will be "
                              "parking), or scheduling a taxi or Uber in advance. We would "
                              "highly suggest not waiting until the event to schedule an Uber "
                              "as availability can sometimes be unpredictable. On the way "
                              "back, there will be a shuttle for guests staying in Waikiki.",
            "parking": "There is plenty of designated parking on-site.",
            "directions": "After parking or being dropped off, walk down the gravel path. "
                          "You’ll see a clear tent, it’ll be hard to miss.",
            "attire": "Island formal. We suggest lightweight suits and dress shoes for men (ties "
                      "optional) and dresses for women (whatever length is fine). The venue "
                      "requires that heels have caps or be wedges due to the grass.",
        },
        {"time": "4:00 – 4:30 PM", "name": "Ceremony"},
        {"time": "4:30 – 5:30 PM", "name": "Champagne Hour"},
        {"time": "5:30 – 6:30 PM", "name": "Reception"},
        {
            "time": "6:30 – 10 PM",
            "name": "Afterparty",
            "body": "Open bar. Because of local noise regulations, we have a hard stop at 10 PM.",
        },
        {
            "time": "10:15 – 10:30 PM",
            "name": "Shuttle Transport",
            "optional": True,
            "body": "An optional shuttle will take guests back to Waikiki. It arrives at 10:15 PM "
                    "and leaves at 10:30 PM. We will message closer to the date to confirm if "
                    "you would like to take the shuttle. You can also take a ride back with a "
                    "designated driver or pre-schedule an Uber or Lyft if you don’t prefer "
                    "the shuttle or are not staying in Waikiki.",
        },
    ]),
    ("Saturday, October 23", [
        {
            "time": "4:30 PM – 7:00 PM",
            "name": "Sunset Sail",
            "optional": True,
            "audience": "Friend Only Events",
            "body": "Feel free to join us to watch the sunset on the Na Hoku 3 Waikiki Sunset "
                    "Sail catamaran. Drinks are included and children are allowed. Check-in is "
                    "from 4:30-5, and the company sets a hard cut off at 5. If you potentially "
                    "plan to come, we’d highly recommend booking tickets now before they "
                    "sell out (49 person capacity). They offer free cancellations and a full "
                    "refund 24 hours before the sail.",
            "location": "On Waikiki beach in front of Duke's, 2335 Kalākaua Avenue, Honolulu, "
                        "HI 96815",
            "parking": "We recommend Uber-ing to Waikiki if you’ll be drinking on the "
                       "catamaran. If you’d like to drive, we recommend using paid parking "
                       "or testing your luck for free street parking on Montsarrat Ave (15 min "
                       "walk).",
        },
    ]),
]

# The columns written to the seed file, in order.
ITINERARY_FIELDS = ["day", "time", "event", "optional", "audience", "body",
                    "location", "parking", "transportation", "directions", "attire"]

