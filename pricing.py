#!/usr/bin/env python3
"""FIELDKIT PRICING — single source of truth (CanaFind, 2026-11-29 02:03).

The all-access yearly Premium is RETIRED. New model: monthly-first,
per-group bundles + per-tool monthlies. Yearly = exactly 12 x monthly.

    Bundle (monthly)        Yearly (12x)
    PDF group      $14.99   $179.88
    Trades & Money $24.99   $299.88
    Games          $ 1.99   $ 23.88
    Life           $ 7.99   $ 95.88
    Creator        $12.99   $155.88
    Everything     $39.99   $479.88

Per-tool monthlies are the FINAL-24 prices (~/workspace/fieldkit/FINAL-24.md).

GUMROAD SLUGS: every product's checkout URL is
    https://canafind.gumroad.com/l/<slug>
Slugs live ONLY in the GUMROAD_SLUG_* constants below. Empty string =
product not created yet -> pages render an honest "opening soon" line and
still accept unlock codes. When a slug lands: fill the constant, rebuild,
redeploy. One edit per product.

CODE SCOPING (see unlock.js): a code is SHA256(email + salt); the salt
decides what it unlocks:
    legacy salt      -> everything (grandfathered, permanent)
    everything salt  -> everything
    group salt       -> that group's tools
    tool salt        -> that one tool
Salts are defined in unlock.js (browser) and mirrored here for build-time
JS generation on the hand-written pages. KEEP THE TWO IN SYNC.
"""

ETRANSFER_EMAIL = "canafind@gmail.com"
UNLOCK_PAGE = "https://canafind-shop.canafind.workers.dev/premium/"

# ---------------------------------------------------------------------------
# Salts (mirror of unlock.js — keep in sync)
# ---------------------------------------------------------------------------
LEGACY_SALT = "tinl-focus-premium-2026"
EVERYTHING_SALT = "canafind-everything-2026"
GROUP_SALTS = {
    "pdf": "canafind-pdf-2026",
    "trades": "canafind-trades-2026",
    "games": "canafind-games-2026",
    "life": "canafind-life-2026",
    "creator": "canafind-creator-2026",
}


def tool_salt(tool_slug):
    return f"canafind-tool-{tool_slug}-2026"


def accepted_salts(tool_slug):
    """Salts a tool accepts, in check order: legacy, everything, group, tool."""
    t = TOOLS[tool_slug]
    salts = [LEGACY_SALT, EVERYTHING_SALT]
    if t["group"]:
        salts.append(GROUP_SALTS[t["group"]])
    salts.append(tool_salt(tool_slug))
    return salts


# ---------------------------------------------------------------------------
# Gumroad slug constants — FILL THESE as products are created.
# Empty = not created yet ("opening soon" on pages, codes still accepted).
# ---------------------------------------------------------------------------
GUMROAD_SLUG_BUNDLE_PDF = "eqsney"        # LIVE 2026-11-29 (canafind.gumroad.com/l/eqsney)
GUMROAD_SLUG_BUNDLE_TRADES = "wrpryv"     # LIVE 2026-11-29 (canafind.gumroad.com/l/wrpryv)
GUMROAD_SLUG_BUNDLE_GAMES = ""
GUMROAD_SLUG_BUNDLE_LIFE = ""
GUMROAD_SLUG_BUNDLE_CREATOR = ""
GUMROAD_SLUG_BUNDLE_EVERYTHING = "xvhwes"   # LIVE 2026-11-29 (canafind.gumroad.com/l/xvhwes)

