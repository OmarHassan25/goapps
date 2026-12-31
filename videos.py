"""Makes the short promo video for each app: img/<slug>/promo.mp4 and promo.jpg.

    pip install pillow fonttools brotli   (ffmpeg must be installed too)
    python3 videos.py            all apps
    python3 videos.py latch      one app

Each scene is one of the app's own store screenshots with a caption. There is no sound.
"""
import subprocess, sys, tempfile
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
from build import BY_SLUG, IOS_ONLY, ROOT, SOON

W, H, FPS = 1280, 720, 30
INTRO, SCENE, OUTRO, MOVE = 2.4, 3.1, 2.8, 0.55  # seconds
INK, SOFT = (20, 24, 32), (72, 79, 92)

# slug: [(screenshot, caption)]. Only say what the screenshot shows.
SCENES = {
    "app-lock": [("s1", "Turn on the switch next to an app to lock it"), ("s2", "It asks for your PIN before the app opens"), ("s5", "Keep photos and videos in an encrypted vault"), ("s6", "Get a photo of anyone who enters a wrong PIN")],
    "app-lock-pro": [("s1", "Every App Lock feature, with no ads"), ("s2", "It asks for your PIN before the app opens"), ("s5", "Keep photos and videos in an encrypted vault"), ("s7", "Skip the PIN on Wi-Fi networks you trust")],
    "latch": [("s4", "Block apps on a schedule or a daily limit"), ("s1", "Blocked apps stay blocked until the rule ends"), ("s2", "See the time you saved each day"), ("s5", "Strict mode makes you wait before you can stop it")],
    "hush": [("s1", "See which apps interrupt you most"), ("s3", "Get the rest together, at times you choose"), ("s4", "Set quiet hours for sleep and work"), ("s5", "Write a rule the way you would say it")],
    "resaid": [("s1", "Read a message after it was deleted"), ("s3", "Get an alert when a message is deleted"), ("s5", "Find the deleted messages in one place"), ("s6", "Choose which apps it saves")],
    "widgelia": [("s1", "Put widgets drawn like stamps on your home screen"), ("s4", "Tick off to-dos and habits without opening the app"), ("s5", "Give a photo the shape you like"), ("s7", "Make a widget of your own")],
    "scanuro": [("s1", "Point the camera at a page. It finds the edges."), ("s3", "Copy the printed text, in Arabic or English"), ("s4", "Find a file by a word inside it"), ("s8", "See the folder your PDF is in")],
    "auto-redial": [("s4", "Type a number and start redialing"), ("s2", "It calls again after each busy or missed call"), ("s3", "It stops when someone picks up"), ("s8", "See how every call ended")],
    "wavelauncher": [("s1", "Slide along the letters to reach any app"), ("s2", "Keep your favourites where your thumb rests"), ("s4", "Search apps, contacts and quick sums"), ("s3", "Show favourites as a list or a grid")],
    "toolbox-pro": [("s1", "More than 110 tools in one app"), ("s2", "Test your phone's hardware"), ("s4", "Split a bill and work out the tip"), ("s5", "Use it in light or dark mode")],
    "apk-extractor": [("s1", "Find any app installed on your phone"), ("s2", "Select several and save them together"), ("s4", "See the version, size and permissions"), ("s5", "Use it in light or dark mode")],
    "prayer-times": [("s1", "Today's prayer times for where you are"), ("s2", "Find the direction of the Qibla"), ("s3", "Mark each prayer and see your month"), ("s4", "Count your dhikr with the Tasbih")],
    "stardoku": [("s2", "Place one star in every row, column and region"), ("s3", "Stuck? The lamp shows the next star, and why"), ("s5", "Every level lights a star on your path"), ("s1", "Light up 28 real constellations")],
    "catsdoku": [("s2", "Find a home for every cat"), ("s3", "Boards grow as you play"), ("s4", "Finish without mistakes for three crowns"), ("s6", "Follow the map through 28 worlds")],
    "paper-trick": [("s1", "The host lies. Work out who is honest."), ("s2", "Every answer is on the screen"), ("s3", "Pull, drop, fold and tear the paper"), ("s6", "150 trick puzzles in 7 worlds")],
}
# Where the phone's screen sits in the store screenshot: left, top, right, bottom as fractions.
# A top that differs for one screenshot is in TOPS.
BOX = {
    "app-lock": (.142, .275, .858, 1), "app-lock-pro": (.142, .29, .858, 1), "latch": (.14, .185, .855, .96), "hush": (.175, .22, .825, 1), "resaid": (.138, .243, .862, 1), "widgelia": (.14, .262, .86, 1), "scanuro": (.139, .322, .861, 1),
    "auto-redial": (.155, .2, .845, 1), "wavelauncher": (.228, .265, .772, .925), "toolbox-pro": (.14, .25, .86, 1),
    "apk-extractor": (.155, .23, .845, 1), "prayer-times": (0, 0, 1, 1), "stardoku": (.19, .215, .835, .955), "catsdoku": (0, 0, 1, 1), "paper-trick": (.16, .235, .86, .935),
}
RADIUS = {"resaid": 120, "scanuro": 132}  # for a phone with rounder corners than 66
TOPS = {("latch", "s1"): .14, ("toolbox-pro", "s1"): .2, ("toolbox-pro", "s5"): .2}


