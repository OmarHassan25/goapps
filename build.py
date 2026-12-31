#!/usr/bin/env python3
"""Writes the static pages from the app list below. The output is committed,
so hosting needs no build step. Run `python3 build.py` after editing the data."""
from html import escape
from howto import HOWTO
from pathlib import Path
from datetime import date
from email.utils import format_datetime
from datetime import datetime, timezone
import json
import re

BASE = ""  # path the site is served under; "" on its own domain
SITE = "https://getgoapps.com" + BASE
EMAIL = "support@getgoapps.com"  # contact address to show; None points people to the Play listings instead
YEAR = 2026
ROOT = Path(__file__).parent
PLAY = "https://play.google.com/store/apps/details?id="
DEV_PAGE = "https://play.google.com/store/apps/developer?id=GO+Apps"

GROUPS = [
    ("privacy", "Privacy and focus", "Lock apps, block distractions and quiet your notifications."),
    ("tools", "Everyday tools", "Redial, message, launch, measure and back up."),
    ("games", "Puzzle games", "Logic puzzles with one answer per board, playable offline."),
]

APPS = [
    dict(slug="app-lock", name="App Lock", full="App Lock: Lock Apps & Vault", pkg="com.lock.appslocker",
         group="privacy", accent="#6f5bf0",
         tagline="Lock apps with a PIN, pattern or fingerprint, and hide photos and notifications.",
         about="App Lock puts a lock screen in front of the apps you choose, so your chats, gallery and banking apps stay private when someone else holds your phone. It also keeps photos and files in a vault that only opens inside the app.",
         features=["Lock any app with a PIN, pattern or fingerprint, or lock a whole group at once",
                   "Hide what an app shows in its notifications",
                   "Daily time limits for the apps that pull you in",
                   "An encrypted vault for photos, videos, documents and audio",
                   "Intruder selfie: a photo of anyone who enters a wrong PIN",
                   "Skip the lock on trusted Wi-Fi or Bluetooth, like at home or in your car"],
         price="Free with ads. Premium is a one-time purchase that removes ads and unlocks every feature."),
    dict(slug="app-lock-pro", name="App Lock Pro", full="App Lock Pro: Lock & Vault", pkg="com.lock.appslocker.pro",
         group="privacy", accent="#e0a21a",
         tagline="Every App Lock feature for one price, with no ads and no in-app purchases.",
         about="App Lock Pro is the paid edition of App Lock. It has the same lock screen, vault and notification hiding, with no limits on how many apps you limit or how many files you keep.",
         features=["Lock any app with a PIN, pattern or fingerprint",
                   "Hide notifications for any number of apps, with an hourly or daily digest",
                   "Time limits, open limits and a 5-second pause before an app opens",
                   "An encrypted vault with no file limit",
                   "Intruder selfie with email alerts, and an alarm after repeated wrong attempts",
                   "Your own lock colour and wallpaper"],
         price="Paid app. No ads and no in-app purchases."),
    dict(slug="latch", name="Latch", full="Latch: App Blocker & Focus", pkg="com.goapps.latch",
         group="privacy", accent="#7a52f2",
         tagline="Block apps, Shorts and Reels on a schedule or a time limit.",
         about="Latch blocks the apps you choose at the times you choose. Strict mode makes you wait out a cooldown you set in advance before you can end a block early.",
         features=["Block apps on a schedule, for example work hours or bedtime",
                   "Strict mode with a cooldown, an uninstall guard and a Settings block",
                   "Block YouTube Shorts, Instagram Reels and WhatsApp Status while the rest of each app keeps working",
                   "Daily time limits, launch limits and a pause before an app opens",
                   "A health check that tells you when protection drops, with fixes for Samsung, Xiaomi, Oppo and other phones",
                   "No account and no ads"],
         price="Free for up to 3 blocked apps. Latch Pro adds unlimited rules, time limits and feed blocking."),
    dict(slug="hush", name="Hush", full="Hush: Notification Cleaner", pkg="com.goapps.hush",
         group="privacy", accent="#2fbfa0",
         tagline="Mute spam notifications, calm group chats and get the rest in a digest.",
         about="Hush shows which apps send you the most notifications and lets you fix each one with a tap. It has no internet permission, so nothing it sees leaves your phone.",
         features=["A weekly report of your noisiest apps",
                   "Block promo notifications from shopping, food and game apps",
                   "One buzz for a burst of group messages instead of twenty",
                   "Low-priority notifications arrive together at times you pick",
                   "Quiet hours, with calls from VIP contacts still ringing",
                   "A searchable history that keeps messages the sender deleted"],
         price="Free, with no ads. Hush Pro is a one-time purchase for custom rules and more digests."),

    dict(slug="resaid", name="Resaid", full="Resaid - Unsent Messages", pkg="com.goapps.resaid",
         group="privacy", accent="#0f5a5a",
         tagline="Read messages after they are deleted. Everything stays on your phone.",
         about="Resaid saves the words of a message when its notification arrives. If the sender deletes the message, you can still read it, in the chat where it was. It can't bring back messages from before you installed it.",
         features=["Deleted messages stay in the chat, marked with the time they were deleted",
                   "Both versions of a message that someone edited",
                   "An alert that tells you who deleted a message. With Pro it also shows the words",
                   "The notifications of your other apps, and you choose which apps it saves",
                   "Search, also in Arabic with or without vowel marks",
                   "An encrypted database on your phone, and a lock with your fingerprint, face or phone PIN"],
         price="Free, with ads. You can read 1 deleted or edited message a day, 1 more for each ad you choose to watch, and the last 3 days. Resaid Pro is a one-time purchase or a yearly subscription, with no daily limit, the full history and no ads."),

    dict(slug="auto-redial", name="Auto Redial Pro", full="Auto Redial Pro", pkg="com.goapps.autoredial",
         group="tools", accent="#2f5fe0",
         tagline="Calls a busy number again and again until someone answers.",
         about="Type the number, tap Start and put the phone down. When the call goes through, the app stops and lets you know. It is made for lines that are always busy, such as clinics, government offices, banks, airlines and ticket lines.",
         features=["Wait 0 to 60 seconds between calls",
                   "Stop after a set number of calls, or keep going until someone answers",
                   "Tells a busy line, no answer and a real answer apart",
                   "Hang up a call that rings too long and try again",
                   "Saved numbers with their own settings, and SIM 1 or SIM 2 on dual-SIM phones",
                   "Pause, resume or stop from the notification",
                   "In 13 languages, including Arabic, Hindi, Japanese and Turkish"],
         price="Free with ads. Premium is a one-time purchase that removes ads and adds scheduled starts and unlimited saved numbers.",
         local_shots=True),
    dict(slug="directchat", name="DirectChat", full="DirectChat - Quick Message", pkg="com.goapps.directchat",
         group="tools", accent="#7b2ff0",
         tagline="Message a phone number without saving it to your contacts first.",
         about="Type a number and DirectChat opens a chat with it. Numbers you only needed once stay out of your contact list.",
         features=["Start a WhatsApp chat from a typed number",
                   "Favorites for numbers you message often",
                   "A list of numbers you messaged recently",
                   "Turn a phone number or any text into a QR code",
                   "Your numbers and favorites are stored on your iPhone"],
         price="Free, with no ads."),
    dict(slug="widgelia", name="Widgelia", full="Widgelia - Photo Widget", pkg="com.goapps.widgelia",
         group="tools", accent="#24487c",
         tagline="Photo, clock, calendar and to-do widgets drawn like postage stamps.",
         about="Widgelia puts widgets on your home screen that look as if they came from the same stamp album. Pick a theme and all of them change together, with a wallpaper and app icons to match.",
         features=["20 kinds of widget, among them photos, clock, countdown, calendar, moon phase and prayer times",
                   "To-do lists and habits you tick off on the home screen",
                   "60 themes, each with its own wallpaper",
                   "App icons in the same style, for the apps you choose",
                   "A design page for a widget of your own, with text, photos, stickers and shapes",
                   "No account. Your photos, lists and calendar stay on your phone and in your own backups"],
         price="Free for up to 6 widgets and 5 themes. Widgelia Pro is a subscription or a one-time purchase, with no limit on widgets and every theme, wallpaper and icon."),
    dict(slug="voltglow", name="Voltglow", full="Voltglow: Charging animation", pkg="com.goapps.voltglow",
         group="tools", accent="#1f8f80",
         tagline="Charging scenes, a battery ring around your camera and an edge light.",
         about="Plug in your phone and Voltglow lights it up. A charging scene fills the screen, a ring around the front camera shows the battery level, and a light runs along the edges. Use one effect or all three.",
         features=["35 animated charging scenes, many of them filling up as the battery charges",
                   "A battery ring around the camera hole, which you can move and size by hand",
                   "An edge light when you plug in, and a colour on the edges for each app that sends a notification",
                   "A bedside clock: at night the scene stays while charging and fades to a large, dim clock",
                   "A Quick Settings tile that shows your scene with one tap",
                   "Alerts at the battery level you choose, and a link to your phone's own charge limit"],
         price="Free, with 5 scenes, a different Pro scene each day and ads inside the app, never on the charging scene. Voltglow Pro is one payment, with every scene and no ads."),
    dict(slug="scanuro", name="Scanuro", full="Scanuro: PDF Scanner & OCR", pkg="com.appfactory.scanuro",
         group="tools", accent="#115c58",
         tagline="Scan paper to PDF, and copy the Arabic or English text on it.",
         about="Point your camera at a page or pick a photo. Scanuro finds the edges, straightens the page and saves a PDF with no watermark. Then it shows you which folder the file is in.",
         features=["Scan with the camera, or turn JPG and PNG images into a PDF",
                   "Copy printed text in Arabic and in Latin letters, as in English or French",
                   "Find a scan by a word on its pages",
                   "Merge, split, compress, sign and mark up PDFs",
                   "Both sides of an ID card on one A4 page",
                   "No account. Your documents are not uploaded"],
         price="Free with ads. Scanuro Pro is a subscription or a one-time purchase. It removes ads and adds an exact file size, passwords, page numbers, watermarks and backup."),
    dict(slug="wavelauncher", name="WaveLauncher", full="WaveLauncher One-Hand Launcher", pkg="com.goapps.wavelauncher",
         group="tools", accent="#2fb88f",
         tagline="A minimal home screen that puts every app within reach of one thumb.",
         about="WaveLauncher keeps your favourite apps low on the screen, where your thumb already is. Every other app is one slide away on the A to Z rail along the edge: run your thumb down it and that letter's apps appear under your finger.",
         features=["Up to six favourites on home, as a list or a grid",
                   "The A to Z rail on the left or right edge, with haptics",
                   "Proper Arabic sorting and search, and full right-to-left layout",
                   "Search apps, shortcuts and contacts, with quick math",
                   "Work profile and Private Space support",
                   "No ads and no account"],
         price="Free, with no ads. WaveLauncher Pro is an optional subscription with a 7-day free trial."),
    dict(slug="toolbox-pro", name="ToolBox Pro", full="ToolBox Pro: All-in-One Tools", pkg="com.toolboxpro.app",
         group="tools", accent="#4b3fe0",
         tagline="More than 110 calculators, converters and phone tests in one app.",
         about="ToolBox Pro replaces a folder of single-purpose apps. Most tools work offline, and it is translated into 10 languages.",
         features=["Device diagnostics: 23 tests for the battery, screen, sensors, speakers, cameras and more, with a PDF report",
                   "Scientific, loan, tip, VAT, BMI and date calculators",
                   "Unit, currency, time zone and Hijri calendar converters",
                   "Flashlight, compass, bubble level, ruler and sound meter",
                   "QR code scanner and generator, stopwatch and Pomodoro timer",
                   "Developer tools: JSON formatter, Base64, hashes, JWT and regex"],
         price="Free with ads. Pro is a one-time purchase, not a subscription."),
    dict(slug="apk-extractor", name="APK Extractor", full="APK Extractor", pkg="com.usefulapps.apkextractor",
         group="tools", accent="#2f6fd6",
         tagline="Save any installed app as an APK to back it up, share it or reinstall it later.",
         about="APK Extractor copies the APK of any app on your phone to a folder you choose. Split apps from Google Play are saved as one .apks file with every part included. It needs no root.",
         features=["Back up user and system apps to your phone or SD card",
                   "Share apps through any app; they are zipped so chat apps accept them",
                   "See each app's version, size, target SDK, install date and permissions",
                   "Search, filter and sort your apps",
                   "Pro: back up many apps at once, auto-backup on install or update, and version history"],
         price="Free with ads. Pro is a one-time purchase."),
    dict(slug="prayer-times", name="Muslim Prayer Times", full="Muslim Prayer Times: Qibla", pkg="com.islamic.goapps.prayertimes",
         group="tools", accent="#c9a43a",
         tagline="Prayer times for where you are, Azan alerts and a Qibla compass.",
         about="Muslim Prayer Times works out the five daily prayer times from your location, at home or when you travel, and plays the Azan when each one starts.",
         features=["Prayer times from your location, with a choice of calculation methods",
                   "Azan notifications with a choice of muezzins",
                   "A Qibla compass that points to the Kaaba",
                   "A prayer tracker to log your daily prayers",
                   "Zakat calculator and reminders",
                   "Hijri calendar with Islamic dates"],
         price="Free, with in-app purchases."),

    dict(slug="stardoku", name="Stardoku", full="Stardoku: Star Logic Puzzle", pkg="app.kawkaba",
         group="games", accent="#5a2fc0",
         tagline="A star logic puzzle. Solve 336 levels to light up 28 real constellations.",
         about="Place one star in every row, column and coloured region, and keep stars from touching, even at a corner. Each board has exactly one solution that you can reach without guessing.",
         features=["336 levels across 28 constellations, twelve levels each",
                   "Each solved level lights a star on a map drawn from real star positions",
                   "Black holes, number clues and two-star boards in later levels",
                   "A daily puzzle that is the same for every player",
                   "Plays offline with no account"],
         price="Free with ads."),
    dict(slug="catsdoku", name="Catsdoku", full="Catsdoku: Cat Logic Puzzle", pkg="com.goapps.catsdoku",
         group="games", accent="#f08a5d",
         tagline="Find a home for every cat. A logic puzzle for children and families.",
         about="Put one cat in every row, column and colour, and never two cats side by side. Every board has one answer, and a hint fish explains the next move in a short sentence.",
         features=["336 levels across 28 worlds",
                   "Puddles, number clues and two-cat gardens in later levels",
                   "Hints that place the next cat and say why",
                   "A new daily puzzle every day",
                   "Plays in English and Arabic, offline, with no sign-in"],
         price="Free with child-friendly, non-personalised ads. One purchase removes the ads between levels."),
    dict(slug="paper-trick", name="Paper Trick", full="Paper Trick", pkg="com.goapps.papertrick",
         group="games", accent="#c0392b",
         tagline="A paper theatre where the host lies. Outsmart him in 150 trick puzzles.",
         about="Crease, the host, gives you an instruction for every trick. Sometimes he means it. You fold, peel, tear, tilt the phone or do nothing at all, and the answer is always on the screen.",
         features=["150 hand-made trick puzzles across 7 worlds",
                   "Paper you can fold, peel and tear",
                   "Three hints per level, from a nudge to the full answer",
                   "No pixel hunting and no luck",
                   "Works offline once installed"],
         price="Free with ads. Hints can also be earned by watching an ad you choose."),
]
BY_SLUG = {a["slug"]: a for a in APPS}

