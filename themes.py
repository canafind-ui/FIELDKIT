#!/usr/bin/env python3
"""FIELDKIT PER-APP THEMES — "a collection of watches" (CanaFind, 2026-11-29).

Pass 2 (2026-11-29 08:56, CanaFind: "Yes"): palettes pushed closer to each
app's parent-app colour family + generic category iconography, within the
trademark line — colour family and generic metaphors only, never a parent's
logo, name, wordmark, distinctive icon, or distinctive trade dress. Where a
parent's look is itself distinctive (Adobe red trade dress, Chess.com green,
Loom purple, Headspace orange), the skin stays generic-category instead.
Pass-2 labels below note the parent family each palette now sits in.
Pass 1 backup: /tmp/themes-pass1.py.bak.

Same engine (fieldkit.css + shell.py), different face per app: each slug
gets its own palette (CSS variable overrides), an original SVG icon in its
category language, a favicon, and an optional header treatment.

Rules (CanaFind, 2026-11-29): category feel only — never copy a parent app's
logo, name, or trade dress. No layout/function/price/copy changes; this
module only skins.

Usage:
  - shell.py: fk.shell(..., theme="<slug>") — head gets the override CSS +
    favicon, header brand gets the icon.
  - own-build scripts (pdf-tools, trade-calculators, canafind-games,
    trip-planner, focus-timer): import themes; themes.head_extra(slug)
    appended after the base <style>, themes.icon_svg(slug) in the brand.
  - hand-written HTML (invoice-chaser, 75-days): themes.apply_to_html(html,
    slug) post-processes a page in place (idempotent via marker comment).

Palette keys map onto the shell variables: --paper (page bg), --navy
(primary: header bg, headings, button text), --amber (accent: buttons,
top borders, badge, icon), --line, --card. Focus Timer uses its own
variable names (--gold/--gold2) — its theme overrides those instead.
"""
import re
import urllib.parse