def mix(hex_, k):
    c = [int(hex_[i:i + 2], 16) for i in (1, 3, 5)]
    return tuple(round(255 + (v - 255) * k) for v in c)


def ease(x):
    x = min(max(x, 0), 1)
    return 1 - (1 - x) ** 3


def text_layer(lines_of, width, align="left"):
    """[(text, font, fill, line_height)] drawn as one transparent image, wrapped to width."""
    im = Image.new("RGBA", (width, H), (0, 0, 0, 0))
    d, y = ImageDraw.Draw(im), 4
    for text, font, fill, lh in lines_of:
        row = []
        for word in text.split() + [None]:
            if word and d.textlength(" ".join(row + [word]), font=font) <= width:
                row.append(word)
                continue
            s = " ".join(row)
            x = 0 if align == "left" else (width - d.textlength(s, font=font)) / 2
            d.text((x, y), s, font=font, fill=fill)
            y, row = y + lh, [word]
        y += 14
    return im.crop((0, 0, width, y))


def paste(base, layer, x, y, alpha=1.0):
    if alpha <= 0:
        return
    m = layer.getchannel("A")
    base.paste(layer, (round(x), round(y)), m if alpha >= 1 else m.point(lambda v: int(v * alpha)))


def screen(a, name):
    """The phone part of a store screenshot, as a rounded panel. The artwork around the phone is cut off."""
    im = Image.open(ROOT / "img" / a["slug"] / f"{name}.webp").convert("RGB")
    l, t, r, b = BOX[a["slug"]]
    t = TOPS.get((a["slug"], name), t)
    im = im.crop(tuple(round(v) for v in (im.width * l, im.height * t, im.width * r, im.height * b)))
    k = min(620 / im.height, 460 / im.width)
    w, h = round(im.width * k), round(im.height * k)
    im = im.resize((w, h), Image.LANCZOS)
    mask = Image.new("L", (w * 3, h * 3), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, w * 3 - 1, h * 3 - 1), RADIUS.get(a["slug"], 66), fill=255)
    im.putalpha(mask.resize((w, h), Image.LANCZOS))
    return im


