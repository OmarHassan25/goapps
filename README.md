# GO Apps website

Static site for the GO Apps developer account on Google Play. Plain HTML and CSS, no JavaScript. Any static host works (GitHub Pages, Netlify, Cloudflare Pages): publish this folder as it is.

## Before going live

Live at https://omarhassan25.github.io/goapps/ (GitHub Pages, from the `main` branch).

When it moves to its own domain, set `BASE = ""` and `SITE` to the new address in `build.py`, and add a `CNAME` file. Set `EMAIL` to show a contact address; while it is `None`, the contact page points people to the developer email on the Play listings.

Then run `python3 build.py` and commit the regenerated pages.

## Editing

The app list, copy and privacy links live in `APPS` in `build.py`. Images are in `img/<app>/`: `icon.webp`, screenshots `s1.webp` to `s6.webp`, and `og.jpg` (the feature graphic, used for link previews). Run `python3 build.py` after any change.