GUMROAD_SLUG_TOOL_PDF_TOOLS = ""          # PDF Toolbox
GUMROAD_SLUG_TOOL_SCAN_DOCUMENT = ""      # Document Scanner
GUMROAD_SLUG_TOOL_TEXT_TO_PDF = ""        # PDF Creator
GUMROAD_SLUG_TOOL_PRINT_PREP = "paaqqo"   # LIVE 2026-11-29 (canafind.gumroad.com/l/paaqqo)
GUMROAD_SLUG_TOOL_SIGN_PDF = ""
GUMROAD_SLUG_TOOL_RECEIPT_ORGANIZER = "oksdm"   # LIVE 2026-11-29 (canafind.gumroad.com/l/oksdm)
GUMROAD_SLUG_TOOL_INVOICE_CHASER = "kgaalh"   # LIVE since 2026-11-28
GUMROAD_SLUG_TOOL_ESTIMATE_MAKER = ""
GUMROAD_SLUG_TOOL_QUOTE_BUILDER = ""
GUMROAD_SLUG_TOOL_TRADE_CALCULATORS = ""
GUMROAD_SLUG_TOOL_FRACTION_RAFTER = ""
GUMROAD_SLUG_TOOL_CLINOMETER = ""
GUMROAD_SLUG_TOOL_REVIEW_REQUEST = "cedshf"   # LIVE 2026-11-29 (canafind.gumroad.com/l/cedshf)
GUMROAD_SLUG_TOOL_TIME_CLOCK = "fogeox"   # LIVE 2026-11-29 (canafind.gumroad.com/l/fogeox)
GUMROAD_SLUG_TOOL_SOLITAIRE = ""
GUMROAD_SLUG_TOOL_FOCUS_TIMER = ""
GUMROAD_SLUG_TOOL_75_DAYS = ""
GUMROAD_SLUG_TOOL_CALORIE_TRACKER = "onfsik"   # LIVE 2026-11-29 (canafind.gumroad.com/l/onfsik)
GUMROAD_SLUG_TOOL_LISTS = ""
GUMROAD_SLUG_TOOL_SLEEP_SOUNDS = ""
GUMROAD_SLUG_TOOL_PERIOD_TRACKER = ""
GUMROAD_SLUG_TOOL_TRANSCRIBE = "kszlij"   # LIVE 2026-11-29 (canafind.gumroad.com/l/kszlij)
GUMROAD_SLUG_TOOL_SCREEN_RECORDER = "rhuxht"   # LIVE 2026-11-29 (canafind.gumroad.com/l/rhuxht)
GUMROAD_SLUG_TOOL_CARD_MAKER = ""
GUMROAD_SLUG_TOOL_TRIP_PLANNER = ""
GUMROAD_SLUG_TOOL_FIX_IT_BOT = ""          # Fix-It Bot (chatbot lane, 2026-11-29)
GUMROAD_SLUG_TOOL_STORY_MAKER = ""         # Storyseed (personalized stories, 2026-11-29)
GUMROAD_SLUG_TOOL_CARD_SCANNER = ""        # Card Scanner (SLATE-168 Rank 2, 2026-11-29)
GUMROAD_SLUG_TOOL_DIARY = ""               # Diary (SLATE-168 Rank 4, 2026-11-29)
GUMROAD_SLUG_TOOL_RECIPE_KEEPER = ""       # Recipe Keeper (SLATE-168 Rank 5, 2026-11-29)
GUMROAD_SLUG_TOOL_ENVELOPE_BUDGET = ""     # Envelope Budget (SLATE-168 Rank 6, 2026-11-29)
GUMROAD_SLUG_TOOL_NOTES = ""               # Notes (SLATE-168 Rank 7, 2026-11-29)
GUMROAD_SLUG_TOOL_WORKOUT_LOGGER = ""      # Workout Logger (SLATE-168 Rank 8, 2026-11-29)
GUMROAD_SLUG_TOOL_COLLAGE_MAKER = ""       # Collage Maker (SLATE-168 Rank 9, 2026-11-29)
GUMROAD_SLUG_TOOL_METRONOME = ""           # Metronome (SLATE-168 Rank 10, 2026-11-29)
GUMROAD_SLUG_TOOL_QR_MAKER = ""            # Honest QR Codes (SLATE-168 Rank 11, 2026-11-29)
GUMROAD_SLUG_TOOL_90_DAYS = ""             # 90 Days. No Later. (personalized growth, 2026-11-29)
GUMROAD_SLUG_TOOL_KEY_MASTER = ""          # Key Master (local API-key vault, 2026-11-29)
GUMROAD_SLUG_TOOL_EMAIL_TRACKER = ""       # Email Tracker (SLATE-168 Rank 12, 2026-11-29)
GUMROAD_SLUG_TOOL_DICTIONARY = ""          # Dictionary (SLATE-168 Rank 13, 2026-11-29)
GUMROAD_SLUG_TOOL_OLD_WORLD_SKILLS = ""    # Old World Skills (knowledge tests + builds, 2026-11-29)
GUMROAD_SLUG_TOOL_WEATHER = ""             # Weather (SLATE-168 Rank 14, 2026-11-29)
GUMROAD_SLUG_TOOL_ORGANIZE_PDF = ""        # Organize PDF (SLATE-168 Rank 15, 2026-11-29)
GUMROAD_SLUG_TOOL_GRAMMAR_CHECKER = ""     # Grammar Checker (SLATE-168 Rank 16, 2026-11-29)
GUMROAD_SLUG_TOOL_RADIO_CORE = ""          # Radio Core (SLATE-168 Rank 17, 2026-11-29)
GUMROAD_SLUG_TOOL_QUOTE_TO_CASH = ""       # Quote-to-Cash (SLATE-168 spaghetti Rank 18, 2026-11-29)
GUMROAD_SLUG_TOOL_WHAT_IS_THIS = ""        # What Do I Do With This? (SLATE-168 spaghetti Rank 19, 2026-11-29)
GUMROAD_SLUG_TOOL_PIANO_SESSIONS = ""      # Piano Sessions (CanaFind's order, 2026-11-29)
GUMROAD_SLUG_TOOL_SLEEP_STORY_CLUB = ""    # Sleep-Story Club (SLATE-168 spaghetti Rank 20, 2026-11-29)
GUMROAD_SLUG_TOOL_EXPLAIN_MY_BILL = ""     # Explain My Bill (SLATE-168 spaghetti Rank 21, 2026-11-29)
GUMROAD_SLUG_TOOL_SEASONAL_HOME_CHECKLIST = ""  # Seasonal Home Checklist (SLATE-168 spaghetti Rank 22, 2026-11-29)
GUMROAD_SLUG_TOOL_CONTRACTOR_DAILY_LOG = ""    # Contractor Daily Log (SLATE-168 spaghetti Rank 23, 2026-11-29)
GUMROAD_SLUG_TOOL_RENT_CHASER = ""             # Rent Chaser for Landlords (SLATE-168 spaghetti Rank 24, 2026-11-30)
GUMROAD_SLUG_TOOL_WINNIE_MUNSON_STORY_CLUB = ""  # Winnie & Munson Story Club (SLATE-168 spaghetti Rank 25, 2026-11-30)
GUMROAD_SLUG_ONEOFF_WINNIE_MUNSON_BOOK = ""      # Winnie & Munson Personalized Storybook — one-off POD book (CanaFind "Both", 2026-11-30; priced to the proven Amazon.ca anchor $24.99 CAD, Dinkleboo "Where's Harry" personalized soft-cover)
GUMROAD_SLUG_ONEOFF_WINNIE_MUNSON_ACTIVITY = ""  # Winnie & Munson Personalized Activity & Colouring Book — one-off instant PDF (CanaFind "Ok let's do 2", 2026-11-30; anchors: Crayon Kid US$6, InkChamps from US$4.99, Etsy CA$8.20 — priced $7.99 CAD, between InkChamps and the Etsy pack, under Crayon Kid's CAD equivalent)
GUMROAD_SLUG_TOOL_TOOL_LIBRARY = ""            # Tool Library (SLATE-168 spaghetti Rank 26, 2026-11-30)
GUMROAD_SLUG_TOOL_NEIGHBOURHOOD_PAPER = ""     # Neighbourhood Paper (SLATE-168 spaghetti Rank 27, 2026-11-30)
GUMROAD_SLUG_MAKER_CONSOLE = ""                # Maker Console — done-for-you storefront dashboard template, $39 CAD one-time (CanaFind "Yes" finish-first, 2026-11-30; Gumroad create pending browser step — fill slug, then verify canafind.gumroad.com/l/<slug> 200)