# The background colour behind each app on the home page and its own page, taken from its icon or main screen.
FIELD = {
    "app-lock": "#cfc8ff", "app-lock-pro": "#ffc247", "latch": "#5a35e0", "hush": "#0d1a24", "resaid": "#c5f3e4",
    "auto-redial": "#1f5fe0", "directchat": "#1b7f60", "wavelauncher": "#a9e4cf", "toolbox-pro": "#ff9d5c",
    "apk-extractor": "#b9d8ff", "widgelia": "#ee7f64", "voltglow": "#0e2a2e", "scanuro": "#e8dfca", "prayer-times": "#10314a",
    "stardoku": "#2b1163", "catsdoku": "#ffb3cf", "paper-trick": "#c5301f",
}
INK = "#17130f"


def contrast(a, b):
    def lum(h):
        c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        c = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
        return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + .05) / (lo + .05)


def field(slug):
    """CSS variables for a colour field: the colour, and the text colour that is easier to read on it."""
    f = FIELD[slug]
    on = max((INK, "#ffffff"), key=lambda c: contrast(f, c))
    assert contrast(f, on) >= 4.5, f"{slug}: text is hard to read on {f}"
    return f"--field:{f};--on:{on}"

# App Store pages, checked 24 December 2026. Apps not listed here are Android only.
IOS = {
    "latch": "https://apps.apple.com/app/id6825939547",
    "directchat": "https://apps.apple.com/app/id6759843154",
    "toolbox-pro": "https://apps.apple.com/app/id6759578580",
    "stardoku": "https://apps.apple.com/app/id6838046446",
    "catsdoku": "https://apps.apple.com/app/id6841112950",
}
# Not on Google Play. Their ios*.webp images are the main screenshots, and they have no promo video.
IOS_ONLY = {"directchat"}

