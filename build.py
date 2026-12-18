#!/usr/bin/env python3
"""Writes the static pages from the app list below. The output is committed,
so hosting needs no build step. Run `python3 build.py` after editing the data."""
from html import escape
from pathlib import Path
import json

BASE = "/goapps"  # path the site is served under; "" once it moves to its own domain
SITE = "https://omarhassan25.github.io" + BASE
EMAIL = None  # contact address to show; None points people to the Play listings instead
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
         price="Free with ads. Premium is a one-time purchase that removes ads and unlocks every feature.",
         privacy="https://sites.google.com/view/applock-privacy/home"),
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
         price="Paid app. No ads and no in-app purchases.",
         privacy="https://sites.google.com/view/applock-privacy/home"),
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
         price="Free for up to 3 blocked apps. Latch Pro adds unlimited rules, time limits and feed blocking.",
         privacy="https://omarhassan25.github.io/latch-privacy"),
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
         price="Free, with no ads. Hush Pro is a one-time purchase for custom rules and more digests.",
         privacy="https://omarhassan25.github.io/hush-site/privacy.html"),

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
         privacy="https://doc-hosting.flycricket.io/auto-dialer/cb00f28a-5f9c-4138-ada8-4b3fa6ced058/privacy",
         local_shots=True),
    dict(slug="directchat", name="DirectChat", full="DirectChat - Quick Message", pkg="com.goapps.directchat",
         group="tools", accent="#7b2ff0",
         tagline="Message a phone number without saving it to your contacts first.",
         about="Type a number and DirectChat opens a chat with it. Numbers you only needed once stay out of your contact list.",
         features=["Start a chat from a typed number",
                   "Favorites for numbers you message often",
                   "Write a message now and schedule it for later",
                   "A list of numbers you messaged recently",
                   "A small app that asks for few permissions"],
         price="Free with ads.",
         privacy="https://direct-chat-e486a.web.app/privacy-policy.html"),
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
         price="Free, with no ads. WaveLauncher Pro is an optional subscription with a 7-day free trial.",
         privacy="https://wave-launcher-4bee4.web.app/privacy"),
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
         price="Free with ads. Pro is a one-time purchase, not a subscription.",
         privacy="https://doc-hosting.flycricket.io/toolbox-pro/1f6b06d0-cb85-4b57-a3af-0bcf8d9056ce/privacy"),
    dict(slug="apk-extractor", name="APK Extractor", full="APK Extractor", pkg="com.usefulapps.apkextractor",
         group="tools", accent="#2f6fd6",
         tagline="Save any installed app as an APK to back it up, share it or reinstall it later.",
         about="APK Extractor copies the APK of any app on your phone to a folder you choose. Split apps from Google Play are saved as one .apks file with every part included. It needs no root.",
         features=["Back up user and system apps to your phone or SD card",
                   "Share apps through any app; they are zipped so chat apps accept them",
                   "See each app's version, size, target SDK, install date and permissions",
                   "Search, filter and sort your apps",
                   "Pro: back up many apps at once, auto-backup on install or update, and version history"],
         price="Free with ads. Pro is a one-time purchase.",
         privacy="https://doc-hosting.flycricket.io/apk-extractor/8723cb37-d971-4255-9f7c-6ae179ebf8fd/privacy"),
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
         price="Free, with in-app purchases.",
         privacy="https://pages.flycricket.io/islamic-prayer-times/privacy.html"),

    dict(slug="stardoku", name="Stardoku", full="Stardoku: Star Logic Puzzle", pkg="app.kawkaba",
         group="games", accent="#5a2fc0",
         tagline="A star logic puzzle. Solve 336 levels to light up 28 real constellations.",
         about="Place one star in every row, column and coloured region, and keep stars from touching, even at a corner. Each board has exactly one solution that you can reach without guessing.",
         features=["336 levels across 28 constellations, twelve levels each",
                   "Each solved level lights a star on a map drawn from real star positions",
                   "Black holes, number clues and two-star boards in later levels",
                   "A daily puzzle that is the same for every player",
                   "Plays offline with no account"],
         price="Free with ads.",
         privacy="https://omarhassan25.github.io/kawkaba-privacy/"),
    dict(slug="catsdoku", name="Catsdoku", full="Catsdoku: Cat Logic Puzzle", pkg="com.goapps.catsdoku",
         group="games", accent="#f08a5d",
         tagline="Find a home for every cat. A logic puzzle for children and families.",
         about="Put one cat in every row, column and colour, and never two cats side by side. Every board has one answer, and a hint fish explains the next move in a short sentence.",
         features=["336 levels across 28 worlds",
                   "Puddles, number clues and two-cat gardens in later levels",
                   "Hints that place the next cat and say why",
                   "A new daily puzzle every day",
                   "Plays in English and Arabic, offline, with no sign-in"],
         price="Free with child-friendly, non-personalised ads. One purchase removes the ads between levels.",
         privacy="https://omarhassan25.github.io/catsdoku-privacy/"),
    dict(slug="paper-trick", name="Paper Trick", full="Paper Trick", pkg="com.goapps.papertrick",
         group="games", accent="#c0392b",
         tagline="A paper theatre where the host lies. Outsmart him in 150 trick puzzles.",
         about="Crease, the host, gives you an instruction for every trick. Sometimes he means it. You fold, peel, tear, tilt the phone or do nothing at all, and the answer is always on the screen.",
         features=["150 hand-made trick puzzles across 7 worlds",
                   "Paper you can fold, peel and tear",
                   "Three hints per level, from a nudge to the full answer",
                   "No pixel hunting and no luck",
                   "Works offline once installed"],
         price="Free with ads. Hints can also be earned by watching an ad you choose.",
         privacy="https://omarhassan25.github.io/papertrick-privacy/"),
]
BY_SLUG = {a["slug"]: a for a in APPS}