def gumroad_url(slug):
    # ?wanted=true lands the buyer straight on Gumroad checkout, not the
    # product page (CanaFind, 2026-11-29: "It's an extra step"). Works both
    # with the gumroad.js overlay (opens at checkout) and as a plain link.
    return f"https://canafind.gumroad.com/l/{slug}?wanted=true" if slug else ""


# ---------------------------------------------------------------------------
# Groups + tools (prices from FINAL-24.md; trials from FINAL-24.md)
# ---------------------------------------------------------------------------
GROUPS = {
    "pdf":     {"name": "PDF",            "monthly": 14.99, "slug": GUMROAD_SLUG_BUNDLE_PDF},
    "trades":  {"name": "Trades & Money", "monthly": 24.99, "slug": GUMROAD_SLUG_BUNDLE_TRADES},
    "games":   {"name": "Games",          "monthly": 1.99,  "slug": GUMROAD_SLUG_BUNDLE_GAMES},
    "life":    {"name": "Life",           "monthly": 7.99,  "slug": GUMROAD_SLUG_BUNDLE_LIFE},
    "creator": {"name": "Creator",        "monthly": 12.99, "slug": GUMROAD_SLUG_BUNDLE_CREATOR},
}
EVERYTHING = {"name": "Everything", "monthly": 39.99, "slug": GUMROAD_SLUG_BUNDLE_EVERYTHING}