# In review at Google Play: shown as "Coming soon", with no store link, video or "What's new".
# When the store page opens: empty this set, set the date in UPDATES and add the launch article.
SOON = {"resaid", "widgelia", "voltglow"}

# "Updated on" and "What's new" from each Google Play listing, checked 23 December 2026.
UPDATES = {
    "app-lock-pro": ("2026-12-19", "Fixed a crash that could happen after you restart your phone. App Lock now starts protecting your locked apps sooner after the first unlock."),
    "stardoku": ("2026-12-01", "A new look: a glowing night sky across the whole game. New players get a short introduction to the rules, the map shows your path level by level, and the first levels guide you and explain any wrong star."),
    "toolbox-pro": ("2026-11-10", None),
    "latch": ("2026-12-19", "Easier setup: 3 screens, and one sheet to fix whatever is off\nYour first rule in one tap, picked from the apps you use most\nPlainer words in strict mode, and Samsung phones no longer freeze the block"),
    "app-lock": ("2026-12-23", "Camera and other apps now lock almost instantly on Samsung phones, including One UI 9. App Lock no longer shows the \"displaying over other apps\" notice, and it stays in Recents behind your PIN."),
    "catsdoku": ("2026-11-30", "First release."),
    "hush": ("2026-10-14", None),
    "resaid": ("2026-12-28", "First release."),
    "widgelia": ("2026-12-30", "First release."),
    "voltglow": ("2026-12-30", "First release."),
    "scanuro": ("2026-12-26", "First release."),
    "wavelauncher": ("2026-12-18", "New weather view: 24 hours, 7 days, wind and humidity\nWidget pages: put a widget anywhere\nWidget stacks: swipe left or right, so lists inside can scroll\nFoldables: two apps per row when unfolded\nNew Help in Settings: answers about every feature, with search\nFolders: choose a gray or black background in Settings, Home screen\nIcons only: favorites without names\nOne-line notification cards: tap one to read the message"),
    "auto-redial": ("2026-12-18", "New look: three home screens, a keypad and history\nTells a real answer from a busy line or no answer\n0-second wait, a ring limit and a time limit for the session\nPut a saved number on your home screen\nPremium, pay once: no ads, start at a set time on a date or chosen days, keys after an answer, more looks\nFixed redialing that could stop on \"Calling…\""),
    "prayer-times": ("2026-09-26", "Full athan playback with a Stop button, custom athan sounds from your phone, a new Abdul Basit Abdus Samad athan, correct prayer times during daylight saving, and automatic city and method update when you travel."),
    "paper-trick": ("2026-11-09", "First release of the Papertrick Show: 150 trick puzzles across 7 worlds."),
    "directchat": ("2026-03-03", None),
    "apk-extractor": ("2026-10-17", "New Pro: auto-backup apps when they update, keep old versions to roll back, and back up many apps at once\nSplit apps from Google Play are now saved as .apks with every part included\nFixed app icons sometimes showing on the wrong app while scrolling\nNew look for the upgrade screen and bug fixes"),
}