def make(slug, font_file):
    a, scenes = BY_SLUG[slug], SCENES[slug]

    def font(size):
        f = ImageFont.truetype(font_file, size)
        f.set_variation_by_axes([96, 700])
        return f

    bg = Image.new("RGB", (W, H), mix(a["accent"], 0.16))
    icon = Image.open(ROOT / "img" / slug / "icon.webp").convert("RGBA").resize((168, 168), Image.LANCZOS)
    corners = Image.new("L", (504, 504), 0)
    ImageDraw.Draw(corners).rounded_rectangle((0, 0, 503, 503), 114, fill=255)
    icon.putalpha(ImageChops.multiply(icon.getchannel("A"), corners.resize((168, 168), Image.LANCZOS)))
    small = icon.resize((56, 56), Image.LANCZOS)
    intro = text_layer([(a["name"], font(88), INK, 96), (a["tagline"], font(34), SOFT, 44)], 900, "center")
    badge = Image.open(ROOT / "img/google-play-badge.png").convert("RGBA")
    badge = badge.crop(badge.getbbox()).resize((300, round(300 * badge.crop(badge.getbbox()).height / badge.crop(badge.getbbox()).width)), Image.LANCZOS)
    end = text_layer([(a["name"], font(72), INK, 82)], 900, "center")
    site = text_layer([("getgoapps.com", font(30), SOFT, 38)], 900, "center")
    caps = [text_layer([(c, font(58), INK, 66)], 500) for _, c in scenes]
    pics = [screen(a, s) for s, _ in scenes]
    name = text_layer([(a["name"], font(30), INK, 38)], 420)
    total = INTRO + SCENE * len(scenes) + OUTRO

    def frame(t):
        im = bg.copy()
        body = total - OUTRO
        if t < INTRO:
            out = ease((t - INTRO + 0.4) / 0.4) if t > INTRO - 0.4 else 0
            paste(im, icon, (W - 168) / 2, 150, 1 - out)
            paste(im, intro, (W - 900) / 2, 350, 1 - out)
        elif t < body:
            i = min(int((t - INTRO) / SCENE), len(scenes) - 1)
            k = t - INTRO - i * SCENE
            p, last = ease(k / MOVE), i == len(scenes) - 1
            fade = 1 - ease((k - SCENE + 0.4) / 0.4) if last else 1
            head = min(p, 1) if i == 0 else fade
            paste(im, small, 90, 84, head)
            paste(im, name, 162, 92, head)
            pic = pics[i]
            x = 1190 - 520 + (520 - pic.width) / 2
            if i and p < 1:
                old = pics[i - 1]
                paste(im, old, 1190 - 520 + (520 - old.width) / 2, (H - old.height) / 2 - H * p)
            paste(im, pic, x, (H - pic.height) / 2 + H * (1 - p), fade)
            paste(im, caps[i], 90, (H - caps[i].height) / 2 + 20, ease((k - 0.2) / 0.4) * fade)
        else:
            p = ease((t - body) / 0.45)
            paste(im, icon, (W - 168) / 2, 110, p)
            paste(im, end, (W - 900) / 2, 300, p)
            paste(im, badge, (W - 300) / 2, 430, p)
            paste(im, site, (W - 900) / 2, 560, p)
        return im

    out = ROOT / "img" / slug
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-threads", "2", "-preset", "slow", "-crf", "24", "-pix_fmt", "yuv420p", "-movflags", "+faststart", str(out / "promo.mp4")], stdin=subprocess.PIPE)
    for n in range(round(total * FPS)):
        ff.stdin.write(frame(n / FPS).tobytes())
    ff.stdin.close()
    assert ff.wait() == 0, slug
    frame(INTRO + SCENE * 0.7).save(out / "promo.jpg", quality=84)
    return f"{slug} {total:.1f}s {(out / 'promo.mp4').stat().st_size // 1024} KB"


if __name__ == "__main__":
    from fontTools.ttLib import TTFont
    assert set(BY_SLUG) - IOS_ONLY - SOON <= set(SCENES) <= set(BY_SLUG)
    with tempfile.TemporaryDirectory() as tmp:
        f = TTFont(ROOT / "fonts/bricolage-latin.woff2")
        f.flavor = None
        f.save(f"{tmp}/font.ttf")
        todo = sys.argv[1:] or list(SCENES)
        with ProcessPoolExecutor(4) as pool:
            for line in pool.map(make, todo, [f"{tmp}/font.ttf"] * len(todo)):
                print(line, flush=True)