def shots(a):
    d = ROOT / "img" / a["slug"]
    return sorted(p.name for p in d.glob("s*.webp"))


def head(title, desc, path, og_image, extra=""):
    url = SITE + path
    return f"""<!doctype html>
<html lang="en">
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
<meta name="theme-color" content="#f6f5f1">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/css/site.css">
{extra}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="/" aria-label="GO Apps home"><span class="mark" aria-hidden="true">GO</span> Apps</a>
    <nav aria-label="Main">
      <a href="/#apps">Apps</a>
      <a href="/privacy/">Privacy</a>
      <a href="/contact/">Contact</a>
    </nav>
  </div>
</header>
<main id="main">
"""


def foot():
    return f"""</main>
<footer class="foot">
  <div class="wrap foot-in">
    <p><strong>GO Apps</strong> publishes Android apps on <a href="{DEV_PAGE}">Google Play</a>.</p>
    <nav aria-label="Footer">
      <a href="/#apps">Apps</a>
      <a href="/privacy/">Privacy policy</a>
      <a href="/contact/">Contact</a>
    </nav>
    <p class="fine">&copy; {YEAR} GO Apps. Google Play and the Google Play logo are trademarks of Google LLC.</p>
  </div>
</footer>
</body>
</html>
"""


def badge(a, cls=""):
    return (f'<a class="badge {cls}" href="{PLAY}{a["pkg"]}">'
            f'<img src="/img/google-play-badge.png" width="646" height="250" alt="Get {escape(a["name"])} on Google Play"></a>')


def card(a):
    return f"""<li class="card" style="--accent:{a['accent']}">
  <img class="icon" src="/img/{a['slug']}/icon.webp" width="64" height="64" alt="" loading="lazy">
  <div>
    <h3><a href="/apps/{a['slug']}/">{escape(a['name'])}</a></h3>
    <p>{escape(a['tagline'])}</p>
    <a class="play" href="{PLAY}{a['pkg']}">Google Play<span class="sr"> page for {escape(a['name'])}</span></a>
  </div>
</li>"""


