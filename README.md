# GO Apps website

Static site for the GO Apps developer account on Google Play. Plain HTML and CSS, no JavaScript. Any static host works (GitHub Pages, Netlify, Cloudflare Pages): publish this folder as it is.

## Before going live

Two placeholders in `build.py` need real values:

- `SITE`: the final address, used in canonical links, Open Graph tags, `sitemap.xml` and `robots.txt`.
- `EMAIL`: the contact address shown on the contact and privacy pages.

Then run `python3 build.py` and commit the regenerated pages.

## Editing

The app list, copy and privacy links live in `APPS` in `build.py`. Images are in `img/<app>/`: `icon.webp`, screenshots `s1.webp` to `s6.webp`, and `og.jpg` (the feature graphic, used for link previews). Run `python3 build.py` after any change.
