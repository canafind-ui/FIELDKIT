#!/usr/bin/env python3
"""FIELDKIT CLICK-THROUGH CONTENT (CanaFind, 2026-11-29: "the redo on all the
pages .. click thru qualification. Test everything everywhere.").

Per-tool copy for the one-page-at-a-time click-through intro
(shared/clickthrough.js). pricing.ct_config_js() turns an entry here into
the fkClickThrough() call; price/trial/buy URL come from pricing.TOOLS —
never put prices in this file.

Entry shape:
  headline  — screen 1 title (plain words)
  text      — screen 1 body (what it does, one or two sentences)
  questions — exactly 2 qualifier taps: {id, q, options:[{value,label,echo}]}
  echo      — screen 3 sentence; {qid} placeholders fill with the chosen
              option's echo text
  free / monthly — plain-text lists for screen 3 (mirror the page's own
              plans_block copy, HTML stripped — clickthrough.js escapes)
  target    — CSS selector to scroll to on "Try it free" (or None)
  has_used  — JS expression (truthy = returning user, skip the intro);
              evaluated against the tool's state S inside try/catch
"""

CT_CONTENT = {
    # ------------------------------------------------------------------
    # Trades & Money
    # ------------------------------------------------------------------
    "estimate-maker": {
        "headline": "Estimates that look like you mean business",
        "text": "Price the job, put an expiry date on it, and download a clean estimate PDF — then convert it to an invoice in one tap when the customer says yes. Free, no sign-up.",
        "questions": [
            {"id": "volume", "q": "How many estimates do you send in a month?", "options": [
                {"value": "few", "label": "A couple", "echo": "a couple of estimates a month"},
                {"value": "some", "label": "Three to ten", "echo": "three to ten estimates a month"},
                {"value": "many", "label": "More than ten", "echo": "more than ten estimates a month"}]},
            {"id": "now", "q": "How do you send estimates today?", "options": [
                {"value": "paper", "label": "Paper or a text message", "echo": "by paper or text"},
                {"value": "doc", "label": "A doc I retype each time", "echo": "with a doc you retype each time"},
                {"value": "app", "label": "Another app", "echo": "with another app"}]},
        ],
        "echo": "You send {volume}, {now}. Here, the PDF builds itself — and the price holds until the date you set.",
        "free": ["Estimate PDF generator, unlimited PDFs", "Up to 3 active estimates (open or accepted)", "Convert to invoice + JSON export", "Last 3 clients in the client book", "No sign-up; data stays on your device"],
        "monthly": ["Everything in Free", "Unlimited active estimates", "Full saved client book", "No reminder banner"],
        "target": "#make",
        "has_used": "S.estimates.length > 0",
    },
    "quote-builder": {
        "headline": "Quotes with the math done for you",
        "text": "Labour in one section, materials in the other, your markup on top — then a clean quote PDF with terms, validity date, and deposit, ready to send.",
        "questions": [
            {"id": "volume", "q": "How many quotes do you build in a month?", "options": [
                {"value": "few", "label": "A couple", "echo": "a couple of quotes a month"},
                {"value": "some", "label": "Three to ten", "echo": "three to ten quotes a month"},
                {"value": "many", "label": "More than ten", "echo": "more than ten quotes a month"}]},
            {"id": "pain", "q": "What eats the most time today?", "options": [
                {"value": "math", "label": "Markup and deposit math", "echo": "the markup and deposit math"},
                {"value": "format", "label": "Making it look professional", "echo": "making it look professional"},
                {"value": "terms", "label": "Terms and validity dates", "echo": "terms and validity dates"}]},
        ],
        "echo": "You build {volume}, and {pain} eats the time. This does that part for you.",
        "free": ["Quote PDF generator, unlimited PDFs", "Up to 3 active quotes (open or accepted)", "Labour + materials + markup + deposit math", "Last 3 clients in the client book", "No sign-up; data stays on your device"],
        "monthly": ["Everything in Free", "Unlimited active quotes", "Full saved client book", "No reminder banner"],
        "target": "#make",
        "has_used": "S.quotes.length > 0",
    },
    "review-request": {
        "headline": "Ask every happy customer for a review",
        "text": "One message, sent the same way every time: a ready-to-send text or email with your Google review link, a QR code for the counter, and follow-ups that track themselves.",
        "questions": [
            {"id": "volume", "q": "How many jobs do you finish in a month?", "options": [
                {"value": "few", "label": "A handful", "echo": "a handful of jobs a month"},
                {"value": "some", "label": "Ten to thirty", "echo": "ten to thirty jobs a month"},
                {"value": "many", "label": "More than thirty", "echo": "more than thirty jobs a month"}]},
            {"id": "now", "q": "How do you ask for reviews today?", "options": [
                {"value": "never", "label": "I mostly don't", "echo": "mostly don't ask"},
                {"value": "verbal", "label": "I mention it in person", "echo": "mention it in person"},
                {"value": "manual", "label": "I text people by hand", "echo": "text people by hand"}]},
        ],
        "echo": "You finish {volume} and {now}. Set the link up once — every ask after that is two taps.",
        "free": ["5 review requests with follow-up tracking", "Friendly message, ready to text or email", "QR code (PNG) + printable tent card", "Request log + counts", "No sign-up; customer data stays on your device"],
        "monthly": ["Everything in Free", "Unlimited review requests", "All message styles — Short & direct, Professional, or write your own", "No reminder banner"],
        "target": "#setup",
        "has_used": "S.requests.length > 0 || (S.biz && S.biz.link)",
    },
    "time-clock": {
        "headline": "A time clock for the shop door",
        "text": "Tap your name, enter your PIN, done. Timesheets total themselves, and the CSV goes straight to payroll. Free for 3 employees.",
        "questions": [
            {"id": "crew", "q": "How many people are on the crew?", "options": [
                {"value": "small", "label": "Three or fewer", "echo": "a crew of three or fewer"},
                {"value": "mid", "label": "Four to ten", "echo": "a crew of four to ten"},
                {"value": "big", "label": "More than ten", "echo": "a crew of more than ten"}]},
            {"id": "now", "q": "How do hours get tracked today?", "options": [
                {"value": "paper", "label": "Paper timesheets", "echo": "paper timesheets"},
                {"value": "memory", "label": "Memory and texts", "echo": "memory and texts"},
                {"value": "app", "label": "A paid app, per seat", "echo": "a paid app that charges per seat"}]},
        ],
        "echo": "You run {crew}, tracked with {now}. Here it's one flat rate — never per seat.",
        "free": ["3 employees with PIN clock in/out", "Timesheet totals + shift list", "CSV export for payroll", "Punch fixing in Admin", "No sign-up; punches stay on your device"],
        "monthly": ["Everything in Free", "Unlimited employees — flat per business, never per seat", "No reminder banner"],
        "target": "#admin",
        "has_used": "S.employees.length > 0 || S.punches.length > 0",
    },
    "email-tracker": {
        "headline": "Know when your email was opened",
        "text": "Track opens with no “Sent with…” signature, ever. Works in any app that sends HTML email — Gmail, Outlook, Apple Mail and more.",
        "questions": [
            {"id": "volume", "q": "How many emails a month do you need to track?", "options": [
                {"value": "few", "label": "A few important ones", "echo": "a few important emails a month"},
                {"value": "some", "label": "Five to twenty", "echo": "five to twenty emails a month"},
                {"value": "many", "label": "More than twenty", "echo": "more than twenty emails a month"}]},
            {"id": "why", "q": "What are you sending?", "options": [
                {"value": "quotes", "label": "Quotes and invoices", "echo": "quotes and invoices"},
                {"value": "proposals", "label": "Proposals and applications", "echo": "proposals and applications"},
                {"value": "followup", "label": "Follow-ups that go quiet", "echo": "follow-ups that go quiet"}]},
        ],
        "echo": "You track {volume} — mostly {why}. You'll see the open count and the time, with nothing added to your signature.",
        "free": ["5 active trackers", "Open counts + times, no signature ever", "Works in Gmail, Outlook, Apple Mail & more", "Automatic-open flags (Apple Mail, proxies)", "Backup export free forever", "No account, no extension, no ads"],
        "monthly": ["Everything in Free", "Unlimited trackers", "Link-click tracking — see which links get clicked", "CSV export of every open and click", "Search across all your trackers"],
        "target": None,
        "has_used": "S.trackers.length > 0",
    },
    # ------------------------------------------------------------------
    # PDF group
    # ------------------------------------------------------------------
    "print-prep": {
        "headline": "Print it the size you actually want",
        "text": "Lay out images and PDF pages on the paper you have — size, margins, orientation, fit or fill, one to four per sheet — with a live preview and a print-ready PDF at the end.",
        "questions": [
            {"id": "what", "q": "What are you printing?", "options": [
                {"value": "photos", "label": "Photos", "echo": "photos"},
                {"value": "docs", "label": "Documents and forms", "echo": "documents and forms"},
                {"value": "labels", "label": "Labels, cards, handouts", "echo": "labels, cards and handouts"}]},
            {"id": "pain", "q": "What goes wrong today?", "options": [
                {"value": "size", "label": "Wrong size every time", "echo": "the size comes out wrong"},
                {"value": "margins", "label": "Margins eat the edges", "echo": "margins eat the edges"},
                {"value": "waste", "label": "Wasted paper and ink", "echo": "paper and ink get wasted"}]},
        ],
        "echo": "You're printing {what}, and {pain}. Preview it here first — the PDF comes out the size you set.",
        "free": ["Letter + A4 paper, portrait or landscape", "1 item per sheet, Fit mode", "All margin settings, live preview", "No sign-up; files never leave your device"],
        "monthly": ["Everything in Free", "Legal + photo sizes (4×6, 5×7, 8×10)", "2-up and 4-up layouts", "Fill mode — cover the cell, crop the edges", "Saved presets", "No reminder banner"],
        "target": None,
        "has_used": "S.presets.length > 0",
    },
    "receipt-organizer": {
        "headline": "Receipts, filed before tax time",
        "text": "Snap a receipt, check the details OCR filled in, and it's filed — searchable, categorized, and totalled for tax time. All on your device.",
        "questions": [
            {"id": "volume", "q": "How many receipts do you keep in a month?", "options": [
                {"value": "few", "label": "A handful", "echo": "a handful of receipts a month"},
                {"value": "some", "label": "Ten to thirty", "echo": "ten to thirty receipts a month"},
                {"value": "many", "label": "A shoebox full", "echo": "a shoebox full of receipts"}]},
            {"id": "now", "q": "Where do they live today?", "options": [
                {"value": "box", "label": "A box or the truck console", "echo": "a box or the truck console"},
                {"value": "photos", "label": "Photos on my phone", "echo": "photos on your phone"},
                {"value": "app", "label": "An accounting app", "echo": "an accounting app"}]},
        ],
        "echo": "You keep {volume}, living in {now}. Snap, check, filed — with totals ready when taxes come.",
        "free": ["Photo scan + OCR auto-fill (vendor, date, total)", "Up to 10 receipts", "Categories, search, and running totals", "No sign-up; data stays on your device"],
        "monthly": ["Everything in Free", "Unlimited receipts", "CSV + PDF export (tax-time totals by category)", "No reminder banner"],
        "target": None,
        "has_used": "S.receipts.length > 0",
    },
    # ------------------------------------------------------------------
    # Creator & Business
    # ------------------------------------------------------------------
    "transcribe": {
        "headline": "Recordings to text, nothing uploaded",
        "text": "Turn recordings into text without uploading them anywhere — the speech model runs in your browser, on your device. Text, SRT and VTT subtitles included.",
        "questions": [
            {"id": "what", "q": "What are you transcribing?", "options": [
                {"value": "interviews", "label": "Interviews and meetings", "echo": "interviews and meetings"},
                {"value": "video", "label": "Videos that need subtitles", "echo": "videos that need subtitles"},
                {"value": "notes", "label": "Voice notes and lectures", "echo": "voice notes and lectures"}]},
            {"id": "length", "q": "How long are the recordings?", "options": [
                {"value": "short", "label": "A few minutes", "echo": "a few minutes long"},
                {"value": "mid", "label": "Under an hour", "echo": "under an hour"},
                {"value": "long", "label": "Hours long", "echo": "hours long"}]},
        ],
        "echo": "You're transcribing {what}, {length}. It all runs here — your audio never leaves the device.",
        "free": ["Clips up to 3 minutes", "Fast English model, unlimited clips", "TXT + SRT + VTT downloads", "Record from your microphone", "No sign-up; audio never leaves your device"],
        "monthly": ["Everything in Free", "Long files — interviews, lectures, meetings (up to 4 hours)", "Accurate model — better with accents and noise", "No reminder banner"],
        "target": None,
        "has_used": "S.last && S.last.text",
    },
    "screen-recorder": {
        "headline": "Record your screen. No cap, no watermark.",
        "text": "Record your screen, a window or a tab — with narration if you want it — and download the file. No time limit, no watermark, no uploads.",
        "questions": [
            {"id": "what", "q": "What are you recording?", "options": [
                {"value": "tutorials", "label": "Tutorials and how-tos", "echo": "tutorials and how-tos"},
                {"value": "bugs", "label": "Bug reports and demos", "echo": "bug reports and demos"},
                {"value": "lessons", "label": "Lessons and walkthroughs", "echo": "lessons and walkthroughs"}]},
            {"id": "pain", "q": "What bugs you about other recorders?", "options": [
                {"value": "cap", "label": "The 5-minute cap", "echo": "the 5-minute cap"},
                {"value": "watermark", "label": "Watermarks", "echo": "watermarks"},
                {"value": "upload", "label": "Forced uploads and accounts", "echo": "forced uploads and accounts"}]},
        ],
        "echo": "You're recording {what}, and {pain} is the problem elsewhere. None of that here — record as long as you need.",
        "free": ["Unlimited recording length — no 5-minute cap", "No watermark, ever", "Screen, window or tab + microphone", "Pause / resume, download-so-far safety net", "No sign-up; recordings never leave your device"],
        "monthly": ["Everything in Free", "Trim — cut the dead air off either end", "Saved presets — your setup, one tap", "No reminder banner"],
        "target": None,
        "has_used": "S.presets.length > 0",
    },
    "card-maker": {
        "headline": "Business cards, print-ready",
        "text": "Design a card, preview it live, and download a print-ready PDF — 10-up sheet for home printing, single card with bleed for the print shop, QR contact code included.",
        "questions": [
            {"id": "who", "q": "Who are the cards for?", "options": [
                {"value": "me", "label": "Me", "echo": "yourself"},
                {"value": "crew", "label": "Me and my crew", "echo": "you and your crew"},
                {"value": "clients", "label": "Clients I make them for", "echo": "clients you make them for"}]},
            {"id": "print", "q": "Where will they print?", "options": [
                {"value": "home", "label": "At home or the office", "echo": "at home or the office"},
                {"value": "shop", "label": "A print shop", "echo": "a print shop"},
                {"value": "both", "label": "Both", "echo": "both home and print shop"}]},
        ],
        "echo": "Cards for {who}, printed {print}. Both PDFs are covered — 10-up sheet and single card with bleed.",
        "free": ["Classic template, unlimited PDFs", "10-up print sheet + single-card bleed PDF", "QR vCard + photo/logo", "1 saved design", "No sign-up; designs stay on your device"],
        "monthly": ["Everything in Free", "All 4 templates (Top Band, Centred, Dark)", "Unlimited saved designs", "No reminder banner"],
        "target": None,
        "has_used": "S.designs.length > 0 || (S.fields && S.fields.name)",
    },
    "card-scanner": {
        "headline": "Business cards into contacts",
        "text": "Snap a business card, check the details OCR filled in, and it's a contact — downloadable to your phone as a vCard. All on your device, with export never locked.",
        "questions": [
            {"id": "volume", "q": "How many cards do you collect?", "options": [
                {"value": "few", "label": "A few a month", "echo": "a few cards a month"},
                {"value": "some", "label": "A stack after every event", "echo": "a stack after every event"},
                {"value": "many", "label": "A drawer full already", "echo": "a drawer full already"}]},
            {"id": "now", "q": "Where do they end up today?", "options": [
                {"value": "drawer", "label": "A drawer or the truck", "echo": "a drawer or the truck"},
                {"value": "photos", "label": "Photos on my phone", "echo": "photos on your phone"},
                {"value": "typed", "label": "I type them in by hand", "echo": "typed in by hand"}]},
        ],
        "echo": "You collect {volume}, ending up in {now}. Scan, check, save — then send it to your phone as a contact.",
        "free": ["Photo scan + OCR auto-fill (name, title, company, contacts)", "Up to 10 cards, searchable", "Per-card vCard download — free forever", "JSON backup + import, always free", "Duplicate warning on every save", "No sign-up; data stays on your device"],
        "monthly": ["Everything in Free", "Unlimited cards", "Bulk vCard (.vcf) + CSV export for your phone or CRM", "Full duplicate check across all cards", "No reminder banner"],
        "target": None,
        "has_used": "S.cards.length > 0",
    },
    "collage-maker": {
        "headline": "Collages with no watermark, ever",
        "text": "Make the collage, keep it clean. No watermark on any plan — and your photos never leave your device.",
        "questions": [
            {"id": "what", "q": "What's the collage for?", "options": [
                {"value": "social", "label": "Social posts and stories", "echo": "social posts and stories"},
                {"value": "family", "label": "Family and gifts", "echo": "family and gifts"},
                {"value": "work", "label": "Work — before/after, listings", "echo": "work, like before/after shots and listings"}]},
            {"id": "pain", "q": "What bugs you about other collage apps?", "options": [
                {"value": "watermark", "label": "Watermarks on exports", "echo": "watermarks on exports"},
                {"value": "upload", "label": "Uploading my photos", "echo": "uploading your photos"},
                {"value": "ads", "label": "Ads everywhere", "echo": "ads everywhere"}]},
        ],
        "echo": "Collages for {what} — and {pain} is the deal-breaker elsewhere. Here: no watermark, no upload, no ads.",
        "free": ["5 layouts + square shape", "No watermark — ever", "1080px PNG/JPG export", "1 caption + star & heart stickers", "3 saved designs (settings only)", "No account, no install, no ads, no trackers"],
        "monthly": ["Everything in Free", "All 10 layouts — up to nine photos", "Every shape — Portrait, Story, Wide, Photo", "3000px print exports + transparent PNG", "Gap, padding & rounded-corner controls", "Banner & outline text, full sticker set, unlimited saved designs"],
        "target": None,
        "has_used": "S.designs.length > 0",
    },
    "metronome": {
        "headline": "Set the tempo. Hit Start. Play.",
        "text": "No account, no consent wall — the first screen is the metronome. 30–300 BPM, tap tempo, subdivisions, count-in.",
        "questions": [
            {"id": "instrument", "q": "What do you play?", "options": [
                {"value": "guitar", "label": "Guitar or bass", "echo": "guitar or bass"},
                {"value": "keys", "label": "Piano or keys", "echo": "piano or keys"},
                {"value": "drums", "label": "Drums or another instrument", "echo": "drums or another instrument"}]},
            {"id": "use", "q": "How will you use it?", "options": [
                {"value": "practice", "label": "Solo practice", "echo": "solo practice"},
                {"value": "band", "label": "With a band or teacher", "echo": "with a band or teacher"},
                {"value": "speed", "label": "Building speed on hard parts", "echo": "building speed on hard parts"}]},
        ],
        "echo": "You play {instrument}, mostly {use}. Tempo's set in two taps — the rest is playing.",
        "free": ["30–300 BPM + tap tempo", "Quarter, eighth & triplet subdivisions", "2/4, 3/4, 4/4, 6/8 + count-in", "3 click sounds + pendulum visual", "5 saved presets", "No account, no consent wall, no ads, no trackers"],
        "monthly": ["Everything in Free", "Sixteenths, quintuplets & sextuplets", "Odd meters — 5/4, 7/8, 9/8, 12/8", "Custom accents — strong / weak / silent per beat", "Practice trainer — tempo ramps while you play", "Rimshot & cowbell + unlimited presets"],
        "target": None,
        "has_used": "S.presets.length > 0",
    },
    "qr-maker": {
        "headline": "QR codes that can never be switched off",
        "text": "Your link goes in the squares — no server in the middle, no trial to lapse. Codes you make here keep working forever.",
        "questions": [
            {"id": "what", "q": "What will the code point to?", "options": [
                {"value": "site", "label": "A website or menu", "echo": "a website or menu"},
                {"value": "wifi", "label": "Wi-Fi or a contact card", "echo": "Wi-Fi or a contact card"},
                {"value": "pay", "label": "Payment or review links", "echo": "payment or review links"}]},
            {"id": "where", "q": "Where will it live?", "options": [
                {"value": "print", "label": "Printed — signs, cards, flyers", "echo": "printed on signs, cards or flyers"},
                {"value": "screen", "label": "On screens and posts", "echo": "on screens and posts"},
                {"value": "both", "label": "Both", "echo": "both print and screens"}]},
        ],
        "echo": "A code for {what}, living {where}. Static codes never deactivate — print it once, it works for good.",
        "free": ["Website + text codes, unlimited", "Black on white, up to 512px PNG", "5 saved designs", "Codes never deactivate — no server in the middle", "No account, no ads, no trackers"],
        "monthly": ["Everything in Free", "Wi-Fi, contact card, email, text & call builders", "Go-links + UTM builder — count scans in your own analytics", "Custom colours + centre logo, up to 2048px", "Bulk list → printable sheet (up to 60 codes)", "Unlimited saved designs"],
        "target": None,
        "has_used": "S.saved.length > 0",
    },
    "key-master": {
        "headline": "Your API keys, locked on your own device",
        "text": "Inventory, health dates, rotation links, and a leak scan — encrypted with your passphrase, on this computer only. No account, no server copy.",
        "questions": [
            {"id": "volume", "q": "How many keys are you juggling?", "options": [
                {"value": "few", "label": "A handful", "echo": "a handful of keys"},
                {"value": "some", "label": "Five to twenty", "echo": "five to twenty keys"},
                {"value": "many", "label": "More than twenty", "echo": "more than twenty keys"}]},
            {"id": "pain", "q": "What's the biggest headache?", "options": [
                {"value": "find", "label": "Finding which key is where", "echo": "finding which key is where"},
                {"value": "expiry", "label": "Keys expiring without warning", "echo": "keys expiring without warning"},
                {"value": "leak", "label": "Wondering if one leaked", "echo": "wondering if one leaked"}]},
        ],
        "echo": "You're juggling {volume}, and {pain} is the headache. The vault keeps the inventory; the leak scan runs on-device.",
        "free": ["Up to 5 keys in the encrypted vault", "Leak scan — paste or drop a file, runs on-device", "Service templates with rotation links", "Expiry + health tracking, one-click copy", "Encrypted backup export/import — always free"],
        "monthly": ["Everything in Free", "Unlimited keys", "Bulk .env import — a whole project in one paste"],
        "target": None,
        "has_used": "S.blob",
    },
    "story-maker": {
        "headline": "A story with their name in it",
        "text": "Personalized stories grown from your details: a hero with their name, their world, and a gentle lesson woven through — written fresh in seconds, with safety rules built in for every age.",
        "questions": [
            {"id": "who", "q": "Who is the story for?", "options": [
                {"value": "kids", "label": "A little one (about 3–7)", "echo": "a little one"},
                {"value": "family", "label": "An older kid (about 8–12)", "echo": "an older kid"},
                {"value": "grown", "label": "A grown-up", "echo": "a grown-up"}]},
            {"id": "when", "q": "When will you read it?", "options": [
                {"value": "bedtime", "label": "Bedtime", "echo": "bedtime"},
                {"value": "birthday", "label": "A birthday or special day", "echo": "a birthday or special day"},
                {"value": "rainy", "label": "Rainy days and car rides", "echo": "rainy days and car rides"}]},
        ],
        "echo": "A story for {who}, ready for {when}. One free story every day — name, world, and lesson included.",
        "free": ["1 new story every day", "Kids, Family & Grown-up modes with safety rules", "Short & medium lengths", "Copy any story to share", "No sign-up"],
        "monthly": ["Everything in Free", "Unlimited stories — bedtime, birthdays, rainy days", "Saved library on your device (up to 50 stories)", "Printable PDF of any story for the family binder"],
        "target": None,
        "has_used": "S.library.length > 0 || S.genCount > 0",
    },
    # ------------------------------------------------------------------
    # Life
    # ------------------------------------------------------------------
    "calorie-tracker": {
        "headline": "The barcode scanner the big apps paywalled — free",
        "text": "Log what you eat with a free barcode scanner and a diary that never leaves your device. The feature the big trackers paywalled — free here, forever.",
        "questions": [
            {"id": "goal", "q": "What's the goal?", "options": [
                {"value": "lose", "label": "Lose weight", "echo": "losing weight"},
                {"value": "gain", "label": "Gain muscle", "echo": "gaining muscle"},
                {"value": "watch", "label": "Just keep an eye on it", "echo": "keeping an eye on it"}]},
            {"id": "now", "q": "How do you track today?", "options": [
                {"value": "app", "label": "A big-name app", "echo": "a big-name app"},
                {"value": "paper", "label": "Paper or notes", "echo": "paper or notes"},
                {"value": "nothing", "label": "I don't — starting now", "echo": "starting from scratch"}]},
        ],
        "echo": "You're {goal}, coming from {now}. Barcode lookup and search are free forever here — scan and log.",
        "free": ["Barcode lookup + food search — free forever", "Full daily diary with macro totals", "Last 7 days of history", "MyFitnessPal CSV import", "No sign-up; diary stays on your device"],
        "monthly": ["Everything in Free", "Full history — every day you've ever logged", "CSV export of your whole diary", "No reminder banner"],
        "target": None,
        "has_used": "S.entries.length > 0",
    },
    "lists": {
        "headline": "Lists nobody can shut down but you",
        "text": "The simple list app, built for people who got burned: your lists live on your device, export in open formats any time, and nobody can shut them down but you.",
        "questions": [
            {"id": "what", "q": "What kind of lists?", "options": [
                {"value": "groceries", "label": "Groceries and errands", "echo": "groceries and errands"},
                {"value": "work", "label": "Work and projects", "echo": "work and projects"},
                {"value": "everything", "label": "Everything, honestly", "echo": "a bit of everything"}]},
            {"id": "burned", "q": "Did an app shut down on you before?", "options": [
                {"value": "yes", "label": "Yes — lost my lists", "echo": "lost lists when an app shut down"},
                {"value": "worried", "label": "Not yet, but I worry", "echo": "worry about losing them"},
                {"value": "no", "label": "No, just want simple", "echo": "just want something simple"}]},
        ],
        "echo": "Lists for {what} — and you {burned}. Export here is guaranteed, in open formats, any time.",
        "free": ["Up to 5 lists, unlimited items", "Due dates + overdue flags", "Guaranteed export (JSON + plain text)", "Import from Wunderlist / To Do / text files", "No sign-up; lists stay on your device"],
        "monthly": ["Everything in Free", "Unlimited lists", "No reminder banner"],
        "target": None,
        "has_used": "S.lists.length > 0",
    },
    "sleep-sounds": {
        "headline": "Rain, ocean, deep brown noise",
        "text": "Synthesized live in your browser, with a fade-out sleep timer. No account, no streaming, no trial trap.",
        "questions": [
            {"id": "use", "q": "When do you listen?", "options": [
                {"value": "sleep", "label": "Falling asleep", "echo": "falling asleep"},
                {"value": "focus", "label": "Focusing or working", "echo": "focusing or working"},
                {"value": "baby", "label": "Settling a baby or kids", "echo": "settling a baby or kids"}]},
            {"id": "sound", "q": "Which sound works for you?", "options": [
                {"value": "rain", "label": "Rain", "echo": "rain"},
                {"value": "ocean", "label": "Ocean", "echo": "the ocean"},
                {"value": "noise", "label": "Brown noise / fan hum", "echo": "brown noise"}]},
        ],
        "echo": "For {use}, with {sound}. Set the timer, let it fade — no account standing between you and sleep.",
        "free": ["3 sounds free forever (rain, brown noise, ocean)", "Sleep timer with gentle fade-out", "Breathing pacer (all patterns)", "No sign-up; works offline after first load"],
        "monthly": ["Everything in Free", "All 6 sounds (adds pink noise, wind, fan)", "Mixer — layer sounds, each with its own volume", "No reminder banner"],
        "target": None,
        "has_used": "S.timerMin > 0 || (S.volumes && Object.keys(S.volumes).length > 0)",
    },
    "period-tracker": {
        "headline": "Your cycle, kept on your device",
        "text": "Your cycle calendar and symptom log, kept entirely on your device — no account, no upload, no ads. Estimates are labelled as estimates, and your data is yours to export or delete.",
        "questions": [
            {"id": "track", "q": "What do you want to track?", "options": [
                {"value": "period", "label": "Period dates", "echo": "period dates"},
                {"value": "symptoms", "label": "Symptoms and mood", "echo": "symptoms and mood"},
                {"value": "both", "label": "Both, plus estimates", "echo": "dates, symptoms, and estimates"}]},
            {"id": "privacy", "q": "How much does privacy matter here?", "options": [
                {"value": "lots", "label": "A lot — no uploads, period", "echo": "privacy matters a lot"},
                {"value": "some", "label": "Somewhat", "echo": "privacy matters somewhat"},
                {"value": "simple", "label": "I just want it simple", "echo": "you just want it simple"}]},
        ],
        "echo": "Tracking {track} — and {privacy}. Nothing leaves this device, and delete-everything is always free.",
        "free": ["Full calendar + day logging (flow, symptoms, notes)", "Period & ovulation estimates from your logs", "Last 90 days of history on screen", "Import a backup + delete everything, always free", "No sign-up; data stays on your device"],
        "monthly": ["Everything in Free", "Unlimited history — every cycle you have logged", "Export backup (JSON) + CSV for your records", "Symptom patterns across your full history"],
        "target": None,
        "has_used": "S.periodStarts.length > 0",
    },
    "diary": {
        "headline": "A diary that never uploads your words",
        "text": "Your daily journal, kept entirely on your device — no account, no upload, no ads. Export your whole diary any time, free forever, and take it anywhere.",
        "questions": [
            {"id": "habit", "q": "How often do you write?", "options": [
                {"value": "daily", "label": "Most days", "echo": "most days"},
                {"value": "weekly", "label": "A few times a week", "echo": "a few times a week"},
                {"value": "starting", "label": "Starting the habit now", "echo": "starting the habit now"}]},
            {"id": "keep", "q": "What matters most?", "options": [
                {"value": "private", "label": "It stays private", "echo": "it stays private"},
                {"value": "export", "label": "I can take it anywhere", "echo": "you can take it anywhere"},
                {"value": "simple", "label": "Simple, no fuss", "echo": "simple, no fuss"}]},
        ],
        "echo": "Writing {habit}, and what matters is {keep}. Export is free forever — your past is never behind a paywall.",
        "free": ["Write entries with mood, tags, photos & stars", "Full-text search + tag & month filters", "Keep 30 entries", "Export (JSON + Markdown), import & delete — free forever", "No sign-up; data stays on your device"],
        "monthly": ["Everything in Free", "Unlimited entries — years of writing", "Streaks & full writing stats", "On This Day — past entries from this date"],
        "target": "#write",
        "has_used": "S.entries.length > 0",
    },
    "recipe-keeper": {
        "headline": "Your cookbook, on your device",
        "text": "Import recipes, scale servings, build a grocery list, and export everything any time, free forever. No account, no upload, no ads.",
        "questions": [
            {"id": "volume", "q": "How many recipes do you keep?", "options": [
                {"value": "few", "label": "A dozen favourites", "echo": "a dozen favourites"},
                {"value": "some", "label": "Dozens", "echo": "dozens of recipes"},
                {"value": "many", "label": "Hundreds, scattered everywhere", "echo": "hundreds, scattered everywhere"}]},
            {"id": "now", "q": "Where do they live today?", "options": [
                {"value": "bookmarks", "label": "Bookmarks and screenshots", "echo": "bookmarks and screenshots"},
                {"value": "paper", "label": "Paper cards and cookbooks", "echo": "paper cards and cookbooks"},
                {"value": "app", "label": "Another app", "echo": "another app"}]},
        ],
        "echo": "You keep {volume}, living in {now}. Import them once — then scale servings and build the grocery list in taps.",
        "free": ["Import from link, paste, or by hand", "Clean cards + servings scaler + print", "Keep 25 recipes", "Grocery list, one recipe at a time", "Export (JSON + Markdown), import & delete — free forever"],
        "monthly": ["Everything in Free", "Unlimited recipes — the whole collection", "Cook mode — one step at a time, big text, timers, screen stays awake", "Combine recipes into one merged grocery list"],
        "target": None,
        "has_used": "S.recipes.length > 0",
    },
    "envelope-budget": {
        "headline": "Every dollar gets an envelope",
        "text": "Manual budgeting that lives entirely on your device — no bank login, ever. Imports your Mint or YNAB history, and exports free forever.",
        "questions": [
            {"id": "who", "q": "Whose budget is it?", "options": [
                {"value": "me", "label": "Just mine", "echo": "just yours"},
                {"value": "household", "label": "The household's", "echo": "the household's"},
                {"value": "biz", "label": "Mine plus a side business", "echo": "yours plus a side business"}]},
            {"id": "now", "q": "How do you budget today?", "options": [
                {"value": "app", "label": "An app with my bank login", "echo": "an app with your bank login"},
                {"value": "sheet", "label": "A spreadsheet", "echo": "a spreadsheet"},
                {"value": "head", "label": "In my head, mostly", "echo": "mostly in your head"}]},
        ],
        "echo": "A budget for {who}, tracked with {now}. No bank login here — manual entry, your device, your numbers.",
        "free": ["6 envelopes with monthly budgets", "Manual entry + Mint / YNAB / bank CSV import", "Last 3 months of history", "Export (JSON + CSV), import & delete — free forever", "No bank login, no account, no ads"],
        "monthly": ["Everything in Free", "Unlimited envelopes — the whole household", "Full history — every month, searchable", "Rollover envelopes — leftovers carry forward", "Printable monthly report"],
        "target": None,
        "has_used": "S.envelopes.length > 0 || S.transactions.length > 0",
    },
    "notes": {
        "headline": "Colour notes. Folders actually free.",
        "text": "Write it, colour it, file it — on your device only, with export that never costs a cent.",
        "questions": [
            {"id": "what", "q": "What do you jot down?", "options": [
                {"value": "ideas", "label": "Ideas and drafts", "echo": "ideas and drafts"},
                {"value": "lists", "label": "Lists and reminders", "echo": "lists and reminders"},
                {"value": "work", "label": "Work notes and details", "echo": "work notes and details"}]},
            {"id": "organize", "q": "How do you keep them sorted?", "options": [
                {"value": "folders", "label": "Folders", "echo": "folders"},
                {"value": "colours", "label": "Colours", "echo": "colours"},
                {"value": "pile", "label": "One big pile, search later", "echo": "one big pile, searched later"}]},
        ],
        "echo": "Notes for {what}, sorted by {organize}. Folders are free and unlimited here — no upgrade nag for filing.",
        "free": ["50 notes in 8 colours", "Folders — free, unlimited, forever", "Search + folder & colour filters", "Export (JSON, Markdown, text), import & delete — free forever", "No account, no ads, no trackers"],
        "monthly": ["Everything in Free", "Unlimited notes — the whole pile", "Pin to top — important notes stay first", "Archive — put done notes away without deleting", "Sort your way — title, colour, or date made"],
        "target": None,
        "has_used": "S.notes.length > 0",
    },
    "workout-logger": {
        "headline": "Log the workout. Keep the targets.",
        "text": "Target reps are free here — always — and your training history lives on your device, exportable any time.",
        "questions": [
            {"id": "train", "q": "How do you train?", "options": [
                {"value": "weights", "label": "Weights at the gym", "echo": "weights at the gym"},
                {"value": "home", "label": "At home, dumbbells or bodyweight", "echo": "at home with dumbbells or bodyweight"},
                {"value": "mixed", "label": "A mix of everything", "echo": "a mix of everything"}]},
            {"id": "track", "q": "What do you track?", "options": [
                {"value": "sets", "label": "Sets, reps, weight", "echo": "sets, reps and weight"},
                {"value": "targets", "label": "Targets to beat next time", "echo": "targets to beat next time"},
                {"value": "prs", "label": "Personal records", "echo": "personal records"}]},
        ],
        "echo": "Training {train}, tracking {track}. Target reps stay free — log today's session and see the volume add up.",
        "free": ["30 workouts with full exercise logging", "Target reps — free, always", "Sets, weight, reps & volume totals", "CSV + JSON export, import & delete — free forever", "No account, no install, no ads, no trackers"],
        "monthly": ["Everything in Free", "Unlimited workouts — full history, nothing hidden", "Personal records — best lifts, volume bests & 1RM estimates", "Routines — save a workout as a template, start it in one tap", "Records & totals across your whole history"],
        "target": None,
        "has_used": "S.workouts.length > 0",
    },
    "dictionary": {
        "headline": "Type a word. Get the meaning.",
        "text": "No ads, no account — common words work offline, the rest are kept on your device after one lookup.",
        "questions": [
            {"id": "use", "q": "What do you look up most?", "options": [
                {"value": "reading", "label": "Words I meet while reading", "echo": "words you meet while reading"},
                {"value": "writing", "label": "The right word while writing", "echo": "the right word while writing"},
                {"value": "study", "label": "Words I'm studying", "echo": "words you're studying"}]},
            {"id": "save", "q": "Do you keep words to learn later?", "options": [
                {"value": "yes", "label": "Yes — I collect them", "echo": "you collect words to learn"},
                {"value": "sometimes", "label": "Sometimes", "echo": "you sometimes save words"},
                {"value": "no", "label": "No, just look and go", "echo": "you look and go"}]},
        ],
        "echo": "Looking up {use} — and {save}. Unlimited lookups, no ads, and saved words wait on your device.",
        "free": ["Unlimited lookups — built-in offline core + online entries", "Pronunciation, examples & synonyms where available", "25 saved words + word of the day", "Last 20 lookups in history", "JSON backup export — always free", "No ads, no account, no trackers"],
        "monthly": ["Everything in Free", "Unlimited saved words", "Flashcards — study your saved words", "Full history — every word you have looked up", "CSV word-list export for study apps and printouts"],
        "target": "#lookup",
        "has_used": "S.saved.length > 0 || S.history.length > 0",
    },
    "weather": {
        "headline": "The forecast as one clear graph",
        "text": "No ads, no account, no location tracking. Open it and the next hours are one graph — temperature, rain and snow amounts, wind — with official Canadian alerts and radar on the same page.",
        "questions": [
            {"id": "check", "q": "When do you check the weather most?", "options": [
                {"value": "morning", "label": "Morning — planning the day", "echo": "in the morning, planning the day"},
                {"value": "work", "label": "Before outdoor work", "echo": "before outdoor work"},
                {"value": "storm", "label": "When weather is coming", "echo": "when weather is coming"}]},
            {"id": "pain", "q": "What bugs you about weather apps?", "options": [
                {"value": "ads", "label": "Ads and pop-ups", "echo": "ads and pop-ups"},
                {"value": "paywall", "label": "Paywalls on basics", "echo": "paywalls on basics"},
                {"value": "clutter", "label": "Too much clutter to read", "echo": "too much clutter to read"}]},
        ],
        "echo": "You check {check} — and {pain} is the deal-breaker elsewhere. Here the graph is the first screen, with no ads on any plan.",
        "free": ["Current conditions + next 24 hours as one graph", "3-day outlook", "Official Canadian alerts + radar snapshot", "2 saved places + your location", "No ads, no account, no tracking — on any plan"],
        "monthly": ["Everything in Free", "7-day hourly graph — plan the whole week", "7-day outlook with daily highs, lows & precipitation totals", "Unlimited saved places", "Hourly CSV export for work logs and records"],
        "target": "#forecast",
        "has_used": "S.places.length > 0 || S.lastPlace",
    },
    "fix-it-bot": {
        "headline": "A plain-spoken neighbour for your house",
        "text": "Describe what's broken and get the likely cause, the fix, the parts list in Canadian dollars — and an honest verdict on whether it's yours to fix or a pro's.",
        "questions": [
            {"id": "home", "q": "What kind of home?", "options": [
                {"value": "house", "label": "A house", "echo": "a house"},
                {"value": "condo", "label": "A condo or apartment", "echo": "a condo or apartment"},
                {"value": "rental", "label": "A rental I look after", "echo": "a rental you look after"}]},
            {"id": "handy", "q": "How handy are you?", "options": [
                {"value": "diy", "label": "I fix most things myself", "echo": "you fix most things yourself"},
                {"value": "some", "label": "Small jobs, yes", "echo": "small jobs are yours"},
                {"value": "pro", "label": "I call a pro — after I understand it", "echo": "you call a pro, after understanding it"}]},
        ],
        "echo": "Looking after {home} — and {handy}. Describe the problem; you'll get the likely cause and an honest fix-or-call verdict.",
        "free": ["3 diagnoses a month — full answers, not teasers", "Risk level + step-by-step fix on every diagnosis", "Seasonal Canadian home checklist", "No sign-up; journal data stays on your device"],
        "monthly": ["Everything in Free", "Unlimited diagnoses, every month", "Home journal — saved fixes, appliance notes, next-due reminders", "Full parts & tools lists with Canadian price ranges"],
        "target": None,
        "has_used": "S.journal.length > 0 || S.chat.length > 0",
    },
    "90-days": {
        "headline": "Ninety days. Then you graduate and leave.",
        "text": "Ninety days to a mind that works on purpose, a plan you follow, and a skill in your hands — then you graduate and leave. Start with the 2-minute intake.",
        "questions": [
            {"id": "focus", "q": "What needs work first?", "options": [
                {"value": "mind", "label": "My thinking and focus", "echo": "your thinking and focus"},
                {"value": "plan", "label": "Planning and follow-through", "echo": "planning and follow-through"},
                {"value": "skill", "label": "A hands-on skill", "echo": "a hands-on skill"}]},
            {"id": "time", "q": "How much time a day, honestly?", "options": [
                {"value": "five", "label": "Five minutes", "echo": "five minutes a day"},
                {"value": "fifteen", "label": "Fifteen minutes", "echo": "fifteen minutes a day"},
                {"value": "thirty", "label": "Thirty minutes", "echo": "thirty minutes a day"}]},
        ],
        "echo": "First up: {focus}, at {time}. The intake takes two minutes and builds your 90-day map.",
        "free": ["2-minute intake + your plan brief", "Days 1–7 in full — lesson + task daily", "Your 90-day map to preview", "No account, no ads, no trackers — data stays on your device"],
        "monthly": ["Everything in Free", "All 90 days — THINK, PLAN, BUILD", "Weekly scorecards with keep / drop / adjust", "Graduation certificate + your system as a PDF you keep forever", "One skill track of your choice, lean kit to weekend build"],
        "target": None,
        "has_used": "S.intake",
    },
    "old-world-skills": {
        "headline": "Learn it. Pass the test. Do the build.",
        "text": "Online knowledge, tested and built. Pick a skill — the Axe skill is free in full. Learn it, pass the test, do the build, earn the badge.",
        "questions": [
            {"id": "skill", "q": "Which skill first?", "options": [
                {"value": "axe", "label": "Axe sharpening & restoration", "echo": "axe sharpening and restoration"},
                {"value": "fire", "label": "Fire starting & safety", "echo": "fire starting and safety"},
                {"value": "engine", "label": "Small engine basics", "echo": "small engine basics"}]},
            {"id": "why", "q": "Why learn it?", "options": [
                {"value": "self", "label": "Be more self-sufficient", "echo": "be more self-sufficient"},
                {"value": "save", "label": "Stop paying for simple fixes", "echo": "stop paying for simple fixes"},
                {"value": "pass", "label": "Pass it on to my kids", "echo": "pass it on to your kids"}]},
        ],
        "echo": "Starting with {skill} — to {why}. The Axe skill is free in full: lesson, test, and build.",
        "free": ["Axe Sharpening & Restoration in full — lesson, test, and build", "Every lesson readable — all six skills", "Progress, streak, and free backup export on your device", "No account, no ads, no trackers"],
        "monthly": ["Everything in Free", "Tests + build checklists for all six skills", "Skill badges — Axe Hand, Edge Keeper, Rope Hand, Fire Keeper, Engine Hand, Pantry Keeper", "New skills as they land, included while you are a member"],
        "target": None,
        "has_used": "S.progress",
    },
    "sleep-story-club": {
        "headline": "A new bedtime story, every night",
        "text": "A calm, personalized bedtime story for your child every night — their name, their story-friend, a gentle theme — ending with the hero drifting off to sleep. Read it yourself or let the device read aloud.",
        "questions": [
            {"id": "who", "q": "Who is the story for?", "options": [
                {"value": "one", "label": "One little one", "echo": "one little one"},
                {"value": "two", "label": "Two kids", "echo": "two kids"},
                {"value": "crew", "label": "The whole crew", "echo": "the whole crew"}]},
            {"id": "now", "q": "How does bedtime reading go today?", "options": [
                {"value": "repeat", "label": "Same three books on repeat", "echo": "the same three books on repeat"},
                {"value": "makeup", "label": "I make stories up on the spot", "echo": "stories made up on the spot"},
                {"value": "screens", "label": "Screens I'd rather skip", "echo": "screens you'd rather skip"}]},
        ],
        "echo": "Stories for {who} — no more {now}. Tonight's story takes one tap, and it ends with eyes closing.",
        "free": ["1 new bedtime story every night", "Little band (about 3–5), 5-minute stories", "1 child profile + story-friend", "Read-aloud + dim night view", "Last 5 stories kept + built-in cosy stories anytime", "Backup export — free forever"],
        "monthly": ["Everything in Free", "Unlimited stories every night", "All age bands + 10-minute stories", "Series continuity — same friend and world, last-night callbacks", "Up to 4 child profiles", "Full library (100 stories) with favourites"],
        "target": "#tonight",
        "has_used": "S.library.length > 0 || S.genCount > 0",
    },
    "explain-my-bill": {
        "headline": "Your bill, in plain English",
        "text": "Paste a utility, internet, or phone bill and get a plain-English breakdown: what each charge is, what's normal, and what's worth questioning — with questions to ask before you pay.",
        "questions": [
            {"id": "bill", "q": "Which bill is confusing you?", "options": [
                {"value": "utility", "label": "Electricity, gas, or water", "echo": "an electricity, gas, or water bill"},
                {"value": "phone", "label": "Phone or internet", "echo": "a phone or internet bill"},
                {"value": "other", "label": "Something else", "echo": "another kind of bill"}]},
            {"id": "worry", "q": "What worries you most?", "options": [
                {"value": "jump", "label": "It jumped for no reason", "echo": "a sudden jump"},
                {"value": "fees", "label": "Fees I don't understand", "echo": "fees you don't understand"},
                {"value": "pay", "label": "Whether I should pay it as-is", "echo": "whether to pay it as-is"}]},
        ],
        "echo": "You've got {bill} with {worry}. Paste it below — account numbers are hidden on your device before anything is explained.",
        "free": ["3 bill explanations a month", "Plain-English breakdown of every charge", "What's normal vs. worth questioning", "On-device privacy check hides account numbers first", "Built-in instant scan works even offline", "Backup export — free forever"],
        "monthly": ["Everything in Free", "Unlimited explanations", "Ready-to-use call script for questioning a charge", "Saved explanations + full history", "Downloadable report for your records"],
        "target": "#explain",
        "has_used": "S.history.length > 0 || S.genCount > 0",
    },
    "seasonal-home-checklist": {
        "headline": "What your home needs this month",
        "text": "A monthly do-this-now checklist for Canadian homes — by climate zone, with plain steps, time estimates, and honest call-a-pro lines. Check tasks off, add your own, print the month.",
        "questions": [
            {"id": "zone", "q": "Which climate do you live in?", "options": [
                {"value": "west", "label": "West Coast — mild and wet", "echo": "the mild, wet West Coast"},
                {"value": "cold", "label": "Prairies or North — deep cold", "echo": "deep-cold country"},
                {"value": "east", "label": "Central or Atlantic — freeze-thaw", "echo": "freeze-thaw country"}]},
            {"id": "pain", "q": "What catches you out most?", "options": [
                {"value": "winter", "label": "Winter prep left too late", "echo": "winter prep left too late"},
                {"value": "water", "label": "Water — pipes, sump, leaks", "echo": "water trouble"},
                {"value": "forget", "label": "Just forgetting the small jobs", "echo": "forgotten small jobs"}]},
        ],
        "echo": "You live in {zone} and get caught by {pain}. This month's list is below — start with the quick wins.",
        "free": ["This month's full checklist for your zone", "Check off, skip, and add notes on every task", "5 custom tasks of your own", "Print this month + backup export — free forever", "No account, no ads, no trackers"],
        "monthly": ["Everything in Free", "The full year — all 12 months, every zone", "Year planner you can print", "Unlimited custom tasks", "Full history across years"],
        "target": "#thismonth",
        "has_used": "Object.keys(S.done || {}).length > 0 || (S.custom || []).length > 0",
    },
    "contractor-daily-log": {
        "headline": "The day's work, written up in two minutes",
        "text": "Dictate or type what happened on site and get a clean written daily report — work done, materials, delays, tomorrow's plan — with photos filed beside it. All on your device.",
        "questions": [
            {"id": "jobs", "q": "How many jobs are you running at once?", "options": [
                {"value": "one", "label": "One at a time", "echo": "one job at a time"},
                {"value": "few", "label": "Two or three", "echo": "two or three jobs at once"},
                {"value": "many", "label": "More than three", "echo": "a full board of jobs"}]},
            {"id": "now", "q": "How do you keep daily records today?", "options": [
                {"value": "memory", "label": "Memory and phone photos", "echo": "memory and phone photos"},
                {"value": "paper", "label": "A paper notebook", "echo": "a paper notebook"},
                {"value": "app", "label": "A paid construction app", "echo": "a paid construction app"}]},
        ],
        "echo": "You run {jobs}, recorded with {now}. Here the report writes itself from your notes — and the photos stay filed with the day.",
        "free": ["One active job, daily reports in minutes", "Dictate or type — report formats itself", "3 photos a day, filed with the log", "Last 14 days visible + backup export free forever", "No account, no ads, no trackers"],
        "monthly": ["Everything in Free", "Unlimited jobs + full history", "10 photos a day with captions", "CSV job summary for the office", "No reminder banner"],
        "target": "#today",
        "has_used": "(S.logs || []).length > 0 || (S.jobs || []).length > 0",
    },
    "rent-chaser": {
        "headline": "Rent due? The reminder is already written",
        "text": "Keep a simple rent ledger for your units and get polite-to-firm rent reminders on a schedule — ready to send in one tap from your own phone or email. All on your device.",
        "questions": [
            {"id": "units", "q": "How many units do you look after?", "options": [
                {"value": "one", "label": "Just one", "echo": "one unit"},
                {"value": "few", "label": "Two to five", "echo": "a handful of units"},
                {"value": "many", "label": "More than five", "echo": "a full rent roll"}]},
            {"id": "now", "q": "How do you chase late rent today?", "options": [
                {"value": "text", "label": "Texts I write each time", "echo": "texts written fresh each time"},
                {"value": "memory", "label": "Memory and good intentions", "echo": "memory and good intentions"},
                {"value": "software", "label": "Paid property software", "echo": "paid property software"}]},
        ],
        "echo": "You look after {units}, chasing rent with {now}. Here every month's reminder is written for you — polite first, firmer later — and the ledger keeps the record straight.",
        "free": ["Two units with a monthly rent ledger", "Polite-to-firm reminders, ready to send", "Mark paid and the chasing stops", "Backup export, import + delete free forever", "No account, no ads, no trackers"],
        "monthly": ["Everything in Free", "Unlimited units + full rent history", "Late-fee letters from your own lease figures", "Rent receipts + CSV rent roll", "No reminder banner"],
        "target": "#ledger",
        "has_used": "(S.units || []).length > 0 || (S.payments || []).length > 0",
    },
    "winnie-munson-story-club": {
        "headline": "A new Winnie & Munson story every week",
        "text": "Winnie the cream prairie jackrabbit in her red scarf and Munson the calm grey bunny in teal — a new illustrated story every week, plus fresh adventures written for your reader by name. Read it yourself or let the device read aloud.",
        "questions": [
            {"id": "who", "q": "Who is story time for?", "options": [
                {"value": "little", "label": "A little one (about 3–5)", "echo": "a little one"},
                {"value": "middle", "label": "An older kid (about 6–8)", "echo": "an older kid"},
                {"value": "crew", "label": "The whole crew", "echo": "the whole crew"}]},
            {"id": "when", "q": "When do you read together?", "options": [
                {"value": "bedtime", "label": "Bedtime", "echo": "bedtime"},
                {"value": "weekend", "label": "Weekend mornings", "echo": "weekend mornings"},
                {"value": "whenever", "label": "Whenever we can", "echo": "whenever you can"}]},
        ],
        "echo": "Stories for {who}, ready for {when}. This week\u2019s story is one tap away — and a fresh adventure with their name in it takes one more.",
        "free": ["This week\u2019s illustrated story + the last two weeks", "1 fresh AI adventure every week", "Read-aloud + print + copy", "Last 5 saved stories kept", "Backup export — free forever"],
        "monthly": ["Everything in Free", "The full 12-story shelf, every week", "Unlimited fresh adventures, all age bands + 10-minute reads", "Series continuity — last adventure remembered", "Full library (100 stories) with favourites"],
        "target": "#thisweek",
        "has_used": "S.library.length > 0 || (S.weeksRead || []).length > 0",
    },
    "tool-library": {
        "headline": "Lend the drill. Remember who has it.",
        "text": "A simple lending board for your tools: list what you can lend, track who has what and when it's due back, and keep a wishlist of what you want to borrow. All on your device — share the board as a link or a plain list.",
        "questions": [
            {"id": "lend", "q": "What do you lend most?", "options": [
                {"value": "power", "label": "Power tools — drill, saw, sander", "echo": "power tools"},
                {"value": "yard", "label": "Yard gear — mower, trimmer, ladder", "echo": "yard gear"},
                {"value": "mixed", "label": "A bit of everything", "echo": "a bit of everything"}]},
            {"id": "pain", "q": "What goes wrong today?", "options": [
                {"value": "forget", "label": "I forget who has what", "echo": "forgetting who has what"},
                {"value": "late", "label": "Things come back late (or not at all)", "echo": "late returns"},
                {"value": "buy", "label": "I buy tools I use once", "echo": "buying tools you use once"}]},
        ],
        "echo": "You lend {lend}, and {pain} is the headache. List your tools below — every loan gets a borrower and a due date, and the board shows what's out at a glance.",
        "free": ["List up to 15 lendable tools", "Track loans, due dates & overdue flags", "Wishlist of 10 tools you want to borrow", "Share board link + plain-text list", "Backup export, import + delete free forever", "No account, no ads, no trackers"],
        "monthly": ["Everything in Free", "Unlimited tools + wishlist", "Full loan history — every loan, searchable", "Printable lending sheet + CSV ledger", "No reminder banner"],
        "target": "#board",
        "has_used": "(S.tools || []).length > 0 || (S.loans || []).length > 0",
    },
    # ------------------------------------------------------------------
    # Template-pattern tools (pdf-tools / trade-calculators / games /
    # focus-timer / 75-days / trip-planner) — has_used uses each tool's
    # own state variable name.
    # ------------------------------------------------------------------
    "pdf-tools": {
        "headline": "Eight PDF jobs. Zero uploads.",
        "text": "Scan, merge, split, compress, rotate, images to PDF, text to PDF, sign — done right in your browser. No uploads, no accounts, no waiting on a server.",
        "questions": [
            {"id": "job", "q": "What do you need to do today?", "options": [
                {"value": "merge", "label": "Merge or split PDFs", "echo": "merge or split PDFs"},
                {"value": "scan", "label": "Scan a document", "echo": "scan a document"},
                {"value": "sign", "label": "Sign or shrink one", "echo": "sign or shrink a PDF"}]},
            {"id": "privacy", "q": "Do your files contain anything private?", "options": [
                {"value": "yes", "label": "Yes — taxes, contracts, ID", "echo": "your files are private"},
                {"value": "some", "label": "Some of them", "echo": "some of your files are private"},
                {"value": "no", "label": "Nothing sensitive", "echo": "nothing sensitive in them"}]},
        ],
        "echo": "You need to {job} — and {privacy}. Everything here runs on your device, so nothing is ever uploaded.",
        "free": ["All eight PDF tools", "Merge up to 3 files at a time", "3 operations per day, per tool", "Files never leave your device"],
        "monthly": ["Everything in Free", "Unlimited files and operations", "No reminder banner"],
        "target": None,
        "has_used": "PT.usage && Object.keys(PT.usage).length > 0",
    },
    "scan-document": {
        "headline": "Photo of a page in. Clean PDF out.",
        "text": "Turn a photo of a page into a clean, straightened PDF — right in your browser. No watermark stamped across your document. Ever.",
        "questions": [
            {"id": "what", "q": "What are you scanning?", "options": [
                {"value": "forms", "label": "Forms and documents", "echo": "forms and documents"},
                {"value": "receipts", "label": "Receipts and records", "echo": "receipts and records"},
                {"value": "notes", "label": "Notes and pages", "echo": "notes and pages"}]},
            {"id": "pain", "q": "What bugs you about scanner apps?", "options": [
                {"value": "watermark", "label": "Watermarks on my scans", "echo": "watermarks on your scans"},
                {"value": "paywall", "label": "Paywall after the work", "echo": "a paywall after the work"},
                {"value": "upload", "label": "Uploading private pages", "echo": "uploading private pages"}]},
        ],
        "echo": "Scanning {what} — and {pain} is the problem elsewhere. No watermark here, and the page never leaves your device.",
        "free": ["All eight PDF tools", "Merge up to 3 files at a time", "3 operations per day, per tool", "Files never leave your device"],
        "monthly": ["Everything in Free", "Unlimited files and operations", "OCR text extraction on scanned pages", "No reminder banner"],
        "target": None,
        "has_used": "PT.usage && Object.keys(PT.usage).length > 0",
    },
    "text-to-pdf": {
        "headline": "Paste text. Get a clean PDF.",
        "text": "Paste or type plain text and get a clean, properly paginated PDF — with an optional title, your choice of font size, page size and margins. Nothing is uploaded.",
        "questions": [
            {"id": "what", "q": "What's the text?", "options": [
                {"value": "letter", "label": "A letter or document", "echo": "a letter or document"},
                {"value": "notes", "label": "Notes or a list", "echo": "notes or a list"},
                {"value": "draft", "label": "A draft or manuscript", "echo": "a draft or manuscript"}]},
            {"id": "why", "q": "Why a PDF?", "options": [
                {"value": "send", "label": "To send it cleanly", "echo": "send it cleanly"},
                {"value": "print", "label": "To print it properly", "echo": "print it properly"},
                {"value": "keep", "label": "To file it away", "echo": "file it away"}]},
        ],
        "echo": "Turning {what} into a PDF to {why}. Set the title, size and margins — the file builds on your device.",
        "free": ["All eight PDF tools", "Merge up to 3 files at a time", "3 operations per day, per tool", "Files never leave your device"],
        "monthly": ["Everything in Free", "Unlimited files and operations", "No reminder banner"],
        "target": None,
        "has_used": "PT.usage && Object.keys(PT.usage).length > 0",
    },
    "sign-pdf": {
        "headline": "Sign it. Flatten it. Done.",
        "text": "Draw your signature with a mouse or finger (or type it), place it on the page, and download the signed PDF — flattened in, right here in your browser. Nothing is uploaded.",
        "questions": [
            {"id": "what", "q": "What are you signing?", "options": [
                {"value": "contract", "label": "A contract or agreement", "echo": "a contract or agreement"},
                {"value": "form", "label": "A form", "echo": "a form"},
                {"value": "letter", "label": "A letter or approval", "echo": "a letter or approval"}]},
            {"id": "how", "q": "How do you want to sign?", "options": [
                {"value": "draw", "label": "Draw it with finger or mouse", "echo": "draw it"},
                {"value": "type", "label": "Type it", "echo": "type it"},
                {"value": "either", "label": "Either works", "echo": "either way"}]},
        ],
        "echo": "Signing {what} — you'll {how}. The signature flattens into the page, and the file never leaves your device.",
        "free": ["All eight PDF tools", "Merge up to 3 files at a time", "3 operations per day, per tool", "Files never leave your device"],
        "monthly": ["Everything in Free", "Unlimited files and operations", "No reminder banner"],
        "target": None,
        "has_used": "PT.usage && Object.keys(PT.usage).length > 0",
    },
    "organize-pdf": {
        "headline": "Every page in its place",
        "text": "Open a PDF and every page becomes a card you can see. Drag pages into order, turn the sideways ones upright, drop the blanks — then save once. It all happens in your browser; nothing is uploaded.",
        "questions": [
            {"id": "job", "q": "What's wrong with your PDF?", "options": [
                {"value": "order", "label": "Pages out of order", "echo": "pages out of order"},
                {"value": "sideways", "label": "Sideways or upside-down pages", "echo": "sideways or upside-down pages"},
                {"value": "blanks", "label": "Blank or extra pages", "echo": "blank or extra pages"}]},
            {"id": "now", "q": "How do you fix it today?", "options": [
                {"value": "paid", "label": "A paid PDF program", "echo": "a paid PDF program"},
                {"value": "upload", "label": "An upload website", "echo": "an upload website"},
                {"value": "live", "label": "I live with it", "echo": "living with it"}]},
        ],
        "echo": "Your PDF has {job} — and today means {now}. Here you see every page, fix it by eye, and save on your own device.",
        "free": ["Visual page cards with thumbnails", "Reorder, rotate & delete pages", "PDFs up to 20 pages", "3 organized saves per day", "Files never leave your device"],
        "monthly": ["Everything in Free", "Unlimited pages — long reports welcome", "Unlimited organized saves", "No reminder banner"],
        "target": "#organize",
        "has_used": "S.usage && S.usage.count > 0",
    },
    "trade-calculators": {
        "headline": "Jobsite math, solved on the spot",
        "text": "Eight free calculators for the jobs Canadians actually do — concrete, lumber, roofing, paint, fractions, rafters, stairs and a phone level. Metric and imperial, no sign-up.",
        "questions": [
            {"id": "job", "q": "What's the job?", "options": [
                {"value": "concrete", "label": "Concrete or lumber", "echo": "concrete or lumber"},
                {"value": "roof", "label": "Roofing or paint", "echo": "roofing or paint"},
                {"value": "layout", "label": "Fractions, rafters, stairs", "echo": "fractions, rafters or stairs"}]},
            {"id": "units", "q": "Metric or imperial?", "options": [
                {"value": "imperial", "label": "Imperial — feet and inches", "echo": "imperial"},
                {"value": "metric", "label": "Metric", "echo": "metric"},
                {"value": "both", "label": "Both, depending on the job", "echo": "both"}]},
        ],
        "echo": "Working out {job}, in {units}. Every calculator here does both — enter it the way you read it.",
        "free": ["All calculators, fully usable", "Metric and imperial", "No sign-up"],
        "monthly": ["Everything in Free", "Saved calculation history on this device", "Printable quote sheets for every calculation", "No reminder banner"],
        "target": ".tool",
        "has_used": "TC.history.length > 0 || (TC.ob && TC.ob.successes > 0)",
    },
    "fraction-rafter": {
        "headline": "Tape-measure math without the headache",
        "text": "Enter fractions the way you read them — 3 1/2, 5' 3 1/2\", or 160 cm — and get exact answers in fractions, decimals and metric. Rafter and stair layout included.",
        "questions": [
            {"id": "job", "q": "What are you laying out?", "options": [
                {"value": "fractions", "label": "Fraction math on the tape", "echo": "fraction math on the tape"},
                {"value": "rafters", "label": "Rafters and roof cuts", "echo": "rafters and roof cuts"},
                {"value": "stairs", "label": "Stairs and stringers", "echo": "stairs and stringers"}]},
            {"id": "pain", "q": "What slows you down today?", "options": [
                {"value": "convert", "label": "Converting fractions to decimals", "echo": "converting fractions to decimals"},
                {"value": "angles", "label": "Plumb and seat angles", "echo": "plumb and seat angles"},
                {"value": "layout", "label": "Riser and run layout", "echo": "riser and run layout"}]},
        ],
        "echo": "Laying out {job} — and {pain} slows you down. Enter it the way you read it; the exact answer comes back.",
        "free": ["All calculators, fully usable", "Metric and imperial", "No sign-up"],
        "monthly": ["Everything in Free", "Saved calculation history on this device", "Printable quote sheets for every calculation", "No reminder banner"],
        "target": ".tool",
        "has_used": "TC.history.length > 0 || (TC.ob && TC.ob.successes > 0)",
    },
    "clinometer": {
        "headline": "Your phone is already an angle finder",
        "text": "Live tilt readout, a bubble level, and a camera sighting mode — no app install, no ads, camera mode included free.",
        "questions": [
            {"id": "job", "q": "What are you levelling or sighting?", "options": [
                {"value": "posts", "label": "Posts, fences, framing", "echo": "posts, fences or framing"},
                {"value": "roof", "label": "Roof pitch and slopes", "echo": "roof pitch and slopes"},
                {"value": "hang", "label": "Hanging and mounting", "echo": "hanging and mounting"}]},
            {"id": "tool", "q": "What do you use today?", "options": [
                {"value": "level", "label": "A bubble level", "echo": "a bubble level"},
                {"value": "app", "label": "An app full of ads", "echo": "an app full of ads"},
                {"value": "eye", "label": "Eyeballing it", "echo": "eyeballing it"}]},
        ],
        "echo": "Working on {job}, currently with {tool}. Live readout, bubble level and camera sighting — free, no install.",
        "free": ["All calculators, fully usable", "Metric and imperial", "No sign-up"],
        "monthly": ["Everything in Free", "Saved calculation history on this device", "Printable quote sheets for every calculation", "No reminder banner"],
        "target": ".tool",
        "has_used": "TC.history.length > 0 || (TC.ob && TC.ob.successes > 0)",
    },
    "solitaire": {
        "headline": "Klondike, the way it should be",
        "text": "Classic Klondike — build the four foundations from Ace to King. One daily deal, the same shuffle for everyone today, plus unlimited free play. No ads between games, ever.",
        "questions": [
            {"id": "play", "q": "How do you play?", "options": [
                {"value": "daily", "label": "The daily deal, every day", "echo": "the daily deal, every day"},
                {"value": "streak", "label": "Free play, chasing a streak", "echo": "free play, chasing a streak"},
                {"value": "relax", "label": "Just to relax", "echo": "just to relax"}]},
            {"id": "draw", "q": "Draw 1 or draw 3?", "options": [
                {"value": "one", "label": "Draw 1 — kinder", "echo": "draw 1"},
                {"value": "three", "label": "Draw 3 — classic", "echo": "draw 3"},
                {"value": "either", "label": "Depends on the day", "echo": "either"}]},
        ],
        "echo": "You play {play}, {draw}. No ads between games — deal the cards.",
        "free": ["Klondike Solitaire — daily deal, undo, draw 1 or 3, streaks and stats", "The daily Sudoku + unlimited free-play puzzles", "Life Path number + birthday number", "No sign-up"],
        "monthly": ["Everything in Free", "Solitaire daily-deal archive — replay any past day's deal", "Unlimited Sudoku hints", "Daily-puzzle archive — replay any past day", "Printable puzzle packs — 4 puzzles per page", "Full numerology report", "No reminder banner"],
        "target": None,
        "has_used": "G.solitaire && G.solitaire.played > 0",
    },
    "chess-clock": {
        "headline": "A proper two-player chess clock",
        "text": "For the kitchen table — tap your side after your move, increments included, and a red low-time warning when the scramble starts.",
        "questions": [
            {"id": "game", "q": "What are you timing?", "options": [
                {"value": "chess", "label": "Chess", "echo": "chess"},
                {"value": "other", "label": "Another two-player game", "echo": "another two-player game"},
                {"value": "debate", "label": "Debates and turns", "echo": "debates and turns"}]},
            {"id": "control", "q": "Which time control?", "options": [
                {"value": "blitz", "label": "Blitz — 3 or 5 minutes", "echo": "blitz"},
                {"value": "rapid", "label": "Rapid — 10 or 15", "echo": "rapid"},
                {"value": "custom", "label": "Custom, with increment", "echo": "a custom control with increment"}]},
        ],
        "echo": "Timing {game}, {control}. Set the clocks, tap your side after your move.",
        "free": ["The daily Sudoku + unlimited free-play puzzles", "Klondike Solitaire — daily deal, undo, draw 1 or 3, streaks and stats", "Life Path number + birthday number", "No sign-up"],
        "monthly": ["Everything in Free", "Unlimited Sudoku hints", "Daily-puzzle archive — replay any past day", "Printable puzzle packs — 4 puzzles per page", "Solitaire daily-deal archive — replay any past day's deal", "Full numerology report", "No reminder banner"],
        "target": None,
        "has_used": "G.sudoku.played > 0 || G.solitaire.played > 0",
    },
    "sudoku": {
        "headline": "One fresh puzzle a day",
        "text": "The same grid for everyone today — plus unlimited free play at three difficulties. Every puzzle has exactly one solution.",
        "questions": [
            {"id": "play", "q": "How do you play?", "options": [
                {"value": "daily", "label": "The daily puzzle, every day", "echo": "the daily puzzle, every day"},
                {"value": "free", "label": "Free play, my own pace", "echo": "free play at your own pace"},
                {"value": "streak", "label": "Chasing a streak", "echo": "chasing a streak"}]},
            {"id": "level", "q": "What difficulty?", "options": [
                {"value": "easy", "label": "Easy — a warm-up", "echo": "easy"},
                {"value": "medium", "label": "Medium — a real puzzle", "echo": "medium"},
                {"value": "hard", "label": "Hard — bring it on", "echo": "hard"}]},
        ],
        "echo": "You play {play}, at {level}. Today's grid is waiting — one solution, no guessing.",
        "free": ["The daily Sudoku + unlimited free-play puzzles", "3 hints a day, notes mode, streaks and stats", "Klondike Solitaire — daily deal, undo, draw 1 or 3, streaks and stats", "Life Path number + birthday number", "No sign-up"],
        "monthly": ["Everything in Free", "Unlimited Sudoku hints", "Daily-puzzle archive — replay any past day", "Printable puzzle packs — 4 puzzles per page", "Solitaire daily-deal archive — replay any past day's deal", "Full numerology report", "No reminder banner"],
        "target": None,
        "has_used": "G.sudoku && G.sudoku.played > 0",
    },
    "life-path": {
        "headline": "Your numbers, worked out in full",
        "text": "Enter your birthdate and see the traditional numerology reduction worked out in full — life path, birthday number, and what the tradition says they mean. For entertainment and reflection.",
        "questions": [
            {"id": "who", "q": "Whose numbers?", "options": [
                {"value": "mine", "label": "Mine", "echo": "your own numbers"},
                {"value": "someone", "label": "Someone else's", "echo": "someone else's numbers"},
                {"value": "both", "label": "Both — comparing", "echo": "both, to compare"}]},
            {"id": "why", "q": "Just curious, or something more?", "options": [
                {"value": "curious", "label": "Just curious", "echo": "just curious"},
                {"value": "reflect", "label": "A bit of reflection", "echo": "a bit of reflection"},
                {"value": "fun", "label": "Fun with friends", "echo": "fun with friends"}]},
        ],
        "echo": "Looking at {who} — {why}. Enter the birthdate and see the reduction worked out step by step.",
        "free": ["Life Path number + birthday number", "The daily Sudoku + unlimited free-play puzzles", "Klondike Solitaire — daily deal, undo, draw 1 or 3, streaks and stats", "No sign-up"],
        "monthly": ["Everything in Free", "Full numerology report — destiny, soul urge, personality, personal year, compatibility", "Unlimited Sudoku hints", "Daily-puzzle archive — replay any past day", "Printable puzzle packs — 4 puzzles per page", "Solitaire daily-deal archive — replay any past day's deal", "No reminder banner"],
        "target": None,
        "has_used": "G.lifePathRuns > 0",
    },
    "focus-timer": {
        "headline": "Focus in rounds. Rest on purpose.",
        "text": "A focus timer with projects, templates and session history — Pomodoro, 52/17, study and classroom presets built in. Your data stays on your device.",
        "questions": [
            {"id": "use", "q": "What are you focusing on?", "options": [
                {"value": "work", "label": "Work and projects", "echo": "work and projects"},
                {"value": "study", "label": "Studying", "echo": "studying"},
                {"value": "class", "label": "A classroom", "echo": "a classroom"}]},
            {"id": "rhythm", "q": "Which rhythm suits you?", "options": [
                {"value": "pomodoro", "label": "25 on, 5 off", "echo": "25 on, 5 off"},
                {"value": "5217", "label": "52 on, 17 off", "echo": "52 on, 17 off"},
                {"value": "custom", "label": "My own lengths", "echo": "your own lengths"}]},
        ],
        "echo": "Focusing on {use}, in {rhythm} rounds. Pick a preset or set your own — the timer's ready.",
        "free": ["All timer presets — Pomodoro, 52/17, study, classroom", "1 project", "Up to 3 saved templates", "No sign-up; data stays on your device"],
        "monthly": ["Everything in Free", "Unlimited projects and templates", "Removes ads"],
        "target": None,
        "has_used": "S.projects.length > 0 || S.templates.length > 0",
    },
    "75-days": {
        "headline": "75 days. Your rules. No later.",
        "text": "Build your own 75-day challenge — your tasks, your mode, strict or forgiving — and track every day on your device. Day 7 is the hook point.",
        "questions": [
            {"id": "focus", "q": "What's the challenge about?", "options": [
                {"value": "fitness", "label": "Fitness and health", "echo": "fitness and health"},
                {"value": "habits", "label": "Daily habits and discipline", "echo": "daily habits and discipline"},
                {"value": "project", "label": "A project I keep putting off", "echo": "a project you keep putting off"}]},
            {"id": "mode", "q": "Strict or forgiving?", "options": [
                {"value": "strict", "label": "Strict — miss a day, start over", "echo": "strict"},
                {"value": "forgiving", "label": "Forgiving — keep going", "echo": "forgiving"},
                {"value": "decide", "label": "I'll decide when I set it up", "echo": "decided at setup"}]},
        ],
        "echo": "A challenge about {focus}, run {mode}. Set your tasks — day 1 starts when you say so.",
        "free": ["1 active challenge at a time", "Strict or forgiving mode, editable tasks", "Progress card download", "Your most recent past run in history", "No sign-up; data stays on your device"],
        "monthly": ["Everything in Free", "Unlimited active challenges — run two at once", "Full history of every past run", "Saved task sets — reuse your rules next round", "No reminder banner"],
        "target": None,
        "has_used": "S.challenges.length > 0 || S.history.length > 0",
    },
    "trip-planner": {
        "headline": "Plan the trip around the real event",
        "text": "Choose a place, a real event, your budget and trip length. The plan builds itself from verified listings — nothing invented.",
        "questions": [
            {"id": "where", "q": "Where are you headed?", "options": [
                {"value": "festival", "label": "A festival or big event", "echo": "a festival or big event"},
                {"value": "town", "label": "A town I've never been to", "echo": "a town you've never been to"},
                {"value": "road", "label": "A road trip, several stops", "echo": "a road trip with several stops"}]},
            {"id": "plan", "q": "How do you plan today?", "options": [
                {"value": "tabs", "label": "Forty browser tabs", "echo": "forty browser tabs"},
                {"value": "wing", "label": "I wing it", "echo": "winging it"},
                {"value": "spreadsheet", "label": "A spreadsheet", "echo": "a spreadsheet"}]},
        ],
        "echo": "Headed to {where}, planning with {plan}. Pick the place and event — the day-by-day outline builds itself.",
        "free": ["The full planner — every city, every event", "Day-by-day outlines from verified listings", "No sign-up"],
        "monthly": ["Everything in Free", "Saved trips on this device — keep several plans and come back to them", "Printable itinerary sheet for every trip", "No reminder banner"],
        "target": None,
        "has_used": "(function(){ try { var t = JSON.parse(localStorage.getItem('tripPlannerTrips') || '[]'); return t.length > 0; } catch(e){ return false; } })()",
    },
    "grammar-checker": {
        "headline": "Clean writing, checked on your device",
        "text": "Paste your writing and get spelling, grammar and style suggestions — checked right here in your browser. Your words are never uploaded, and there is no account to make.",
        "questions": [
            {"id": "what", "q": "What are you writing?", "options": [
                {"value": "email", "label": "Emails and messages", "echo": "emails and messages"},
                {"value": "essay", "label": "Essays and assignments", "echo": "essays and assignments"},
                {"value": "work", "label": "Resumes, posts, work writing", "echo": "resumes, posts and work writing"}]},
            {"id": "pain", "q": "What bugs you about checkers today?", "options": [
                {"value": "paywall", "label": "Everything is paywalled", "echo": "everything sitting behind a paywall"},
                {"value": "upload", "label": "My writing gets uploaded", "echo": "your writing being uploaded"},
                {"value": "none", "label": "I just want a second pair of eyes", "echo": "wanting a second pair of eyes"}]},
        ],
        "echo": "Writing {what}, with {pain}. Paste it in — suggestions come back on your own device, in Canadian English.",
        "free": ["Checks up to 1,500 characters", "Spelling, grammar & style suggestions", "Your writing never leaves your device", "No account"],
        "monthly": ["Everything in Free", "Checks up to 20,000 characters", "Unlimited personal dictionary", "Apply all fixes + downloadable report", "No reminder banner"],
        "target": "#checker",
        "has_used": "S.checks > 0",
    },
    "radio-core": {
        "headline": "Real radio, no pre-roll ads",
        "text": "Thousands of live stations from around the world — press play and the music starts. No account, no ads before the music, and your favourites stay on your device.",
        "questions": [
            {"id": "what", "q": "What do you put on?", "options": [
                {"value": "music", "label": "Music while I work", "echo": "music while you work"},
                {"value": "news", "label": "News and talk", "echo": "news and talk"},
                {"value": "local", "label": "Local stations from home", "echo": "local stations from home"}]},
            {"id": "pain", "q": "What bugs you about radio apps today?", "options": [
                {"value": "ads", "label": "Ads before the music starts", "echo": "ads before the music starts"},
                {"value": "account", "label": "Accounts and sign-ins", "echo": "accounts and sign-ins"},
                {"value": "none", "label": "Nothing — just press play", "echo": "just pressing play"}]},
        ],
        "echo": "Listening to {what}, without {pain}. Pick a station — it plays right here.",
        "free": ["Unlimited listening and search", "10 favourites + recent stations", "Sleep timer", "No account, no pre-roll ads"],
        "monthly": ["Everything in Free", "Unlimited favourites", "Your own stations, unlimited", "Longer sleep timer with fade-out", "No reminder banner"],
        "target": "#radio",
        "has_used": "S.plays > 0",
    },
    "quote-to-cash": {
        "headline": "From job note to priced quote, then to paid",
        "text": "Paste the customer's job description and get a priced quote draft built from your own rates — plus the follow-up texts that chase it to a yes. Nothing is sent for you; you stay in control.",
        "questions": [
            {"id": "pain", "q": "What slows your quotes down?", "options": [
                {"value": "pricing", "label": "Pricing it up from scratch", "echo": "pricing every job up from scratch"},
                {"value": "followup", "label": "Forgetting to follow up", "echo": "quotes going quiet because follow-up slips"},
                {"value": "both", "label": "Both, honestly", "echo": "both pricing and follow-up eating your evenings"}]},
            {"id": "how", "q": "How do quotes go out today?", "options": [
                {"value": "text", "label": "Text message", "echo": "by text message"},
                {"value": "email", "label": "Email", "echo": "by email"},
                {"value": "paper", "label": "Paper or a phone call", "echo": "on paper or by phone"}]},
        ],
        "echo": "With {pain}, sending quotes {how}. Paste the job — the draft prices itself from your rates, and the follow-ups are ready to copy.",
        "free": ["Paste-to-quote drafts from your own rates", "3 active quotes in your pipeline", "Quote text + first follow-ups ready to copy", "Your data stays on your device"],
        "monthly": ["Everything in Free", "Unlimited quotes + full follow-up cadence", "Your rate book, unlimited", "Pipeline reminders + CSV export", "No reminder banner"],
        "target": "#maker",
        "has_used": "S.quotes.length > 0",
    },
    "what-is-this": {
        "headline": "Snap it. Know what it is. Know what to do with it.",
        "text": "Photo of any mystery object, receipt, or label — get what it likely is, a rough used value in Canadian dollars, and a straight verdict: keep, sell, donate, recycle, or dispose. No photo? Describe it in words instead.",
        "questions": [
            {"id": "pile", "q": "What's the pile?", "options": [
                {"value": "garage", "label": "Garage / shed / basement cleanout", "echo": "a garage, shed or basement cleanout"},
                {"value": "estate", "label": "Inherited or estate items", "echo": "inherited or estate items"},
                {"value": "random", "label": "Random finds, one at a time", "echo": "random finds, one at a time"}]},
            {"id": "goal", "q": "What do you want out of it?", "options": [
                {"value": "sell", "label": "Sell what's worth selling", "echo": "selling what's worth selling"},
                {"value": "clear", "label": "Clear space, no regrets", "echo": "clearing space without regrets"},
                {"value": "know", "label": "Just know what things are", "echo": "just knowing what things are"}]},
        ],
        "echo": "Working through {pile}, aiming at {goal}. Snap the first mystery item — the verdict comes back in seconds.",
        "free": ["3 identifications a month — photo or words", "Rough CAD value range + keep / sell / donate verdict", "Last 10 scans in your history", "JSON backup export — always free", "No account, no ads, no trackers"],
        "monthly": ["Everything in Free", "Unlimited identifications", "Full history — every scan you have ever run", "CSV inventory export for selling or insurance lists", "No reminder banner"],
        "target": "#scanner",
        "has_used": "S.scans.length > 0",
    },
    "piano-sessions": {
        "headline": "Play your real piano. Five minutes a day gets you there.",
        "text": "Sit at your piano and follow the screen: each note appears big, the app waits for the right key, and the microphone listens to check what you played — on this device only, never recorded. A guided session tells you exactly what to practice: warm up, learn one new thing, drill it, play a song. 36 levels from your first note to two-hand songs — songs start at level 1, not month 6.",
        "questions": [
            {"id": "taste", "q": "What do you want to play?", "options": [
                {"value": "jazz", "label": "Jazz lounge", "echo": "jazz lounge — seventh chords and smooth moves"},
                {"value": "blues", "label": "Blues", "echo": "the blues — 12-bar form and blue notes"},
                {"value": "rock", "label": "Rock", "echo": "rock — power chords and driving riffs"},
                {"value": "classical", "label": "Classical", "echo": "classical — the masterworks, note by note"},
                {"value": "pop", "label": "Pop & ballads", "echo": "pop & ballads — the four-chord loop"},
                {"value": "worship", "label": "Worship & gospel", "echo": "worship & gospel — open chords and hymns"}]},
            {"id": "start", "q": "Where are you starting from?", "options": [
                {"value": "zero", "label": "Never touched a piano", "echo": "starting from zero"},
                {"value": "some", "label": "Played a little, long ago", "echo": "coming back after a break"},
                {"value": "songs", "label": "I just want to play songs", "echo": "here for the songs"}]},
            {"id": "time", "q": "How much time can you give it?", "options": [
                {"value": "five", "label": "5 minutes a day", "echo": "5 minutes a day"},
                {"value": "ten", "label": "10 minutes a day", "echo": "10 minutes a day"},
                {"value": "weekend", "label": "Weekends mostly", "echo": "weekend sessions"}]},
        ],
        "echo": "You're {start}, into {taste}, with {time} to give it. Your sessions are built around that taste from the first one — songs, chords, drills. Tap Start today's session and play your first notes.",
        "free": ["Stage 1 — first 6 levels, full guided sessions", "Microphone listening for your real piano (on-device only)", "Six taste paths — your pick shapes every session", "A real song in your first session", "Streaks + progress saved on this device", "No account, no ads, no trackers"],
        "monthly": ["Everything in Free", "All 36 levels across 6 stages", "Every song on every taste path, ear training + rhythm drills", "Spaced review that targets your weak notes", "No reminder banner"],
        "target": "#piano",
        "has_used": "S.sessionsDone > 0",
    },
    "neighbourhood-paper": {
        "headline": "Your town's paper, ready to print.",
        "text": "Build each issue the way small towns have always done it — events, celebrations, council notices, and a community board — then print it for the hall bulletin board or share it as a link. Stuck on wording? The drafting helper turns your facts into a clean announcement and never invents a date or a detail.",
        "questions": [
            {"id": "who", "q": "Who is the paper for?", "options": [
                {"value": "town", "label": "A small town or village", "echo": "a small town or village"},
                {"value": "neighbourhood", "label": "A neighbourhood or condo community", "echo": "a neighbourhood or condo community"},
                {"value": "group", "label": "A club, hall, or church community", "echo": "a club, hall, or church community"}]},
            {"id": "how", "q": "How does town news travel today?", "options": [
                {"value": "board", "label": "A bulletin board and word of mouth", "echo": "a bulletin board and word of mouth"},
                {"value": "social", "label": "A social media group", "echo": "a social media group"},
                {"value": "scattered", "label": "Scattered — texts, flyers, luck", "echo": "scattered texts, flyers, and luck"}]},
        ],
        "echo": "A paper for {who}, where news travels by {how} today. Name your paper above, add this week's first event, and the issue builds itself into a printable page.",
        "free": ["Build this week's issue — events, celebrations, notices, board", "5 items per section, pinned items first", "Drafting templates on-device, unlimited", "3 AI-polished drafts a month", "Print + share link for every issue", "Backup export, import & delete — free forever"],
        "monthly": ["Everything in Free", "Unlimited items in every section", "Full archive — every past issue kept", "Unlimited AI-polished drafts", "Plain-text issue export for email or print shops", "No reminder banner"],
        "target": "#issue",
        "has_used": "S.issues.some(function(i){return i.items.length>0;})",
    },
}