def home():
    icons = "".join(
        f'<a href="/apps/{a["slug"]}/" style="--accent:{a["accent"]}"><img src="/img/{a["slug"]}/icon.webp" width="96" height="96" alt="{escape(a["name"])}"></a>'
        for a in APPS)
    sections = ""
    for key, title, blurb in GROUPS:
        items = "\n".join(card(a) for a in APPS if a["group"] == key)
        sections += f"""<section class="group" aria-labelledby="g-{key}">
  <div class="group-head"><h2 id="g-{key}">{title}</h2><p>{blurb}</p></div>
  <ul class="cards">
{items}
  </ul>
</section>
"""
    ld = {"@context": "https://schema.org", "@type": "Organization", "name": "GO Apps", "url": SITE + "/",
          "sameAs": [DEV_PAGE]}
    desc = f"GO Apps publishes {len(APPS)} Android apps on Google Play: app lockers, focus and notification tools, a redialer, a launcher, utilities and logic puzzles."
    return (head("GO Apps: Android apps for privacy, focus, everyday tasks and puzzles", desc, "/", "/img/og-home.png",
                 f'<script type="application/ld+json">{json.dumps(ld)}</script>\n')
            + f"""<section class="hero">
  <div class="wrap hero-in">
    <div class="hero-text">
      <h1>Android apps that lock, block, redial and solve.</h1>
      <p class="lede">GO Apps publishes {len(APPS)} apps on Google Play. Most work offline, need no account and keep what you do on your phone.</p>
      <p class="hero-links"><a class="btn" href="#apps">See all apps</a> <a class="link" href="{DEV_PAGE}">GO Apps on Google Play</a></p>
    </div>
    <div class="shelf" aria-label="App icons">{icons}</div>
  </div>
</section>
<div class="wrap" id="apps">
{sections}</div>
""" + foot())


def app_page(a):
    imgs = "".join(
        f'<li><img src="/img/{a["slug"]}/{s}" alt="{escape(a["name"])} screenshot {i} of {len(shots(a))}" loading="lazy" height="960"></li>'
        for i, s in enumerate(shots(a), 1))
    feats = "".join(f"<li>{escape(f)}</li>" for f in a["features"])
    group = next(g for g in GROUPS if g[0] == a["group"])
    more = [b for b in APPS if b["group"] == a["group"] and b is not a][:3]
    ld = {"@context": "https://schema.org", "@type": "MobileApplication", "name": a["full"],
          "operatingSystem": "Android", "applicationCategory": "GameApplication" if a["group"] == "games" else "UtilitiesApplication",
          "description": a["tagline"], "url": SITE + f"/apps/{a['slug']}/", "installUrl": PLAY + a["pkg"],
          "image": SITE + f"/img/{a['slug']}/icon.webp", "publisher": {"@type": "Organization", "name": "GO Apps"}}
    title = f"{a['full']} for Android | GO Apps"
    return (head(title, a["tagline"], f"/apps/{a['slug']}/", f"/img/{a['slug']}/og.jpg",
                 f'<script type="application/ld+json">{json.dumps(ld)}</script>\n')
            + f"""<section class="app-hero" style="--accent:{a['accent']}">
  <div class="wrap app-hero-in">
    <img class="app-icon" src="/img/{a['slug']}/icon.webp" width="128" height="128" alt="">
    <div>
      <p class="crumb"><a href="/#g-{a['group']}">{group[1]}</a></p>
      <h1>{escape(a['full'])}</h1>
      <p class="lede">{escape(a['tagline'])}</p>
      {badge(a)}
    </div>
  </div>
</section>
<section class="shots" aria-label="Screenshots">
  <ul class="wrap shot-row" tabindex="0">{imgs}</ul>
</section>
<div class="wrap app-body">
  <section class="about">
    <h2>What it does</h2>
    <p>{escape(a['about'])}</p>
    <ul class="ticks">{feats}</ul>
  </section>
  <aside class="facts" aria-label="Details">
    <dl>
      <dt>Price</dt><dd>{escape(a['price'])}</dd>
      <dt>Platform</dt><dd>Android, from Google Play</dd>
      <dt>Package</dt><dd><code>{a['pkg']}</code></dd>
      <dt>Privacy</dt><dd><a href="{a['privacy']}">{escape(a['name'])} privacy policy</a></dd>
    </dl>
  </aside>
</div>
<section class="wrap more" aria-labelledby="more">
  <h2 id="more">More {group[1].lower()}</h2>
  <ul class="cards">
{chr(10).join(card(b) for b in more)}
  </ul>
</section>
""" + foot())