# --------------------------------------------------------------------------
# Icons: original, stroke-based, 24x24 viewBox, stroke=currentColor.
# --------------------------------------------------------------------------
_ICONS = {
    # Trades & Money
    "invoice-chaser": '<path d="M7 3h7l4 4v13a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z"/><path d="M14 3v4h4"/><path d="M9.5 9.5h5M9.5 13h5"/><path d="M10 18.5a3.2 3.2 0 0 0 5.6-1"/><path d="M15.8 14v3.6h-3.6"/>',
    "estimate-maker": '<rect x="6" y="4" width="12" height="17" rx="2"/><path d="M9.5 4.5V3h5v1.5"/><path d="M9.5 10h5M9.5 13.5h5M9.5 17h3"/>',
    "quote-builder": '<path d="M12.6 2.6 21.4 11.4a2 2 0 0 1 0 2.8l-7.2 7.2a2 2 0 0 1-2.8 0L2.6 12.6A2 2 0 0 1 2 11.2V4a2 2 0 0 1 2-2h7.2a2 2 0 0 1 1.4.6z"/><circle cx="7.5" cy="7.5" r="1.4"/>',
    "fraction-rafter": '<path d="M4 20 20 20 20 8z"/><path d="M4 20 20 8"/><path d="M15 20v-5h5"/>',
    "clinometer": '<path d="M4 19a9 9 0 0 1 16 0"/><path d="M4 19h16"/><circle cx="12" cy="13.5" r="1.8"/><path d="M6.5 13.5 8 15M17.5 13.5 16 15"/>',
    "review-request": '<path d="m12 3 2.7 5.6 6.1.8-4.5 4.2 1.1 6L12 16.8 6.6 19.6l1.1-6L3.2 9.4l6.1-.8z"/>',
    "time-clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.5 2"/>',
    "email-tracker": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6.5 8.5 6 8.5-6"/><path d="m14.5 16.5 2 2 3.5-4"/>',
    "trade-calculators": '<rect x="2.5" y="9" width="19" height="7" rx="1"/><path d="M6.5 9v3M10.5 9v3M14.5 9v3M18.5 9v3"/>',
    # PDF
    "pdf-tools": '<path d="M7 3h7l4 4v13a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z"/><path d="M14 3v4h4"/><path d="M9.5 12h5M9.5 15.5h5"/>',
    "scan-document": '<path d="M4 8V5a1 1 0 0 1 1-1h3M16 4h3a1 1 0 0 1 1 1v3M20 16v3a1 1 0 0 1-1 1h-3M8 20H5a1 1 0 0 1-1-1v-3"/><path d="M4 12h16"/>',
    "text-to-pdf": '<path d="M7 3h7l4 4v13a1 1 0 0 1-1 1H7a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1z"/><path d="M14 3v4h4"/><path d="M9.5 10h5"/><path d="M12 13v5M9.8 15.8 12 18l2.2-2.2"/>',
    "sign-pdf": '<path d="M3 17c2-6 4-9 5-9s1 6 3 6 3-7 5-7 2 5 5 5"/><path d="M3 21h18"/>',
    "organize-pdf": '<rect x="3.5" y="3.5" width="7" height="8" rx="1"/><rect x="13.5" y="3.5" width="7" height="8" rx="1"/><rect x="3.5" y="13.5" width="7" height="8" rx="1"/><path d="M17 14v6M14.5 17.5 17 20l2.5-2.5"/>',
    "print-prep": '<path d="M7 8V3h10v5"/><rect x="4" y="8" width="16" height="8" rx="2"/><path d="M7 13h10v8H7z"/>',
    # Money
    "receipt-organizer": '<path d="M6 3h12v18l-2-1.5L14 21l-2-1.5L10 21l-2-1.5L6 21z"/><path d="M9 8h6M9 12h6"/>',
    "envelope-budget": '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="m3.5 7 8.5 6 8.5-6"/>',
    # Life
    "focus-timer": '<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2.5"/><path d="M9 2.5h6M12 2.5V5"/>',
    "75-days": '<rect x="3.5" y="5" width="17" height="16" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4"/><path d="m9.5 15.5 2 2 3.5-4"/>',
    "calorie-tracker": '<path d="M12 7.5c-1-2-3-3-5-2.5C4.5 5.5 3 8 3.5 11c.5 3.5 3 9 5.5 9 1 0 1.5-.5 3-.5s2 .5 3 .5c2.5 0 5-5.5 5.5-9 .5-3-1-5.5-3.5-6-2-.5-4 .5-5 2.5z"/><path d="M12 7.5c0-2 1-3.5 3-4.5"/>',
    "lists": '<path d="M9 6h12M9 12h12M9 18h12"/><path d="m3.5 6 1 1 2-2M3.5 12l1 1 2-2M3.5 18l1 1 2-2"/>',
    "sleep-sounds": '<path d="M20 13.5A8.5 8.5 0 1 1 10.5 4a7 7 0 0 0 9.5 9.5z"/><path d="M17.5 4h.01M20.5 7.5h.01"/>',
    "period-tracker": '<path d="M12 3.5s6 6.6 6 11a6 6 0 0 1-12 0c0-4.4 6-11 6-11z"/>',
    "diary": '<path d="M5 3h13a1 1 0 0 1 1 1v16a1 1 0 0 1-1 1H5z"/><path d="M5 3v18"/><path d="M9 8h6"/>',
    "recipe-keeper": '<path d="M4 17h16"/><path d="M5 17a7 7 0 0 1 14 0"/><path d="M12 10V8.5"/><circle cx="12" cy="7.5" r="1"/><path d="M3 20.5h18"/>',
    "notes": '<path d="M5 3h14v11l-5 5H5z"/><path d="M19 14h-5v5"/>',
    "workout-logger": '<path d="M7 7v10M17 7v10M4 9.5v5M20 9.5v5M7 12h10"/>',
    "dictionary": '<path d="M5 4a1 1 0 0 1 1-1h13v17H6a1 1 0 0 1-1-1z"/><path d="M5 19a1 1 0 0 1 1-1h13"/><path d="M9 7.5h6M9 11h4"/>',
    "weather": '<circle cx="8" cy="8" r="3.2"/><path d="M8 2v1.5M2 8h1.5M3.8 3.8l1 1M12.2 3.8l-1 1"/><path d="M7 21h10.5a3.5 3.5 0 0 0 .6-6.9A5 5 0 0 0 8.4 15 3.2 3.2 0 0 0 7 21z"/>',
    "fix-it-bot": '<path d="M14.7 6.3a4.5 4.5 0 0 0-6 6L3 18l3 3 5.7-5.7a4.5 4.5 0 0 0 6-6L14 13l-3-3 3.7-3.7z"/>',
    "trip-planner": '<path d="M12 21s-7-5.5-7-11a7 7 0 0 1 14 0c0 5.5-7 11-7 11z"/><circle cx="12" cy="10" r="2.6"/>',
    # Games
    "games": '<path d="M6 9h12a5 5 0 0 1 5 5c0 2.8-2.2 5-5 5-1.2 0-2.3-.5-3.1-1.3L13.6 16h-3.2l-1.3 1.7A4 4 0 0 1 6 19c-2.8 0-5-2.2-5-5a5 5 0 0 1 5-5z"/><path d="M7.5 12v3M6 13.5h3"/><circle cx="16" cy="12.5" r=".8"/><circle cx="18" cy="14.5" r=".8"/>',
    "sudoku": '<rect x="4" y="4" width="16" height="16" rx="1.5"/><path d="M9.3 4v16M14.7 4v16M4 9.3h16M4 14.7h16"/>',
    "solitaire": '<rect x="6" y="3" width="12" height="18" rx="2"/><path d="M12 8c1.8 2.2 3 3.6 3 5a3 3 0 1 1-6 0c0-1.4 1.2-2.8 3-5z"/>',
    "chess-clock": '<circle cx="8" cy="13" r="5.5"/><circle cx="16" cy="13" r="5.5"/><path d="M8 10.5V13l1.8 1.2M16 10.5V13"/><path d="M5 4h14"/>',
    # Creator
    "story-maker": '<path d="M12 6c-1.5-1.2-3.5-1.8-8-1.8v13c4.5 0 6.5.6 8 1.8 1.5-1.2 3.5-1.8 8-1.8v-13c-4.5 0-6.5.6-8 1.8z"/><path d="M12 6v13"/>',
    "transcribe": '<path d="M4 10v4M8 7v10M12 4v16M16 7v10M20 10v4"/>',
    "screen-recorder": '<rect x="3" y="5" width="18" height="14" rx="3"/><circle cx="12" cy="12" r="3.2"/>',
    "card-maker": '<rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="8" cy="11" r="1.8"/><path d="M13 10h5M13 13.5h5M5.5 15.5c.7-1 1.6-1.5 2.5-1.5s1.8.5 2.5 1.5"/>',
    "card-scanner": '<rect x="5" y="7" width="14" height="10" rx="1.5"/><path d="M5 10.5h14"/><path d="M7.5 14h3.5"/><path d="M3 5.5V4a1 1 0 0 1 1-1h1.5M18.5 3H20a1 1 0 0 1 1 1v1.5M21 18.5V20a1 1 0 0 1-1 1h-1.5M5.5 21H4a1 1 0 0 1-1-1v-1.5"/>',
    "collage-maker": '<rect x="3.5" y="3.5" width="12" height="12" rx="1.5"/><rect x="8.5" y="8.5" width="12" height="12" rx="1.5"/><circle cx="7.5" cy="7.5" r="1.2"/>',
    "metronome": '<path d="M12 3 19 21H5z"/><path d="M12 21 16.5 8"/><circle cx="15.4" cy="10.5" r="1.4"/><path d="M8.5 17.5h7"/>',
    "qr-maker": '<rect x="3.5" y="3.5" width="7" height="7" rx="1"/><rect x="13.5" y="3.5" width="7" height="7" rx="1"/><rect x="3.5" y="13.5" width="7" height="7" rx="1"/><circle cx="7" cy="7" r="1"/><circle cx="17" cy="7" r="1"/><circle cx="7" cy="17" r="1"/><path d="M14 14h2.5M20.5 14v.01M14 20.5v.01M17.5 17.5h3v3"/>',
    "90-days": '<path d="M4 20 10 11l3.5 4L17 9l3 4"/><circle cx="17.5" cy="5.5" r="2"/><path d="M3 20h18"/>',
    "key-master": '<circle cx="8" cy="15" r="4.5"/><path d="M11.2 11.8 20.5 2.5"/><path d="M17 6l3 3"/><path d="M14.5 8.5l2.5 2.5"/>',
    "grammar-checker": '<path d="M4 5h12M4 9.5h16M4 14h9"/><path d="m14.5 18.5 2.2 2.2L21 16"/>',
    "radio-core": '<path d="M6.5 9.5 18 4"/><rect x="3" y="9.5" width="18" height="11" rx="2"/><circle cx="8.2" cy="15" r="2.6"/><path d="M13.8 12.8h4.4M13.8 16.2h4.4"/>',
    "quote-to-cash": '<path d="M5 3.5h9L19 8.5v12H5z"/><path d="M13.5 3.5v5.5H19"/><path d="M8 12h5M8 15.5h3.5"/><path d="M13.5 18.5c1.2 1 3.2 1 4.3-.2 1-1.1.8-2.9-.4-3.8"/>',
    "what-is-this": '<path d="M4 8V5a1 1 0 0 1 1-1h3M16 4h3a1 1 0 0 1 1 1v3M20 16v3a1 1 0 0 1-1 1h-3M8 20H5a1 1 0 0 1-1-1v-3"/><path d="M9.5 9.2a2.6 2.6 0 1 1 3.7 2.3c-.8.4-1.2.9-1.2 1.9"/><path d="M12 16.8h.01"/>',
    "piano-sessions": '<rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="M7.5 5v8M12 5v8M16.5 5v8"/><path d="M5.8 5v5.2M9.8 5v5.2M14.2 5v5.2M18.2 5v5.2"/>',
    "old-world-skills": '<path d="M14.5 3.5 20.5 9.5l-2.2 2.2-6-6z"/><path d="M13 10.5 5.5 18a2.1 2.1 0 0 1-3-3L10 7.5"/><path d="M12 21h9"/><path d="m16.5 14.5 1 2 2.2.3-1.6 1.6.4 2.2-2-1-2 1 .4-2.2-1.6-1.6 2.2-.3z"/>',
    "sleep-story-club": '<path d="M18.5 14.5A7.5 7.5 0 1 1 9.5 5.5a6 6 0 0 0 9 9z"/><path d="M17 3.5l.6 1.7 1.7.6-1.7.6-.6 1.7-.6-1.7-1.7-.6 1.7-.6z"/><path d="M4 20.5c2.5-1 5.5-1 8 .5 2.5-1.5 5.5-1.5 8-.5"/>',
    "explain-my-bill": '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4"/><path d="M9 9h5M9 12.5h5"/><circle cx="15.5" cy="16.5" r="2.8"/><path d="m17.6 18.6 2 2"/>',
    "seasonal-home-checklist": '<path d="M4 11.5 12 4l8 7.5"/><path d="M6.5 9.8V20h11V9.8"/><path d="m9.5 14.5 2 2 3.5-4"/><path d="M17.5 5.5c.8-.3 1.6-.3 2.5 0-.2.9-.6 1.6-1.2 2.2"/>',
    "contractor-daily-log": '<rect x="6" y="4" width="12" height="17" rx="2"/><path d="M9.5 4.5V3h5v1.5"/><path d="M9.5 10h5M9.5 13.5h5M9.5 17h3"/><path d="m13.5 17.5 1.8 1.8 3-3.6"/>',
    "rent-chaser": '<path d="M4 11.5 12 4l8 7.5"/><path d="M6.5 9.8V20h11V9.8"/><path d="M10 20v-5.5h4V20"/><circle cx="17.8" cy="17.8" r="2.7"/><path d="m16.6 17.8.9.9 1.7-1.9"/>',
    "winnie-munson-story-club": '<path d="M6.5 2.5v5M9.5 2.5v5"/><path d="M14.5 3l1.6 4.2M17.5 2.5v5"/><circle cx="8" cy="10.5" r="3.2"/><circle cx="16" cy="10.5" r="3.2"/><path d="M3 20.5v-3.2c2.5-1.2 5.8-1.2 9 .3 3.2-1.5 6.5-1.5 9-.3v3.2c-2.5-1.2-5.8-1.2-9 .3-3.2-1.5-6.5-1.5-9-.3z"/>',
    "tool-library": '<path d="M14.7 6.3a4.5 4.5 0 0 0-6 6L3 18l3 3 5.7-5.7a4.5 4.5 0 0 0 6-6L14 13l-3-3 3.7-3.7z"/><path d="M12.5 3.5 20.5 11.5"/><path d="M17 6.5l3 3M15 8.5l3 3"/>',
    "neighbourhood-paper": '<path d="M4 5h13v14H6a2 2 0 0 1-2-2z"/><path d="M17 8h3v9a2 2 0 0 1-2 2"/><path d="M7 9h7M7 12.5h7M7 16h4"/>',
    # Hub + Shop (2026-11-29)
    "tools-hub": '<rect x="3.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.5"/>',
    "shop": '<path d="M5 8h14l-1.2 11a2 2 0 0 1-2 1.8H8.2a2 2 0 0 1-2-1.8z"/><path d="M8.5 10.5V6.5a3.5 3.5 0 0 1 7 0v4"/>',
}