AR_MONTHS = "يناير فبراير مارس أبريل مايو يونيو يوليو أغسطس سبتمبر أكتوبر نوفمبر ديسمبر".split()


def nice_date(iso, lang="en"):
    d = date.fromisoformat(iso)
    if lang == "ar":
        return f"{d.day} {AR_MONTHS[d.month - 1]} {d.year}"
    return f"{d.day} {d.strftime('%B %Y')}"


def inline(t):
    t = escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)


def dims(src):
    from PIL import Image
    with Image.open(ROOT / src.lstrip("/")) as im:
        return im.size


def gallery(lines):
    """Lines like ![alt](/img/x.webp) Caption with [links](url), shown as one row of screenshots."""
    items = ""
    for l in lines:
        m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)\s*(.*)", l)
        alt, src, cap = m.groups()
        w, h = dims(src)
        items += (f'<li><figure><img src="{src}" alt="{escape(alt)}" width="{w}" height="{h}" loading="lazy">'
                  + (f"<figcaption>{inline(cap)}</figcaption>" if cap else "") + "</figure></li>")
    return f'<ul class="gallery" tabindex="0">{items}</ul>'


def markdown(text):
    """The small Markdown subset the posts use: ## headings, - lists, 1. steps, | tables, paragraphs, links, bold, `code`."""
    out = []
    for block in text.strip().split("\n\n"):
        lines = block.strip().split("\n")
        if lines[0].startswith("## "):
            out.append(f"<h2>{inline(lines[0][3:])}</h2>")
        elif all(l.startswith("- ") for l in lines):
            out.append("<ul>" + "".join(f"<li>{inline(l[2:])}</li>" for l in lines) + "</ul>")
        elif all(re.match(r"\d+\. ", l) for l in lines):
            out.append('<ol class="steps">' + "".join(f"<li><span>{inline(l.split('. ', 1)[1])}</span></li>" for l in lines) + "</ol>")
        elif all(l.startswith("![") for l in lines):
            out.append(gallery(lines))
        elif lines[0].startswith("|"):
            rows = [[c.strip() for c in l.strip("|").split("|")] for l in lines if not set(l) <= set("|-: ")]
            headrow = "".join(f'<th scope="col">{inline(c)}</th>' for c in rows[0])
            body = "".join("<tr>" + f'<th scope="row">{inline(r[0])}</th>' + "".join(f"<td>{inline(c)}</td>" for c in r[1:]) + "</tr>" for r in rows[1:])
            out.append(f'<div class="table-wrap" tabindex="0"><table><thead><tr>{headrow}</tr></thead><tbody>{body}</tbody></table></div>')
        else:
            out.append(f"<p>{inline(' '.join(lines))}</p>")
    return "\n".join(out)


def load_posts():
    posts = []
    for f in sorted((ROOT / "posts").glob("*.md"), reverse=True):
        meta, body = f.read_text().split("\n---\n", 1)
        p = dict(l.split(": ", 1) for l in meta.strip().split("\n"))
        p["tags"] = [t.strip() for t in p.get("tags", "").split(",") if t.strip()]
        p["slug"] = f.stem[11:]
        p["html"] = markdown(body)
        assert p["app"] in BY_SLUG, f"{f.name}: unknown app {p['app']}"
        posts.append(p)
    return sorted(posts, key=lambda p: p["date"], reverse=True)


POSTS = load_posts()


def shots(a, prefix="s"):
    if a["slug"] in IOS_ONLY:
        prefix = "ios"
    d = ROOT / "img" / a["slug"]
    return sorted((p.name for p in d.glob(f"{prefix}[0-9]*.webp")), key=lambda n: int(n[len(prefix):-5]))


LAZY = ' loading="lazy"'


def size(a, s):
    return dims(f"img/{a['slug']}/{s}")


def head(title, desc, path, og_image, extra="", style="", lang="en"):
    url = SITE + path
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="GO Apps">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}{og_image}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="{style[8:15] or '#ffcb2e'}">
<meta name="color-scheme" content="light dark">
<link rel="preload" href="/fonts/bricolage-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/css/site.css">
<link rel="alternate" type="application/rss+xml" title="GO Apps news" href="/feed.xml">
<script src="/js/store.js" defer></script>
{extra}</head>
<body{f' class="app-page" style="{style}"' if style else ""}>
<a class="skip" lang="en" href="#main">Skip to content</a>
<header class="top" lang="en">
  <div class="wrap top-in">
    <a class="brand" href="/" aria-label="GO Apps home"><span class="mark" aria-hidden="true">GO</span> Apps</a>
    <nav aria-label="Main">
      <a href="/#apps">Apps</a>
      <a href="/news/">News</a>
      <a href="/privacy/">Privacy</a>
      <a href="/contact/">Contact</a>
    </nav>
  </div>