# monthly=None -> no per-tool price (free tool, or no FINAL-24 price yet);
# the page then leads with the group bundle / Everything.
TOOLS = {
    # --- PDF group ---
    "pdf-tools":         {"name": "PDF Toolbox",       "group": "pdf", "monthly": 6.99,  "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_PDF_TOOLS},
    "scan-document":     {"name": "Document Scanner",  "group": "pdf", "monthly": 7.99,  "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_SCAN_DOCUMENT},
    "text-to-pdf":       {"name": "PDF Creator",       "group": "pdf", "monthly": 4.99,  "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_TEXT_TO_PDF},
    "print-prep":        {"name": "Print Prep",        "group": "pdf", "monthly": 3.99,  "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_PRINT_PREP},
    "sign-pdf":          {"name": "Sign a PDF",        "group": "pdf", "monthly": 5.99,  "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_SIGN_PDF},
    "organize-pdf":      {"name": "Organize PDF",      "group": "pdf", "monthly": None,  "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_ORGANIZE_PDF},
    "receipt-organizer": {"name": "Receipt Organizer", "group": "pdf", "monthly": 6.99,  "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_RECEIPT_ORGANIZER},
    # --- Trades & Money group ---
    "invoice-chaser":    {"name": "Invoice Chaser",    "group": "trades", "monthly": 14.00, "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_INVOICE_CHASER},
    "estimate-maker":    {"name": "Estimate Maker",    "group": "trades", "monthly": 9.99,  "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_ESTIMATE_MAKER},
    "quote-builder":     {"name": "Quote Builder",     "group": "trades", "monthly": 9.99,  "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_QUOTE_BUILDER},
    "trade-calculators": {"name": "Trade Calculators", "group": "trades", "monthly": 4.99,  "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_TRADE_CALCULATORS},
    "fraction-rafter":   {"name": "Fraction & Rafter", "group": "trades", "monthly": 4.99,  "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_FRACTION_RAFTER},
    "clinometer":        {"name": "Clinometer + Level","group": "trades", "monthly": 2.99,  "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_CLINOMETER},
    "review-request":    {"name": "Review Requests",   "group": "trades", "monthly": 29.00, "trial_days": 30, "slug": GUMROAD_SLUG_TOOL_REVIEW_REQUEST},
    "time-clock":        {"name": "Time Clock",        "group": "trades", "monthly": 19.00, "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_TIME_CLOCK},
    "email-tracker":     {"name": "Email Tracker",     "group": "trades", "monthly": 5.99,  "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_EMAIL_TRACKER},
    "quote-to-cash":     {"name": "Quote-to-Cash",     "group": "trades", "monthly": 9.99,  "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_QUOTE_TO_CASH},
    "contractor-daily-log": {"name": "Contractor Daily Log", "group": "trades", "monthly": 19.00, "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_CONTRACTOR_DAILY_LOG},
    "rent-chaser":       {"name": "Rent Chaser for Landlords", "group": "trades", "monthly": 14.00, "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_RENT_CHASER},
    # --- Games group ---
    "games":             {"name": "CanaFind Games",    "group": "games", "monthly": None,  "trial_days": 7,  "slug": ""},
    "sudoku":            {"name": "Sudoku",            "group": "games", "monthly": None,  "trial_days": 7,  "slug": ""},
    "solitaire":         {"name": "Solitaire",         "group": "games", "monthly": 1.99,  "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_SOLITAIRE},
    "chess-clock":       {"name": "Chess Clock",       "group": "games", "monthly": None,  "trial_days": 7,  "slug": ""},
    "life-path":         {"name": "Life Path",         "group": "games", "monthly": None,  "trial_days": 7,  "slug": ""},
    # --- Life group ---
    "focus-timer":       {"name": "Focus Timer",       "group": "life", "monthly": 2.99,  "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_FOCUS_TIMER},
    "75-days":           {"name": "75 Days. No Later.","group": "life", "monthly": 4.99,  "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_75_DAYS},
    "calorie-tracker":   {"name": "Calorie Tracker",   "group": "life", "monthly": 7.99,  "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_CALORIE_TRACKER},
    "lists":             {"name": "Lists",             "group": "life", "monthly": 3.99,  "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_LISTS},
    "sleep-sounds":      {"name": "Sleep Sounds",      "group": "life", "monthly": 3.99,  "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_SLEEP_SOUNDS},
    "period-tracker":    {"name": "Period Tracker",    "group": "life", "monthly": 3.99,  "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_PERIOD_TRACKER},
    "trip-planner":      {"name": "Trip Planner",      "group": "life", "monthly": None,  "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_TRIP_PLANNER},
    "fix-it-bot":        {"name": "Fix-It Bot",        "group": "life", "monthly": 4.99,  "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_FIX_IT_BOT},
    "diary":             {"name": "Diary",             "group": "life", "monthly": 4.99,  "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_DIARY},
    "recipe-keeper":     {"name": "Recipe Keeper",     "group": "life", "monthly": 4.99,  "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_RECIPE_KEEPER},
    "envelope-budget":   {"name": "Envelope Budget",   "group": "life", "monthly": 6.99,  "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_ENVELOPE_BUDGET},
    "notes":             {"name": "Notes",             "group": "life", "monthly": 2.99,  "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_NOTES},
    "workout-logger":    {"name": "Workout Logger",    "group": "life", "monthly": 4.99,  "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_WORKOUT_LOGGER},
    "dictionary":        {"name": "Dictionary",        "group": "life", "monthly": 2.99,  "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_DICTIONARY},
    "90-days":           {"name": "90 Days. No Later.","group": "life", "monthly": 9.99,  "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_90_DAYS, "pass": 29.99},  # finite 90-day pass, one-time (CanaFind, 2026-11-29) — no yearly shape
    "old-world-skills":  {"name": "Old World Skills",  "group": "life", "monthly": 6.99,  "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_OLD_WORLD_SKILLS},
    "weather":           {"name": "Weather",           "group": "life", "monthly": 2.99,  "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_WEATHER},
    "radio-core":        {"name": "Radio Core",        "group": "life", "monthly": 3.99,  "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_RADIO_CORE},
    "what-is-this":      {"name": "What Do I Do With This?", "group": "life", "monthly": 4.99, "trial_days": 7, "slug": GUMROAD_SLUG_TOOL_WHAT_IS_THIS},
    "piano-sessions":    {"name": "Piano Sessions",    "group": "life", "monthly": 9.99, "trial_days": 7, "slug": GUMROAD_SLUG_TOOL_PIANO_SESSIONS},
    "sleep-story-club":  {"name": "Sleep-Story Club",  "group": "life", "monthly": 4.99, "trial_days": 7, "slug": GUMROAD_SLUG_TOOL_SLEEP_STORY_CLUB},
    "explain-my-bill":   {"name": "Explain My Bill",   "group": "life", "monthly": 3.99, "trial_days": 7, "slug": GUMROAD_SLUG_TOOL_EXPLAIN_MY_BILL},
    "seasonal-home-checklist": {"name": "Seasonal Home Checklist", "group": "life", "monthly": 2.99, "trial_days": 7, "slug": GUMROAD_SLUG_TOOL_SEASONAL_HOME_CHECKLIST},
    "winnie-munson-story-club": {"name": "Winnie & Munson Story Club", "group": "life", "monthly": 4.99, "trial_days": 7, "slug": GUMROAD_SLUG_TOOL_WINNIE_MUNSON_STORY_CLUB,
                                 "oneoff": {"name": "Winnie & Munson Personalized Storybook", "price": 24.99, "slug": GUMROAD_SLUG_ONEOFF_WINNIE_MUNSON_BOOK},
                                 "activity": {"name": "Winnie & Munson Personalized Activity & Colouring Book", "price": 7.99, "slug": GUMROAD_SLUG_ONEOFF_WINNIE_MUNSON_ACTIVITY, "note": "one-time purchase · billed on Gumroad · instant PDF download"}},  # one-off POD book $24.99 CAD — proven Amazon.ca anchor (Dinkleboo personalized soft-cover, CanaFind 2026-11-30); printed per order, no inventory. Activity book: one-off instant PDF $7.99 CAD (CanaFind 2026-11-30) — anchors Crayon Kid US$6 / InkChamps from US$4.99 / Etsy CA$8.20; zero print cost, PDF generated on-device
    "tool-library":      {"name": "Tool Library",      "group": "life", "monthly": 2.99, "trial_days": 7, "slug": GUMROAD_SLUG_TOOL_TOOL_LIBRARY},
    # --- Creator & Business group ---
    "transcribe":        {"name": "Transcription",     "group": "creator", "monthly": 7.99, "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_TRANSCRIBE},
    "screen-recorder":   {"name": "Screen Recorder",   "group": "creator", "monthly": 6.99, "trial_days": 14, "slug": GUMROAD_SLUG_TOOL_SCREEN_RECORDER},
    "card-maker":        {"name": "Business Card Maker","group": "creator", "monthly": 3.99, "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_CARD_MAKER},
    "story-maker":       {"name": "Storyseed",         "group": "creator", "monthly": 4.99, "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_STORY_MAKER},
    "card-scanner":      {"name": "Card Scanner",      "group": "creator", "monthly": 4.99, "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_CARD_SCANNER},
    "collage-maker":     {"name": "Collage Maker",     "group": "creator", "monthly": 3.99, "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_COLLAGE_MAKER},
    "metronome":         {"name": "Metronome",         "group": "creator", "monthly": 2.99, "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_METRONOME},
    "qr-maker":          {"name": "Honest QR Codes",   "group": "creator", "monthly": 4.99, "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_QR_MAKER},
    "key-master":        {"name": "Key Master",        "group": "creator", "monthly": 2.99, "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_KEY_MASTER},
    "grammar-checker":   {"name": "Grammar Checker",   "group": "creator", "monthly": 3.99, "trial_days": 7,  "slug": GUMROAD_SLUG_TOOL_GRAMMAR_CHECKER},
    "neighbourhood-paper": {"name": "Neighbourhood Paper", "group": "creator", "monthly": 29.00, "trial_days": 30, "slug": GUMROAD_SLUG_TOOL_NEIGHBOURHOOD_PAPER},
}


def fmt_price(n):
    """$14.99 / $14 style: whole dollars drop the cents."""
    return f"${n:g}" if float(n) == int(n) else f"${n:.2f}"


def yearly(monthly):
    return round(monthly * 12, 2)


# ---------------------------------------------------------------------------
# Plans block — the one paid-plans HTML every tool page renders.
# Leads with the per-tool monthly (or the group bundle when the tool has no
# per-tool price), then the group bundle, then Everything. Yearly = 12x.
# Buy buttons appear only when the Gumroad slug constant is filled;
# otherwise an honest "opening soon" line. Unlock inputs always render.
# ---------------------------------------------------------------------------
# Gumroad overlay (CanaFind, 2026-11-29 "Free parts always"): gumroad.js opens
# the product page as a modal on OUR page when a gumroad.com/l/ link is
# clicked; "Add to cart" then goes to Gumroad checkout (themed by the store
# theme). Plain hrefs stay as-is, so if the script fails to load the link
# still works as a normal Gumroad link. Include the script ONCE per page.
GUMROAD_JS = '<script src="https://gumroad.com/js/gumroad.js"></script>'


def _buy_line(label, monthly, trial_days, slug, pass_price=None):
    url = gumroad_url(slug)
    price = fmt_price(monthly)
    # Finite-pass tools (e.g. 90-days) have no yearly shape — the secondary
    # line shows the one-time pass instead of 12 x monthly.
    alt = (f"{fmt_price(pass_price)} one-time (finite pass)" if pass_price is not None
           else f"{fmt_price(yearly(monthly))}/year")
    if url:
        trial = f"{trial_days}-day free trial, then " if trial_days else ""
        return (f'<a class="btn" style="display:block;text-align:center;margin-top:8px;" '
                f'href="{url}">{label} — {trial}{price}/mo</a>'
                f'<div style="text-align:center;font-size:12.5px;color:var(--muted);margin-top:4px;">'
                f'or {alt} · billed on Gumroad · cancel anytime</div>')
    return (f'<div style="margin-top:8px;padding:10px;border:1px dashed var(--muted);border-radius:8px;'
            f'text-align:center;font-size:13.5px;">{label} — {price}/mo (or {alt}) — '
            f'<strong>membership opening soon</strong>. Already have a CanaFind unlock code? '
            f'It works below.</div>')


def oneoff_buy_line(tool_slug, key="oneoff"):
    """Buy line for a tool's one-off product (TOOLS[slug][key] — e.g.
    the Winnie & Munson Personalized Storybook, CanaFind "Both" 2026-11-30;
    key="activity" = the Personalized Activity & Colouring Book PDF).
    Same honesty rule as _buy_line: a live Gumroad slug renders the
    checkout button; an empty slug renders "opening soon" — never a fake
    checkout. Returns '' when the tool has no such one-off product."""
    t = TOOLS.get(tool_slug) or {}
    one = t.get(key)
    if not one:
        return ""
    price = fmt_price(one["price"])
    url = gumroad_url(one["slug"])
    if url:
        return (f'<a class="btn" style="display:block;text-align:center;margin-top:8px;" '
                f'href="{url}">Order {one["name"]} — {price} CAD one-time</a>'
                f'<div style="text-align:center;font-size:12.5px;color:var(--muted);margin-top:4px;">'
                f'{one.get("note", "one-time purchase · billed on Gumroad · printed per order")}</div>')
    return (f'<div style="margin-top:8px;padding:10px;border:1px dashed var(--muted);border-radius:8px;'
            f'text-align:center;font-size:13.5px;">{one["name"]} — {price} CAD one-time — '
            f'<strong>ordering opening soon</strong>. Preview your book below; '
            f'your details stay on this device until you check out.</div>')


def plans_block(tool_slug, free_items, paid_items, note=""):
    t = TOOLS[tool_slug]
    g = GROUPS[t["group"]] if t["group"] else None
    free_lis = "\n".join(f"        <li>{i}</li>" for i in free_items)
    paid_lis = "\n".join(f"        <li>{i}</li>" for i in paid_items)

    # Lead offer: per-tool monthly when priced, else the group bundle.
    if t["monthly"] is not None:
        lead_name = f'{t["name"]} Monthly'
        lead_price = t["monthly"]
        lead_slug = t["slug"]
        lead_trial = t["trial_days"]
    else:
        lead_name = f'{g["name"]} Group'
        lead_price = g["monthly"]
        lead_slug = g["slug"]
        lead_trial = t["trial_days"]
    lead_yr = fmt_price(yearly(lead_price))
    # Finite-pass tools: no yearly line — the pass replaces it.
    tool_pass = t.get("pass") if t["monthly"] is not None else None
    lead_alt_line = (f"or {fmt_price(tool_pass)} CAD one-time — the finite 90-day pass"
                     if tool_pass is not None
                     else f"or {lead_yr} CAD / year (12 × monthly)")

    lines = [_buy_line(f"Get {lead_name}", lead_price, lead_trial, lead_slug, pass_price=tool_pass)]
    # Group bundle (skip if it IS the lead offer)
    if t["monthly"] is not None and g is not None:
        lines.append(_buy_line(f'Or the whole {g["name"]} group', g["monthly"], t["trial_days"], g["slug"]))
    # Everything
    lines.append(_buy_line("Or Everything — all CanaFind tools", EVERYTHING["monthly"], t["trial_days"], EVERYTHING["slug"]))

    # Overlay script: once per page, only when a live buy button renders.
    has_live_buy = any(gumroad_url(s) for s in
                       (lead_slug, g["slug"] if g else "", EVERYTHING["slug"]))
    overlay_js = f"\n{GUMROAD_JS}" if has_live_buy else ""

    group_note = (f' Codes for this tool, the {g["name"]} group, Everything, and legacy '
                  f'Premium codes (bought before Nov 29, 2026) all work here.') if g else ""
    note_html = f'<div style="margin-top:12px;font-size:14px;line-height:1.5;">{note}</div>' if note else ""

    return f"""  <h2 class="secttl" id="plans">Plans</h2>
  <div class="plans">
    <div class="plan">
      <h4>Free</h4>
      <div class="price">$0 <small style="font-size:13px;color:var(--muted);">forever</small></div>
      <ul>
{free_lis}
      </ul>
    </div>
    <div class="plan premium">
      <h4>{lead_name}</h4>
      <div class="price">{fmt_price(lead_price)} <small style="font-size:13px;color:var(--muted);">CAD / month</small></div>
      <div style="font-size:13px;color:var(--muted);">{lead_alt_line}</div>
      <ul>
{paid_lis}
      </ul>
      <div style="margin-top:12px;font-size:14px;line-height:1.5;">
        <strong>How it works:</strong> join on Gumroad (cancel anytime — trial end date shown up front, no surprise charge), then get your unlock code at <a href="{UNLOCK_PAGE}">the unlock page</a> with the email you paid with. Or pay by Interac e-Transfer to <strong>{ETRANSFER_EMAIL}</strong> with your email in the message and your code arrives by email within a day.
      </div>
{note_html}
      <div style="margin-top:12px;">
{chr(10).join('        ' + l for l in lines)}
      </div>
      <div style="margin-top:14px;">
        <input id="unlockEmail" type="email" placeholder="Your email">
        <input id="unlockCode" type="text" placeholder="Unlock code (TINL-XXXX-XXXX)">
        <button class="btn" style="width:100%;margin-top:4px;" onclick="unlockPremium()">Activate</button>
      </div>
      <div id="checkoutNote" style="font-size:12.5px;color:var(--muted);margin-top:9px;text-align:center;"></div>
      <div style="font-size:12.5px;color:var(--muted);margin-top:6px;text-align:center;">Monthly activations last 35 days at a time — re-enter the same code to renew while your membership is current.{group_note}</div>
    </div>
  </div>{overlay_js}
"""


def onboard_config_js(tool_slug, state_var, save_fn, premium_fn,
                      welcome_text, welcome_target, success_headline, unlocks,
                      usage_js=None, limit_line=None):
    """JS snippet wiring fkOnboard() for a tool (onboarding-before-checkout,
    2026-11-29). Price/trial/buy URL come from TOOLS — the lead offer mirrors
    plans_block: per-tool monthly when priced, else the group bundle. When no
    Gumroad slug is live yet, buyUrl is '' and the onboarding CTAs fall back
    to the #plans block (honest "opening soon" there). usage_js is a JS
    function body returning {count, limit, noun} (or {count} for count-only)."""
    t = TOOLS[tool_slug]
    g = GROUPS[t["group"]] if t["group"] else None
    if t["monthly"] is not None:
        lead_name = f'{t["name"]} Monthly'
        lead_price = t["monthly"]
        lead_slug = t["slug"]
    else:
        lead_name = f'{g["name"]} Group'
        lead_price = g["monthly"]
        lead_slug = g["slug"]
    usage = f",\n  usage: function(){{ {usage_js} }}" if usage_js else ""
    limit = f",\n  limitLine: {limit_line!r}" if limit_line else ""
    return f"""const ob = fkOnboard({{
  state: {state_var}, save: {save_fn}, isPremium: {premium_fn},
  welcome: {{ text: {welcome_text!r}, target: {welcome_target!r} }},
  success: {{ headline: {success_headline!r}, unlocks: {unlocks!r} }},
  trial: {{ days: {t["trial_days"]}, price: {fmt_price(lead_price)!r},
           label: {lead_name!r}, buyUrl: {gumroad_url(lead_slug)!r} }}{usage}{limit}
}});
ob.init();"""


def deal_config_js(tool_slug, state_var, save_fn, premium_fn):
    """JS snippet wiring fkDealBanner() for a tool (click-counter "click
    back notice", 2026-11-29). The better deal = the tool's group bundle.
    Price/trial/buy URL come from GROUPS/TOOLS — never hard-code them in
    JS. When the bundle's Gumroad slug isn't live yet, buyUrl is '' and
    the banner CTA falls back to the #plans block (honest "opening soon"
    there). Returns '' for a tool with no group (nothing honest to offer)."""
    t = TOOLS[tool_slug]
    g = GROUPS[t["group"]] if t["group"] else None
    if g is None:
        return ""
    return f"""fkDealBanner({{
  state: {state_var}, save: {save_fn}, isPremium: {premium_fn},
  deal: {{ groupName: {g["name"]!r}, price: {fmt_price(g["monthly"])!r},
          days: {t["trial_days"]}, buyUrl: {gumroad_url(g["slug"])!r} }}
}});"""


def _ct_echo_js(template):
    """Turn an echo template with {qid} placeholders into a JS function
    body: function(echoOf){ return '...' + echoOf('qid') + '...'; }"""
    import re as _re
    parts = _re.split(r"\{(\w+)\}", template)
    exprs = []
    for i, part in enumerate(parts):
        if i % 2 == 1:
            exprs.append(f"echoOf({part!r})")
        elif part:
            exprs.append(repr(part))
    return "function(echoOf){ return " + " + ".join(exprs or ["''"]) + "; }"


def ct_config_js(tool_slug, state_var="S", save_fn="save", premium_fn="isPremium"):
    """JS snippet wiring fkClickThrough() for a tool (click-through
    qualification rollout, 2026-11-29). Copy comes from ct_content.py;
    price/trial/buy URL from TOOLS — the lead offer mirrors plans_block
    (per-tool monthly when priced, else the group bundle). When no Gumroad
    slug is live yet, buyUrl is '' and the CTA falls back to #plans
    (honest "opening soon" there). Returns '' when the tool has no CT
    content. The snippet is guarded (typeof checks + try/catch) so it is
    safe to inject on any page built with shell()."""
    try:
        import os as _os, sys as _sys
        _here = _os.path.dirname(_os.path.abspath(__file__))
        if _here not in _sys.path:
            _sys.path.insert(0, _here)
        from ct_content import CT_CONTENT
    except Exception:
        return ""
    c = CT_CONTENT.get(tool_slug)
    if not c or tool_slug not in TOOLS:
        return ""
    import json as _json
    t = TOOLS[tool_slug]
    g = GROUPS[t["group"]] if t["group"] else None
    if t["monthly"] is not None:
        lead_name = f'{t["name"]} Monthly'
        lead_price = t["monthly"]
        lead_slug = t["slug"]
    elif g is not None:
        lead_name = f'{g["name"]} Group'
        lead_price = g["monthly"]
        lead_slug = g["slug"]
    else:
        return ""
    has_used = c.get("has_used") or "S.ob && (S.ob.welcomed || S.ob.successes)"
    target = c.get("target")
    target_js = repr(target) if target else "null"
    questions_js = _json.dumps(c["questions"], ensure_ascii=False)
    free_js = _json.dumps(c["free"], ensure_ascii=False)
    monthly_js = _json.dumps(c["monthly"], ensure_ascii=False)
    return f"""try {{
  if (typeof {state_var} !== 'undefined' && typeof {save_fn} === 'function' &&
      typeof {premium_fn} === 'function' && typeof fkClickThrough === 'function') {{
    const fkCt = fkClickThrough({{
      state: {state_var}, save: {save_fn}, isPremium: {premium_fn},
      hasUsed: function(){{ try {{ return !!({has_used}); }} catch(e){{ return false; }} }},
      intro: {{ headline: {c["headline"]!r}, text: {c["text"]!r} }},
      questions: {questions_js},
      result: {{ echoLine: {_ct_echo_js(c["echo"])} }},
      free: {free_js},
      monthly: {monthly_js},
      trial: {{ days: {t["trial_days"]}, price: {fmt_price(lead_price)!r},
               label: {lead_name!r}, buyUrl: {gumroad_url(lead_slug)!r} }},
      target: {target_js},
      onDone: function(){{ try {{ if ({state_var}.ob) {{ {state_var}.ob.welcomed = true; {save_fn}(); }} const w = document.getElementById('fkWelcome'); if (w) w.innerHTML = ''; }} catch(e){{}} }}
    }});
    fkCt.init();
  }}
}} catch(e) {{}}"""


def accepted_salts_js(tool_slug):
    """JS array literal of accepted salts, for hand-written pages."""
    return "[" + ", ".join(f"'{s}'" for s in accepted_salts(tool_slug)) + "]"


def unlock_js_snippet(tool_slug, state_var, save_fn, apply_fn):
    """Group-aware unlock JS for hand-written pages (pdf-tools pattern).
    Replaces the old single-salt expectedCode/unlockPremium. Legacy codes
    unlock permanently; scoped codes activate for 35 days."""
    salts = accepted_salts_js(tool_slug)
    return f"""const FK_LEGACY_SALT = '{LEGACY_SALT}';
const FK_ACCEPTED_SALTS = {salts};
async function fkCodeFor(email, salt){{
  const data = new TextEncoder().encode(email.trim().toLowerCase() + salt);
  const buf = await crypto.subtle.digest('SHA-256', data);
  const hex = [...new Uint8Array(buf)].map(b=>b.toString(16).padStart(2,'0')).join('').toUpperCase();
  return 'TINL-' + hex.slice(0,4) + '-' + hex.slice(4,8);
}}
async function fkMatchedSalt(email, code){{
  for(const salt of FK_ACCEPTED_SALTS){{ if(code === await fkCodeFor(email, salt)) return salt; }}
  return null;
}}
async function unlockPremium(){{
  const email = document.getElementById('unlockEmail').value.trim();
  const code = document.getElementById('unlockCode').value.trim().toUpperCase();
  const note = document.getElementById('checkoutNote');
  if(!email || !code){{ note.textContent = 'Enter your email and your unlock code.'; return; }}
  const salt = await fkMatchedSalt(email, code);
  if(salt){{
    {state_var}.premium = true;
    {state_var}.premiumUntil = (salt === FK_LEGACY_SALT) ? 0 : Date.now() + 35*24*3600*1000;
    {state_var}.email = email; {save_fn}(); {apply_fn}();
    note.textContent = 'Unlocked. Welcome in.';
  }} else {{
    note.textContent = 'That code does not match that email. Check both and try again.';
  }}
}}
function fkIsPremium(){{ return !!{state_var}.premium && (!{state_var}.premiumUntil || {state_var}.premiumUntil > Date.now()); }}"""