def privacy():
    rows = "".join(
        f'<tr><th scope="row"><a href="/apps/{a["slug"]}/">{escape(a["name"])}</a></th><td><a href="{a["privacy"]}">Read the policy<span class="sr"> for {escape(a["name"])}</span></a></td></tr>'
        for a in APPS)
    return (head("Privacy policy | GO Apps", "How GO Apps and this website handle your data, with links to the privacy policy of each app.", "/privacy/", "/img/og-home.png")
            + f"""<article class="wrap prose">
<h1>Privacy policy</h1>
<p class="meta">Last updated 18 December 2026</p>

<h2>This website</h2>
<p>This website has no cookies, no analytics, no ads and no forms. It does not ask for or store any personal information. The company that hosts it may keep standard server logs, such as IP addresses and the pages requested, to run and protect the service.</p>
<p>Links to Google Play take you to Google's site, where <a href="https://policies.google.com/privacy">Google's privacy policy</a> applies.</p>

<h2>Our apps</h2>
<p>Each app has its own privacy policy, because each one asks for different permissions and some show ads. The policy for an app is also linked from its Google Play listing. In short:</p>
<ul>
  <li>We do not sell personal data.</li>
  <li>Apps that show ads use Google AdMob, which may collect your device's advertising ID. Each app's policy lists what it collects.</li>
  <li>Purchases go through Google Play. We never see your card details.</li>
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


def contact():
    opts = "".join(f'<li><a href="/apps/{a["slug"]}/">{escape(a["name"])}</a></li>' for a in APPS)
    return (head("Contact | GO Apps", "Email GO Apps about any of our Android apps: support, bugs, refunds, press or privacy questions.", "/contact/", "/img/og-home.png")
            + f"""<article class="wrap prose">
<h1>Contact</h1>
<p class="{'big' if EMAIL else 'lede'}">{contact_line()}</p>
<p>Write to us about bugs, ideas, purchases or privacy. We read every message.</p>
<h2>To get an answer faster</h2>
<ul>
  <li>Name the app and the version. You find the version on the app's Google Play page or in its settings.</li>
  <li>Say which phone you use and which Android version it runs.</li>
  <li>For a purchase, include the Google Play order number, which starts with GPA.</li>
</ul>
<h2>Refunds</h2>
<p>Google Play handles payments and refunds. In the first 48 hours after a purchase you can ask Google for a refund from your <a href="https://play.google.com/store/account/orderhistory">Google Play order history</a>. After that, email us with the order number.</p>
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


def write(rel, text):
    text = text.replace('href="/', f'href="{BASE}/').replace('src="/', f'src="{BASE}/')
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)


if __name__ == "__main__":
    assert len({a["slug"] for a in APPS}) == len(APPS) and all(shots(a) for a in APPS), "every app needs screenshots"
    write("index.html", home())
    for a in APPS:
        write(f"apps/{a['slug']}/index.html", app_page(a))
    write("privacy/index.html", privacy())
    write("contact/index.html", contact())
    write("404.html", notfound())
    urls = ["/", "/privacy/", "/contact/"] + [f"/apps/{a['slug']}/" for a in APPS]
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
    print(f"wrote {len(APPS)} app pages")