</header>
<main id="main">
"""


def foot():
    icons = "".join(f'<li><a href="/apps/{a["slug"]}/"><img src="/img/{a["slug"]}/icon.webp" width="56" height="56" alt="{escape(a["name"])}" loading="lazy"></a></li>' for a in APPS)
    return f"""</main>
<footer class="foot" lang="en">
  <div class="wrap foot-in">
    <ul class="foot-icons" aria-label="All our apps">{icons}</ul>
    <p><strong>GO Apps</strong> publishes apps on <a href="{DEV_PAGE}">Google Play</a> and the App Store.</p>
    <nav aria-label="Footer">
      <a href="/#apps">Apps</a>
      <a href="/news/">News and updates</a>
      <a href="/feed.xml">RSS feed</a>
      <a href="/privacy/">Privacy policy</a>
      <a href="/contact/">Contact</a>
    </nav>
    <p class="fine">&copy; {YEAR} GO Apps. Google Play and the Google Play logo are trademarks of Google LLC. App Store is a service mark of Apple Inc.</p>
  </div>
</footer>
</body>
</html>
"""


def store_attrs(a):
    """The link opens Google Play. On iPhone and iPad, js/store.js swaps in the App Store page."""
    if a["slug"] in SOON:
        return f'href="/apps/{a["slug"]}/"'
    ios = IOS.get(a["slug"])
    if a["slug"] in IOS_ONLY:
        return f'href="{ios}"'
    return f'href="{PLAY}{a["pkg"]}"' + (f' data-ios="{ios}"' if ios else "")


def platforms(a):
    if a["slug"] in IOS_ONLY:
        return "iPhone"
    return "Android and iPhone" if a["slug"] in IOS else "Android"


def get_app(a):
    if a["slug"] in SOON:
        return '<p class="soon">Coming soon to Google Play</p>'
    name = escape(a["name"])
    ios = IOS.get(a["slug"])
    apple = (f'<a href="{ios}"><img src="/img/app-store-badge.svg" width="120" height="40" alt="Download {name} on the App Store"></a>'
             if ios else "")
    only = a["slug"] in IOS_ONLY
    play = "" if only else f'<a href="{PLAY}{a["pkg"]}"><img class="play-badge" src="/img/google-play-badge.png" width="646" height="250" alt="Get {name} on Google Play"></a>'
    return f"""<div class="get">
        <a class="btn get-btn" {store_attrs(a)}>{"Get it on the App Store" if only else "Get the app"}</a>
        <div class="badges">{play}{apple}</div>
      </div>"""


def row(a):
    """One app as a colour poster, with its real screen."""
    name = escape(a["name"])
    w, h = size(a, "thumb.webp")
    return f"""<li class="tile" style="{field(a['slug'])}">
  <div class="tile-text">
    <img class="icon" src="/img/{a['slug']}/icon.webp" width="64" height="64" alt="" loading="lazy">
    <h3><a class="stretch" {store_attrs(a)}>{name}{"" if a['slug'] in SOON else f'<span class="sr">, open {"on the App Store" if a["slug"] in IOS_ONLY else "in your app store"}</span>'}</a></h3>
    <p>{escape(a['tagline'])}</p>
    <p class="tile-more"><a href="/apps/{a['slug']}/">About<span class="sr"> {name}</span></a> <span>{"Coming soon to Android" if a['slug'] in SOON else platforms(a)}</span></p>
  </div>
  <img class="tile-shot" src="/img/{a['slug']}/thumb.webp" width="{w}" height="{h}" alt="" loading="lazy">
</li>"""


FEATURED = ["wavelauncher", "auto-redial", "catsdoku", "latch", "paper-trick"]  # the fan of phones, left to right


def home():
    screens = "".join(
        f"""<li><a href="/apps/{s}/"><img src="/img/{s}/thumb.webp" alt="{escape(BY_SLUG[s]['name'])}" width="{size(BY_SLUG[s], 'thumb.webp')[0]}" height="{size(BY_SLUG[s], 'thumb.webp')[1]}"></a></li>"""
        for s in FEATURED)
    sections = ""
    for key, title, blurb in GROUPS:
        apps = [a for a in APPS if a["group"] == key]
        sections += f"""<section class="group" id="g-{key}" aria-labelledby="h-{key}">
  <div class="group-head"><h2 id="h-{key}">{title}</h2><p>{blurb}</p></div>
  <ul class="tiles tiles-{key}">
{chr(10).join(row(a) for a in apps)}
  </ul>
</section>
"""
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "GO Apps", "url": SITE + "/",
          "sameAs": [DEV_PAGE]}
    latest = [p for i, p in enumerate(POSTS) if p["app"] not in {q["app"] for q in POSTS[:i]}][:3]  # one per app
    android = len(APPS) - len(IOS_ONLY) - len(SOON)
    desc = f"GO Apps makes {android} apps for Android and {len(IOS)} for iPhone and iPad: app lockers, focus and notification tools, a redialer, a launcher, utilities and logic puzzles."
    return (head("GO Apps: everyday apps and puzzles for Android and iPhone", desc, "/", "/img/og-home.png",
                 f'<script type="application/ld+json">{json.dumps(ld)}</script>\n')
            + f"""<section class="hero">
  <div class="wrap hero-in">
    <h1>Everyday apps and puzzles for Android and iPhone.</h1>
    <div class="hero-side">
      <p class="lede">GO Apps publishes {android} apps on Google Play and {len(IOS)} on the App Store. Most work offline, need no account and keep what you do on your phone.</p>
      <p class="hero-links"><a class="btn" href="#apps">See all {len(APPS)} apps</a> <a class="link" href="{DEV_PAGE}">GO Apps on Google Play</a></p>
    </div>
  </div>
  <ul class="fan" aria-label="Some of our apps">{screens}</ul>
</section>
<div class="wrap index" id="apps">
{sections}</div>
<section class="wrap group" aria-labelledby="h-news">
  <div class="group-head"><h2 id="h-news">News and updates</h2><p><a href="/news/">All posts</a> or <a href="/feed.xml">RSS</a></p></div>
  <ul class="news-list">{"".join(post_item(p) for p in latest)}</ul>