_BLUEPRINT_GRID = (
    "header{background-image:linear-gradient(rgba(255,255,255,.07) 1px,transparent 1px),"
    "linear-gradient(90deg,rgba(255,255,255,.07) 1px,transparent 1px);background-size:22px 22px;}"
)
_ACCENT_BAR = "header{border-bottom:4px solid var(--amber);}"

# --------------------------------------------------------------------------
# Palettes. vars override the shell :root tokens. label = one-line skin
# description for reports. header_extra = optional extra CSS (header feel).
# --------------------------------------------------------------------------
THEMES = {
    # --- Trades & Money: graphite + hi-vis orange + blueprint blue ---
    "invoice-chaser": {
        "label": "professional invoicing blue + hi-vis orange accent, document chase-loop icon (Pass 2: Wave/Invoice Simple family)",
        "vars": {"--paper": "#F4F6F9", "--navy": "#1F3A5F", "--amber": "#FF7A1A",
                 "--line": "#D3DCE8", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "estimate-maker": {
        "label": "blueprint blue + amber, blueprint-grid header, clipboard icon",
        "vars": {"--paper": "#EEF3F8", "--navy": "#1D4E89", "--amber": "#F2B705",
                 "--line": "#C9D6E4", "--card": "#FFFFFF"},
        "header_extra": _BLUEPRINT_GRID,
    },
    "quote-builder": {
        "label": "field-service deep green + safety orange, price-tag icon (Pass 2: Jobber/Joist family)",
        "vars": {"--paper": "#F2F6F1", "--navy": "#1B5E3B", "--amber": "#F2994A",
                 "--line": "#CFDCCF", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "fraction-rafter": {
        "label": "calculator charcoal + orange, blueprint-grid header, rafter-triangle icon (Pass 2: Construction Master hardware family)",
        "vars": {"--paper": "#EFF0EE", "--navy": "#23272B", "--amber": "#FF8C42",
                 "--line": "#D4D8D2", "--card": "#FFFFFF"},
        "header_extra": _BLUEPRINT_GRID,
    },
    "clinometer": {
        "label": "graphite + hi-vis yellow, angle-arc icon",
        "vars": {"--paper": "#F2F3EC", "--navy": "#22282E", "--amber": "#D9E021",
                 "--line": "#D8DBC9", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "review-request": {
        "label": "review navy + gold, star icon (Pass 2: Podium/Birdeye/NiceJob family)",
        "vars": {"--paper": "#EFF3F8", "--navy": "#123C5E", "--amber": "#F5B301",
                 "--line": "#CBD8E4", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "time-clock": {
        "label": "time-clock SaaS blue + deep orange, clock icon (Pass 2: TimeStation family)",
        "vars": {"--paper": "#F2F5FA", "--navy": "#1E5AA8", "--amber": "#FF7043",
                 "--line": "#CDD9EC", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "email-tracker": {
        "label": "mail blue + delivered-check green, envelope-check icon (Pass 2: Mailtrack/Gmail checkmark family)",
        "vars": {"--paper": "#F2F6FA", "--navy": "#1B4F9C", "--amber": "#1E9E5A",
                 "--line": "#C9D9EA", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "trade-calculators": {
        "label": "calculator charcoal + hi-vis orange, ruler icon (base calculator skin; Pass 2: Construction Master hardware family)",
        "vars": {"--paper": "#F1F2F0", "--navy": "#2B2F36", "--amber": "#FF7A1A",
                 "--line": "#D6DAD5", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    # --- PDF: paper-white + document-red ---
    "pdf-tools": {
        "label": "paper-white + document red + brass, document icon",
        "vars": {"--paper": "#FBF8F3", "--navy": "#8C1D18", "--amber": "#E0A526",
                 "--line": "#E3D9CC", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "scan-document": {
        "label": "paper-white + scanner green + scan orange, scan-corners icon (Pass 2: CamScanner-family generic green)",
        "vars": {"--paper": "#F5F8F4", "--navy": "#1E6B3A", "--amber": "#E4572E",
                 "--line": "#D2DEC9", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "text-to-pdf": {
        "label": "clean paper + converter steel blue, document-arrow icon (Pass 2: Smallpdf/iLovePDF converter family)",
        "vars": {"--paper": "#F4F7FA", "--navy": "#2C5F7C", "--amber": "#D98E32",
                 "--line": "#CBDCE6", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "sign-pdf": {
        "label": "paper-white + e-sign blue + antique gold, signature icon (Pass 2: Signeasy family)",
        "vars": {"--paper": "#F5F7FA", "--navy": "#1F4E79", "--amber": "#C9A227",
                 "--line": "#CBD8E6", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "organize-pdf": {
        "label": "warm paper + deep document wine-red + burnt orange, page-grid move icon (generic document-organizer category; parent trade dress avoided)",
        "vars": {"--paper": "#FAF4EC", "--navy": "#6E1E1B", "--amber": "#D97742",
                 "--line": "#E3D2C2", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "print-prep": {
        "label": "cool paper + slate ink + print red, printer icon",
        "vars": {"--paper": "#F5F5F7", "--navy": "#34374F", "--amber": "#E4572E",
                 "--line": "#D5D6DE", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    # --- Money: deep green + ledger tones ---
    "receipt-organizer": {
        "label": "ledger green + brass, receipt icon",
        "vars": {"--paper": "#F4F6EE", "--navy": "#1B4332", "--amber": "#D9A441",
                 "--line": "#D2DCC4", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "envelope-budget": {
        "label": "budget slate-blue + money green, envelope icon (Pass 2: YNAB/Mint family)",
        "vars": {"--paper": "#F1F4F8", "--navy": "#26355D", "--amber": "#57A773",
                 "--line": "#C9D3E2", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    # --- Life: calm warm neutrals + one soft accent ---
    "focus-timer": {
        "label": "midnight dark theme kept (already distinct), gold shifted to pomodoro tomato, stopwatch icon (Pass 2: Focus To-Do family nudge)",
        "vars": {"--gold": "#E4572E", "--gold2": "#F08A5D"},
        "header_extra": ".fkicon{color:var(--gold);}",
    },
    "75-days": {
        "label": "warm parchment + gritty near-black + ember, calendar-check icon (Pass 2: hard-challenge family)",
        "vars": {"--paper": "#FAF4EA", "--navy": "#1F1B16", "--amber": "#E4572E",
                 "--line": "#E4D5C0", "--card": "#FFFDF8"},
        "header_extra": "",
    },
    "calorie-tracker": {
        "label": "soft cream + tracker blue + fresh green, apple icon (Pass 2: MyFitnessPal family)",
        "vars": {"--paper": "#F4F7FA", "--navy": "#1E6FB8", "--amber": "#7FB069",
                 "--line": "#CBDCEC", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "lists": {
        "label": "pale sage paper + to-do blue, checklist icon (Pass 2: MS To Do/Wunderlist family)",
        "vars": {"--paper": "#F4F7FA", "--navy": "#2B6CB0", "--amber": "#81B29A",
                 "--line": "#CBDCEC", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "sleep-sounds": {
        "label": "night indigo + moonlight blue, moon icon",
        "vars": {"--paper": "#EEF0F7", "--navy": "#2B2D5C", "--amber": "#9BB1D6",
                 "--line": "#CBD2E8", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "period-tracker": {
        "label": "blush paper + plum + warm coral, droplet icon (Pass 2: Flo/Clue family)",
        "vars": {"--paper": "#FBF3F4", "--navy": "#7A3B4F", "--amber": "#F08A80",
                 "--line": "#EAD3D9", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "diary": {
        "label": "clean journal white + ink, journal icon (Pass 2: Day One/Journey minimal-journal family)",
        "vars": {"--paper": "#FCFAF6", "--navy": "#2E2620", "--amber": "#C98B5E",
                 "--line": "#E3D5C3", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "recipe-keeper": {
        "label": "warm white + deep paprika red + paprika orange, cloche icon (Pass 2: Paprika family)",
        "vars": {"--paper": "#FBF7F0", "--navy": "#7A2E1F", "--amber": "#DE7A4C",
                 "--line": "#E4D8C8", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "notes": {
        "label": "sticky-note cream + charcoal-olive + sticky yellow, sticky-note icon (Pass 2: ColorNote family)",
        "vars": {"--paper": "#FAF8EE", "--navy": "#4A4A3A", "--amber": "#F2C230",
                 "--line": "#E0DCC4", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "workout-logger": {
        "label": "warm stone + charcoal + gym orange-red, dumbbell icon (Pass 2: JEFIT family)",
        "vars": {"--paper": "#F6F3F0", "--navy": "#33302E", "--amber": "#F0512E",
                 "--line": "#DDD5CC", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "dictionary": {
        "label": "dictionary-page cream + brown-black ink + muted book-cloth brick, clothbound-book icon (generic dictionary category; parent red trade dress avoided)",
        "vars": {"--paper": "#FAF5E9", "--navy": "#2B2118", "--amber": "#A63D2F",
                 "--line": "#E2D5BC", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "weather": {
        "label": "sky pale blue + deep sky blue + sun amber, sun-behind-cloud icon (Pass 2: weather-app blue family; generic sky category, no parent trade dress)",
        "vars": {"--paper": "#EFF6FB", "--navy": "#14507A", "--amber": "#F2A007",
                 "--line": "#C7DEEE", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "fix-it-bot": {
        "label": "workshop grey-blue + lamp amber, wrench icon",
        "vars": {"--paper": "#F4F4F1", "--navy": "#37474F", "--amber": "#FFB300",
                 "--line": "#D5D8D3", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "trip-planner": {
        "label": "sea teal + sunset orange, map-pin icon",
        "vars": {"--paper": "#EFF6F7", "--navy": "#14586B", "--navy2": "#1B6E84",
                 "--amber": "#F4A259", "--line": "#CBE0E2", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    # --- Games: playful saturated colour ---
    "games": {
        "label": "violet + arcade yellow, gamepad icon",
        "vars": {"--paper": "#F6F3FF", "--navy": "#3D348B", "--amber": "#F7B801",
                 "--line": "#D8D2F0", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "sudoku": {
        "label": "puzzle blue + orange, grid icon",
        "vars": {"--paper": "#F0F6FA", "--navy": "#2A6F97", "--amber": "#F77F00",
                 "--line": "#C9DEEA", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "solitaire": {
        "label": "card-table green + gold, playing-card icon",
        "vars": {"--paper": "#EFF7F0", "--navy": "#1B7A43", "--amber": "#FFD166",
                 "--line": "#C6E0CC", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "chess-clock": {
        "label": "charcoal + flag orange, twin-dial icon",
        "vars": {"--paper": "#F5F2EE", "--navy": "#3C3C3C", "--amber": "#E4572E",
                 "--line": "#DDD5CA", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    # --- Creator: bold, editorial ---
    "story-maker": {
        "label": "ink-navy + coral red editorial, open-book icon",
        "vars": {"--paper": "#FAF6F0", "--navy": "#1A1A2E", "--amber": "#E94560",
                 "--line": "#E3D9CE", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "transcribe": {
        "label": "transcription royal blue + signal cyan, waveform icon (Pass 2: Otter.ai family)",
        "vars": {"--paper": "#F2F5FA", "--navy": "#274690", "--amber": "#4CC9F0",
                 "--line": "#C9D5EA", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "screen-recorder": {
        "label": "matte black + record red, record-frame icon",
        "vars": {"--paper": "#F5F5F5", "--navy": "#171717", "--amber": "#FF3B30",
                 "--line": "#DCDCDC", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "card-maker": {
        "label": "violet + marigold, business-card icon",
        "vars": {"--paper": "#F6F3FA", "--navy": "#3A0CA3", "--amber": "#FFBE0B",
                 "--line": "#D9D2EC", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "card-scanner": {
        "label": "business-card blue + scan orange, card-in-scan-corners icon (Pass 2: CamCard family)",
        "vars": {"--paper": "#F2F6FA", "--navy": "#1B5FAA", "--amber": "#FB8B24",
                 "--line": "#C9D9EA", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "collage-maker": {
        "label": "magenta-dark + amber, overlapping-photos icon",
        "vars": {"--paper": "#FAF3F6", "--navy": "#5F0F40", "--amber": "#FFC300",
                 "--line": "#EAD3E0", "--card": "#FFFFFF"},
        "header_extra": "",
    },
    "metronome": {
        "label": "stage charcoal + warm wood amber, pendulum icon (Pass 2: metronome-app family)",
        "vars": {"--paper": "#F6F3EF", "--navy": "#26221E", "--amber": "#E08A2E",
                 "--line": "#DDD4C6", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "qr-maker": {
        "label": "deep teal-ink + scan yellow, QR finder-squares icon (Pass 2: QR-generator category)",
        "vars": {"--paper": "#F4F7F5", "--navy": "#0F3D3E", "--amber": "#FFC53D",
                 "--line": "#CBDCD6", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "90-days": {
        "label": "gritty TINL: charcoal-black ink + ember orange on warm parchment, ridge-and-sun icon (finite-program family)",
        "vars": {"--paper": "#F7F1E5", "--navy": "#17130E", "--amber": "#E4572E",
                 "--line": "#DED0B8", "--card": "#FFFDF6"},
        "header_extra": _ACCENT_BAR,
    },
    "key-master": {
        "label": "vault charcoal-navy + brass on warm stone, key icon (generic key-vault category)",
        "vars": {"--paper": "#F5F2EA", "--navy": "#1E2430", "--amber": "#C9A227",
                 "--line": "#DDD5C0", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "grammar-checker": {
        "label": "language blue + proof teal on clean paper, text-lines-check icon (Pass 2: LanguageTool family)",
        "vars": {"--paper": "#F7F9FC", "--navy": "#1E3A5F", "--amber": "#0E9594",
                 "--line": "#CBD8E8", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "old-world-skills": {
        "label": "workbench parchment + forge-iron brown-black + ember orange, axe-and-star icon (generic old-world craft category)",
        "vars": {"--paper": "#F6EFE2", "--navy": "#2A2118", "--amber": "#D95D26",
                 "--line": "#DFD0B4", "--card": "#FFFDF6"},
        "header_extra": _ACCENT_BAR,
    },
    "radio-core": {
        "label": "broadcast charcoal-navy + dial amber on warm paper, radio-dial icon (generic broadcast-radio category; no parent trade dress)",
        "vars": {"--paper": "#F5F3EE", "--navy": "#1B2430", "--amber": "#E8A33D",
                 "--line": "#DDD6C8", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "quote-to-cash": {
        "label": "field-service deep green + cash gold on warm paper, quote-document icon (generic trades quoting category; no parent trade dress)",
        "vars": {"--paper": "#F4F3EC", "--navy": "#173D2B", "--amber": "#D9A441",
                 "--line": "#D8DCCB", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "what-is-this": {
        "label": "sorting-table kraft + forest ink + tag orange, scan-frame question icon (generic identify-and-sort category; no parent trade dress)",
        "vars": {"--paper": "#F6F1E3", "--navy": "#23402F", "--amber": "#E07A2E",
                 "--line": "#DED3B8", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "piano-sessions": {
        "label": "concert-hall ink + ivory + brass gold, piano-keys icon (generic piano-learning category; no parent trade dress)",
        "vars": {"--paper": "#F7F3EA", "--navy": "#1C1A24", "--amber": "#C9962E",
                 "--line": "#E0D6BE", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "sleep-story-club": {
        "label": "midnight storybook navy + starlight gold on soft lavender paper, moon-over-book icon (generic bedtime-story category; no parent trade dress)",
        "vars": {"--paper": "#F1EFF7", "--navy": "#1E2A4A", "--amber": "#F2C14E",
                 "--line": "#D5D0E8", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "explain-my-bill": {
        "label": "statement paper + deep slate ink + highlighter amber, bill-with-magnifier icon (generic utility-bill category; no parent trade dress)",
        "vars": {"--paper": "#F7F5EF", "--navy": "#243447", "--amber": "#E8A33D",
                 "--line": "#DDD8C8", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "seasonal-home-checklist": {
        "label": "warm parchment + deep evergreen + harvest gold, house-with-check icon (generic Canadian home-care category; no parent trade dress)",
        "vars": {"--paper": "#FAF6EC", "--navy": "#1E4D3B", "--amber": "#C98B2E",
                 "--line": "#E0D6BE", "--card": "#FFFDF6"},
        "header_extra": _ACCENT_BAR,
    },
    "contractor-daily-log": {
        "label": "job-site charcoal + hi-vis amber on warm paper, clipboard-check icon (generic contractor field-log category; no parent trade dress)",
        "vars": {"--paper": "#F6F3EC", "--navy": "#23272B", "--amber": "#F5A623",
                 "--line": "#DDD5C2", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "rent-chaser": {
        "label": "ledger navy + brass on warm stone paper, house-with-check icon (generic small-landlord rent-ledger category; no parent trade dress)",
        "vars": {"--paper": "#F6F4EE", "--navy": "#243B53", "--amber": "#C98B2E",
                 "--line": "#D9D2C0", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "winnie-munson-story-club": {
        "label": "prairie storybook cream + burrow olive + scarf red, bunny-pair book icon (original Winnie & Munson IP category; no parent trade dress)",
        "vars": {"--paper": "#FBF6EC", "--navy": "#3E4A2E", "--amber": "#D64541",
                 "--line": "#E2D5B8", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "tool-library": {
        "label": "pegboard kraft + workshop teal + safety orange, crossed-tools icon (generic neighbourhood tool-lending category; no parent trade dress)",
        "vars": {"--paper": "#F6F1E6", "--navy": "#1F4D4A", "--amber": "#E86A2E",
                 "--line": "#DCD2BC", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    "neighbourhood-paper": {
        "label": "newsprint cream + ink + flyer red, folded-paper icon (generic community paper/flyer category; no parent trade dress)",
        "vars": {"--paper": "#FBF7ED", "--navy": "#1F2430", "--amber": "#B33A2B",
                 "--line": "#DDD3BC", "--card": "#FFFFFF"},
        "header_extra": _ACCENT_BAR,
    },
    # --- Hub + Shop: CanaFind store theme (navy #0d1b2e / amber #f5a623) ---
    "tools-hub": {
        "label": "CanaFind store navy + amber on warm paper, tools-grid icon (the front door — every tool's own face inside)",
        "vars": {"--paper": "#F7F2E7", "--navy": "#0D1B2E", "--amber": "#F5A623",
                 "--line": "#D8CFBB", "--card": "#FFFDF7"},
        "header_extra": _ACCENT_BAR,
    },
    "shop": {
        "label": "CanaFind store navy + amber, shopping-bag icon (aisle-check picks)",
        "vars": {"--paper": "#F7F2E7", "--navy": "#0D1B2E", "--amber": "#F5A623",
                 "--line": "#D8CFBB", "--card": "#FFFDF7"},
        "header_extra": _ACCENT_BAR,
    },
}

# Page-slug -> theme-slug aliases for multi-page workers.
ALIASES = {
    # trade-calculators pages
    "fraction-calculator": "fraction-rafter",
    "rafter-calculator": "fraction-rafter",
    "stair-calculator": "fraction-rafter",
    "concrete-calculator": "trade-calculators",
    "board-foot-calculator": "trade-calculators",
    "roofing-calculator": "trade-calculators",
    "paint-calculator": "trade-calculators",
    # pdf-tools pages
    "merge-pdf": "pdf-tools",
    "split-pdf": "pdf-tools",
    "compress-pdf": "pdf-tools",
    "rotate-pdf": "pdf-tools",
    "images-to-pdf": "pdf-tools",
    # canafind-games pages
    "life-path": "games",
}


def resolve(slug):
    """Map a page slug to its theme slug ('' = worker index, caller decides)."""
    return ALIASES.get(slug, slug)


def _theme(slug):
    slug = resolve(slug)
    if slug not in THEMES:
        raise KeyError(f"no theme for slug {slug!r} — add it to themes.py THEMES")
    return THEMES[slug]


def icon_svg(slug):
    """Inline header icon (accent-coloured via .fkicon)."""
    slug = resolve(slug)
    inner = _ICONS[slug]
    return (
        f'<svg class="fkicon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" '
        f'aria-hidden="true">{inner}</svg>'
    )


def theme_css(slug):
    """Override CSS: variable redefinitions + icon rule + header treatment.
    Must come AFTER the base shell CSS in document order."""
    t = _theme(slug)
    vars_css = " ".join(f"{k}:{v};" for k, v in t["vars"].items())
    css = (
        f"/*fk-theme:{resolve(slug)}*/\n"
        f":root{{{vars_css}}}\n"
        ".fkicon{width:22px;height:22px;vertical-align:-4px;margin-right:8px;color:var(--amber);}\n"
    )
    if t.get("header_extra"):
        css += t["header_extra"] + "\n"
    return css


def favicon_link(slug):
    """SVG favicon: primary rounded square + accent icon."""
    slug = resolve(slug)
    t = THEMES[slug]
    primary = t["vars"].get("--navy", t["vars"].get("--bg", "#14213D"))
    accent = t["vars"].get("--amber", t["vars"].get("--gold", "#F5A623"))
    svg = (
        f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'>"
        f"<rect width='24' height='24' rx='5' fill='{primary}'/>"
        f"<g fill='none' stroke='{accent}' stroke-width='2' stroke-linecap='round' "
        f"stroke-linejoin='round' transform='translate(2.4 2.4) scale(0.8)'>"
        f"{_ICONS[slug]}</g></svg>"
    )
    href = "data:image/svg+xml," + urllib.parse.quote(svg, safe="")
    return f'<link rel="icon" href="{href}">'


def head_extra(slug):
    """<style> override + favicon, for injection after the base <style>."""
    return f"<style>\n{theme_css(slug)}</style>\n{favicon_link(slug)}\n"


def apply_to_html(html, slug):
    """Skin a hand-written page: inject head_extra before </head> and the
    icon into the brand anchor. Idempotent — re-running replaces the old
    theme block (marker comment) and does not duplicate the icon."""
    slug = resolve(slug)
    # strip any previous fk-theme block
    html = re.sub(r"<style>\s*/\*fk-theme:[^*]*\*/.*?</style>\s*", "", html, flags=re.S)
    html = re.sub(r'<link rel="icon" href="data:image/svg\+xml,[^"]*">\s*', "", html)
    html = re.sub(r'<svg class="fkicon".*?</svg>', "", html, flags=re.S)
    html = html.replace("</head>", head_extra(slug) + "</head>", 1)
    icon = icon_svg(slug)
    if '<div class="brand"><a href="/">' in html:
        html = html.replace('<div class="brand"><a href="/">',
                            f'<div class="brand"><a href="/">{icon}', 1)
    elif '<div class="brand">' in html:
        html = html.replace('<div class="brand">', f'<div class="brand">{icon}', 1)
    return html