</section>
""" + foot())


def whatsnew(a):
    when, text = UPDATES[a["slug"]]
    if not text or a["slug"] in SOON:
        return ""
    lines = text.split("\n")
    body = ("<ul>" + "".join(f"<li>{escape(l)}</li>" for l in lines) + "</ul>") if len(lines) > 1 else f"<p>{escape(text)}</p>"
    return f"""<div class="whatsnew"><h2>What's new</h2><p class="meta">Google Play update of {nice_date(when)}</p>{body}</div>"""


def app_news(a):
    mine = [p for p in POSTS if p["app"] == a["slug"]]
    if not mine:
        return ""
    return '<div class="app-news"><h2>News and guides</h2><ul class="news-list">' + "".join(post_item(p) for p in mine) + "</ul></div>"


def tags(p):
    return ("مقارنة" if "comparison" in p["tags"] else "دليل") if p.get("lang") == "ar" else escape(", ".join(p["tags"]))


def post_item(p):
    rtl = ' lang="ar" dir="rtl"' if p.get("lang") == "ar" else ""
    return f"""<li{rtl}><img class="news-icon" src="/img/{p['app']}/icon.webp" width="64" height="64" alt="" loading="lazy"><div><p class="meta"><time datetime="{p['date']}">{nice_date(p['date'], p.get('lang'))}</time><span>{escape(BY_SLUG[p['app']]['name'])}</span><span class="tag">{tags(p)}</span></p>
<h3><a href="/news/{p['slug']}/">{inline(p['title'])}</a></h3><p>{escape(p['summary'])}</p></div></li>"""


def news_index():
    comp = [p for p in POSTS if "comparison" in p["tags"]]
    guides = [p for p in POSTS if "guide" in p["tags"]]
    rel = [p for p in POSTS if p not in comp + guides]
    items = (f'<p class="jump"><a href="#releases">News ({len(rel)})</a> <a href="#guides">Guides ({len(guides)})</a> <a href="#comparisons">Comparisons ({len(comp)})</a></p>'
             f'<h2 id="releases">News</h2><ul class="news-list">{"".join(post_item(p) for p in rel)}</ul>'
             f'<h2 id="guides">Guides</h2><p>How to do one thing on your phone, including the ways that need no extra app.</p>'
             f'<ul class="news-list">{"".join(post_item(p) for p in guides)}</ul>'
             f'<h2 id="comparisons">Comparisons</h2><p>Our apps next to other apps, using only what each Google Play listing says.</p>'
             f'<ul class="news-list">{"".join(post_item(p) for p in comp)}</ul>')
    return (head("News and updates | GO Apps", "Release notes, how-to guides and fair comparisons for GO Apps' Android and iPhone apps.", "/news/", "/img/og-home.png")
            + f"""<article class="wrap prose">
<h1>News and updates</h1>
<p class="lede">Release notes for our apps, how-to guides, and comparisons with other apps built only from public store listings. <a href="/feed.xml">Follow with RSS</a>.</p>
{items}
</article>
""" + foot())


def post_page(p):
    a = BY_SLUG[p["app"]]
    ar = p.get("lang") == "ar"
    checked = f'<p class="checked">Store listings checked on {nice_date(p["checked"])}.</p>' if p.get("checked") else ""
    day = p.get("updated", p["date"])
    label = "" if day == p["date"] else "آخر تحديث " if ar else "Updated "
    when = f'<time datetime="{day}">{label}{nice_date(day, p.get("lang"))}</time>'
    ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": p["title"], "datePublished": p["date"], "dateModified": day,
          "description": p["summary"], "inLanguage": p.get("lang", "en"), "url": SITE + f"/news/{p['slug']}/", "publisher": {"@type": "Organization", "name": "GO Apps"}}
    return (head(f"{p['title']} | GO Apps", p["summary"], f"/news/{p['slug']}/", f"/img/{a['slug']}/og.jpg",
                 f'<script type="application/ld+json">{json.dumps(ld)}</script>\n', lang=p.get("lang", "en"))
            + f"""<article class="wrap prose post"{' dir="rtl"' if ar else ''}>
<p class="crumb"><a href="/news/">{'الأخبار والأدلة' if ar else 'News and updates'}</a></p>
<h1>{inline(p['title'])}</h1>
<p class="meta">{when}<a href="/apps/{a['slug']}/">{escape(a['name'])}</a><span class="tag">{tags(p)}</span></p>
{checked}
{p['html']}
</article>
""" + foot())


def feed():
    def rfc(d):
        return format_datetime(datetime.fromisoformat(d).replace(hour=12, tzinfo=timezone.utc))
    items = "".join(f"""  <item>
    <title>{escape(p['title'])}</title>
    <link>{SITE}/news/{p['slug']}/</link>
    <guid>{SITE}/news/{p['slug']}/</guid>
    <pubDate>{rfc(p['date'])}</pubDate>
    <description>{escape(p['summary'])}</description>
  </item>
""" for p in POSTS)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
<channel>
  <title>GO Apps news</title>
  <link>{SITE}/news/</link>
  <description>Release notes, guides and comparisons for GO Apps' Android and iPhone apps.</description>
  <language>en</language>
{items}</channel>
</rss>
"""


def ios_row(a):
    ios = shots(a, "ios")
    if not ios or a["slug"] in IOS_ONLY:
        return ""
    imgs = "".join(
        f'<li><img src="/img/{a["slug"]}/{s}" alt="{escape(a["name"])} on iPhone, screenshot {i} of {len(ios)}" width="{size(a, s)[0]}" height="{size(a, s)[1]}" loading="lazy"></li>'
        for i, s in enumerate(ios, 1))
    return f"""<section class="shots ios" aria-labelledby="ios-h">
  <div class="wrap"><h2 id="ios-h">On iPhone</h2><p class="meta">From the <a href="{IOS[a['slug']]}">App Store listing</a></p></div>
  <ul class="wrap shot-row" tabindex="0">{imgs}</ul>
</section>"""


def label(t):
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", escape(t, quote=False))


def howto(a):
    steps, tips = HOWTO[a["slug"]]
    return (f'<h2 id="how-to">How to {"play" if a["group"] == "games" else "use"} {escape(a["name"])}</h2>\n'
            + ('<p class="meta">These steps are for Android. The iPhone app is a little different.</p>\n' if a["slug"] in IOS and a["slug"] not in IOS_ONLY and a["group"] != "games" else "")
            + f'<ol class="steps">{"".join(f"<li><span>{label(s)}</span></li>" for s in steps)}</ol>\n'
            f'<h3>Good to know</h3>\n<ul>{"".join(f"<li>{label(t)}</li>" for t in tips)}</ul>')


def promo(a):
    """The short video made by videos.py. It ends with the Google Play badge, so not before the release."""
    if a["slug"] in IOS_ONLY | SOON:
        return ""
    v = f"/img/{a['slug']}/promo"
    return (f'<figure class="promo"><video controls playsinline muted preload="none" width="1280" height="720" poster="{v}.jpg" src="{v}.mp4" '
            f'aria-label="{escape(a["name"])} video"></video><figcaption>{escape(a["name"])} in under 20 seconds. No sound.</figcaption></figure>')


def app_page(a):
    imgs = "".join(
        f'<li><img src="/img/{a["slug"]}/{s}" alt="{escape(a["name"])} screenshot {i} of {len(shots(a))}" width="{size(a, s)[0]}" height="{size(a, s)[1]}"{LAZY if i > 3 else ""}></li>'
        for i, s in enumerate(shots(a), 1))
    feats = "".join(f"<li>{escape(f)}</li>" for f in a["features"])
    group = next(g for g in GROUPS if g[0] == a["group"])
    more = [b for b in APPS if b["group"] == a["group"] and b is not a][:3]
    only = a["slug"] in IOS_ONLY
    ld = {"@context": "https://schema.org", "@type": "MobileApplication", "name": a["full"],
          "operatingSystem": "iOS" if only else "Android, iOS" if a["slug"] in IOS else "Android", "applicationCategory": "GameApplication" if a["group"] == "games" else "UtilitiesApplication",
          "description": a["tagline"], "url": SITE + f"/apps/{a['slug']}/", **({} if a["slug"] in SOON else {"installUrl": IOS[a["slug"]] if only else PLAY + a["pkg"]}),
          "image": SITE + f"/img/{a['slug']}/icon.webp", "publisher": {"@type": "Organization", "name": "GO Apps"}}
    video = {"@context": "https://schema.org", "@type": "VideoObject", "name": f"{a['name']} promo video", "description": a["tagline"],
             "thumbnailUrl": SITE + f"/img/{a['slug']}/promo.jpg", "contentUrl": SITE + f"/img/{a['slug']}/promo.mp4", "uploadDate": "2026-12-24T00:00:00+00:00"}
    title = f"{a['full']} for {platforms(a)} | GO Apps"
    return (head(title, a["tagline"], f"/apps/{a['slug']}/", f"/img/{a['slug']}/og.jpg",
                 f'<script type="application/ld+json">{json.dumps(ld)}</script>\n' + ("" if only or a["slug"] in SOON else f'<script type="application/ld+json">{json.dumps(video)}</script>\n'), field(a["slug"]))
            + f"""<section class="app-hero">
  <div class="wrap app-hero-in">
    <div class="app-hero-text">
      <img class="app-icon" src="/img/{a['slug']}/icon.webp" width="112" height="112" alt="">
      <p class="crumb"><a href="/#g-{a['group']}">{group[1]}</a></p>
      <h1>{escape(a['full'])}</h1>
      <p class="lede">{escape(a['tagline'])}</p>
      {get_app(a)}
    </div>
    <img class="hero-shot" src="/img/{a['slug']}/thumb.webp" width="315" height="560" alt="{escape(a['name'])} main screen">
  </div>
</section>
<section class="shots" aria-label="Screenshots">
  <ul class="wrap shot-row" tabindex="0">{imgs}</ul>
</section>
{ios_row(a)}
<div class="wrap app-body">
  <section class="about">
    {promo(a)}
    <h2>What it does</h2>
    <p>{escape(a['about'])}</p>
    <ul class="ticks">{feats}</ul>
    <img class="feature" src="/img/{a['slug']}/og.jpg" width="{dims(f"img/{a['slug']}/og.jpg")[0]}" height="{dims(f"img/{a['slug']}/og.jpg")[1]}" alt="" loading="lazy">
    {howto(a)}
    {whatsnew(a)}
    {app_news(a)}
  </section>
  <aside class="facts" aria-label="Details">
    <dl>
      <dt>Price</dt><dd>{escape(a['price'])}</dd>
      <dt>Platform</dt><dd>{"iPhone and iPad with iOS 17 or later, from the App Store" if only else "Android, from Google Play. iPhone and iPad, from the App Store." if a["slug"] in IOS else "Android 8 or later. Coming soon to Google Play." if a["slug"] in SOON else "Android, from Google Play"}</dd>
      {"" if a["slug"] in SOON else f'<dt>Last updated</dt><dd>{nice_date(UPDATES[a["slug"]][0])}</dd>'}
      {"" if only else f"<dt>Package</dt><dd><code>{a['pkg']}</code></dd>"}
      <dt>Privacy</dt><dd><a href="/privacy/{a['slug']}/">{escape(a['name'])} privacy policy</a></dd>
    </dl>
  </aside>
</div>
<section class="wrap more" aria-labelledby="more">
  <h2 id="more">Related apps</h2>
  <ul class="tiles tiles-more">
{chr(10).join(row(b) for b in more)}
  </ul>
</section>
""" + foot())


def privacy():
    rows = "".join(
        f'<tr><th scope="row"><a href="/apps/{a["slug"]}/">{escape(a["name"])}</a></th><td><a href="/privacy/{a["slug"]}/">Read the policy<span class="sr"> for {escape(a["name"])}</span></a></td></tr>'
        for a in APPS)
    return (head("Privacy policy | GO Apps", "How GO Apps and this website handle your data, with links to the privacy policy of each app.", "/privacy/", "/img/og-home.png")
            + f"""<article class="wrap prose">
<h1>Privacy policy</h1>
<p class="meta">Last updated 31 December 2026</p>

<h2>This website</h2>
<p>This website has no cookies, no ads and no forms, and it does not ask for your name, email or any other personal information.</p>
<p>We count visits with our own counter. It records which page was opened, the site you came from, your country, and whether you tapped a store button. We keep only hourly totals, for 62 days, and we don't store your IP address or anything that identifies you. The counter runs on Cloudflare and the website on GitHub. Like any host, they may keep standard server logs, such as IP addresses and the pages requested, to run and protect the service.</p>
<p>Links from this website to our apps on Google Play include the name of the page you came from. Google Play uses it to show us how many installs each page leads to. It doesn't identify you.</p>
<p>Links to Google Play take you to Google's site, where <a href="https://policies.google.com/privacy">Google's privacy policy</a> applies.</p>

<h2>Our apps</h2>
<p>Each app has its own privacy policy, because each one asks for different permissions and some show ads. The policy for an app is also linked from its store listing. In short:</p>
<ul>
  <li>We do not sell personal data.</li>
  <li>Apps that show ads use Google AdMob, which may collect your device's advertising ID. Each app's policy lists what it collects.</li>
  <li>Purchases go through Google Play or the App Store. We never see your card details.</li>
</ul>

<h2>Policy for each app</h2>
<table class="policies">
<thead><tr><th scope="col">App</th><th scope="col">Privacy policy</th></tr></thead>
<tbody>{rows}</tbody>
</table>

<h2>Children</h2>
<p>Catsdoku is made for children and families. It shows only child-friendly ads that are not personalised.</p>

<h2>Contact</h2>
<p>Questions about privacy: {contact_line()}</p>
</article>
""" + foot())


# Apps whose store page is not public yet: only the policy is served, because the app and Google Play link to it.
# Move the app to APPS when its store page opens.
POLICY_ONLY = [dict(slug="winnow", name="Winnow")]


def policy(a):
    body = (ROOT / "policies" / f"{a['slug']}.html").read_text()
    crumb = "" if a in POLICY_ONLY else f'''<p class="crumb"><a href="/apps/{a['slug']}/"><img src="/img/{a['slug']}/icon.webp" width="28" height="28" alt="">{escape(a['name'])}</a></p>'''
    return (head(f"{a['name']} privacy policy | GO Apps", f"What {a['name']} collects, what stays on your phone, which permissions it uses and how to contact us.", f"/privacy/{a['slug']}/", "/img/og-home.png")
            + f"""<article class="wrap prose policy">
{crumb}
<h1>{escape(a['name'])} privacy policy</h1>
{body}</article>
""" + foot())


def contact():
    opts = "".join(f'<li><a href="/apps/{a["slug"]}/">{escape(a["name"])}</a></li>' for a in APPS)
    return (head("Contact | GO Apps", "Email GO Apps about any of our apps: support, bugs, refunds, press or privacy questions.", "/contact/", "/img/og-home.png")
            + f"""<article class="wrap prose">
<h1>Contact</h1>
<p class="{'big' if EMAIL else 'lede'}">{contact_line()}</p>
<p>Write to us about bugs, ideas, purchases or privacy. We read every message.</p>
<h2>To get an answer faster</h2>
<ul>
  <li>Name the app and the version. You can find the version on the app's store page or in its settings.</li>
  <li>Say which phone you use and which version of Android or iOS it runs.</li>
  <li>For a purchase on Google Play, include the order number, which starts with GPA.</li>
</ul>
<h2>Refunds</h2>
<p>For Android apps, Google Play handles payments and refunds. In the first 48 hours after a purchase you can ask Google for a refund from your <a href="https://play.google.com/store/account/orderhistory">Google Play order history</a>. After that, email us with the order number.</p>
<p>For iPhone and iPad apps, Apple handles refunds. Ask for one at <a href="https://reportaproblem.apple.com/">reportaproblem.apple.com</a>.</p>
<h2>Our apps</h2>
<ul class="cols">{opts}</ul>
</article>
""" + foot())


def notfound():
    return (head("Page not found | GO Apps", "This page does not exist.", "/404.html", "/img/og-home.png")
            + """<article class="wrap prose"><h1>Page not found</h1><p>The page you asked for does not exist. <a href="/">Go to the home page</a> to see all apps.</p></article>
""" + foot())


def contact_line():
    if EMAIL:
        return f'<a href="mailto:{EMAIL}">{EMAIL}</a>'
    return f'Use the developer email shown under "App support" on any of our <a href="{DEV_PAGE}">Google Play listings</a>.'


def track(rel, text):
    """Tag links to our own Play listings, so Play Console shows which page an install came from."""
    page = rel.removesuffix(".html").removesuffix("index").strip("/").replace("/", "-") or "home"
    ref = f"utm_source%3Dgetgoapps.com%26utm_medium%3Dwebsite%26utm_campaign%3D{page}"
    for a in APPS:
        text = text.replace(f'href="{PLAY}{a["pkg"]}"', f'href="{PLAY}{a["pkg"]}&amp;referrer={ref}"')
    return text


def write(rel, text):
    text = track(rel, text)
    text = text.replace('href="/', f'href="{BASE}/').replace('src="/', f'src="{BASE}/').replace('poster="/', f'poster="{BASE}/')
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)


if __name__ == "__main__":
    assert len({a["slug"] for a in APPS}) == len(APPS) and all(shots(a) for a in APPS), "every app needs screenshots"
    write("index.html", home())
    for a in APPS:
        write(f"apps/{a['slug']}/index.html", app_page(a))
    write("privacy/index.html", privacy())
    for a in APPS + POLICY_ONLY:
        write(f"privacy/{a['slug']}/index.html", policy(a))
    write("contact/index.html", contact())
    write("404.html", notfound())
    write("news/index.html", news_index())
    for p in POSTS:
        write(f"news/{p['slug']}/index.html", post_page(p))
    (ROOT / "feed.xml").write_text(feed())
    assert set(UPDATES) == set(HOWTO) == set(BY_SLUG) and set(IOS) <= set(BY_SLUG)
    urls = ["/", "/news/", "/privacy/", "/contact/"] + [f"/apps/{a['slug']}/" for a in APPS] + [f"/privacy/{a['slug']}/" for a in APPS] + [f"/news/{p['slug']}/" for p in POSTS]
    changed = {f"/news/{p['slug']}/": p.get("updated", p["date"]) for p in POSTS}
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{SITE}{u}</loc>{f'<lastmod>{changed[u]}</lastmod>' if u in changed else ''}</url>\n" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print(f"wrote {len(APPS)} app pages")
