# GO Apps website

Static site for the GO Apps developer account on Google Play. Plain HTML and CSS, with one small script, `js/store.js`. Any static host works (GitHub Pages, Netlify, Cloudflare Pages): publish this folder as it is.

## Before going live

Live at https://getgoapps.com/ (GitHub Pages, from the `main` branch). DNS is at Cloudflare; `CNAME` holds the domain.

`app-ads.txt` must stay at the site root: AdMob reads it from the developer website set in Play Console. `EMAIL` in `build.py` is the contact address shown on the site.

Then run `python3 build.py` and commit the regenerated pages.

## Editing

The app list, copy and privacy links live in `APPS` in `build.py`. Images are in `img/<app>/`: `icon.webp`, screenshots `s1.webp` to `s6.webp`, and `og.jpg` (the feature graphic, used for link previews). Run `python3 build.py` after any change.

## Store links

Card and "Get the app" links point to Google Play. `js/store.js` swaps in the App Store page on iPhone and iPad for apps listed in `IOS` in `build.py`. Without JavaScript the links still open Google Play. On a desktop, app pages show both store badges.

Apps in `IOS_ONLY` are not on Google Play. Their links open the App Store, `ios*.webp` are their main screenshots, and they have no promo video.

`UPDATES` in `build.py` holds each app's "Updated on" date and "What's new" text from Google Play. Copy them again from the listings when an app updates.

## News

Each post is a Markdown file in `posts/`, named `YYYY-MM-DD-slug.md`, with a header like this:

```
title: Post title
date: 2026-12-18
app: auto-redial
tags: release
checked: 2026-12-18
summary: One sentence for the list page and the RSS feed.
---
```

Add `updated: YYYY-MM-DD` when you rewrite a post. The page shows it, and the sitemap passes it to Google. `checked` is for comparison posts: the date the store listings were read. Comparisons use only facts from each app's current public store listing, link their sources, and name other apps in plain text only. Posts support `##` headings, `-` lists, `|` tables, links and bold. `build.py` writes the post pages, the news list and `feed.xml`.

## Font and images

`fonts/bricolage-latin.woff2` is Bricolage Grotesque (SIL Open Font License, see `fonts/OFL.txt`), used for headings. `img/<app>/thumb.webp` is a small copy of each first screenshot, made from `s1.webp`, for the home page strip and the app page header.

## Images in posts

A paragraph made only of image lines becomes a row of screenshots:

```
![Alt text](/img/latch/s1.webp) Caption, with [links](https://example.com) allowed
![Alt text](/img/rivals/appblock-3.webp) AppBlock by MobileSoft, from its [Google Play listing](...)
```

Other apps' screenshots live in `img/rivals/` and are always credited to their developer and linked to their listing. Leave out store images that carry the other app's marketing claims (download counts, ratings, review quotes).

App pages also show `img/<app>/ios*.webp` as an "On iPhone" row (App Store screenshots) and `og.jpg`, the Play feature graphic.

Each app has a background colour in `FIELD` (`build.py`), used for its tile and its page. A new app needs one. The build picks dark or white text for it and stops if neither is readable. `FEATURED` lists the five apps in the fan on the home page.

## Install tracking

`track()` in `build.py` adds a `referrer` tag to every link to our own Google Play listings. The campaign is the page the link is on (`home`, `apps-latch`, `news-…`). Links to other developers' apps and App Store links are not tagged. The site sets no cookies. `js/store.js` also sends each page view and store tap to our own counter, which no page shows. Read the totals with `python3 visits.py` in the sales Worker folder. If what it sends changes, update the privacy page in `build.py`.

## Promo videos and tutorials

- `videos.py` makes `img/<slug>/promo.mp4` and `promo.jpg` from the store screenshots. Captions and crops are at the top of the file. Run it again when an app's screenshots change. The videos have no sound.
- `howto.py` has the "How to use it" steps for each app. Labels in bold must match the app, so check them against its strings when the app changes.

## app-ads.txt

`app-ads.txt` combines the files the apps used before (`admob-app-id-8092602631.web.app` and `p1fd8eeb3.app-ads-txt.com`). AdMob reads it from the website set in each app's Play listing. Add new ad partners here.

## Privacy policies

The text of each app's policy is in `policies/<slug>.html` and is served at `/privacy/<slug>/`. Google Play and the App Store link there, so never rename or remove a page. When an app changes its SDKs or permissions, update its policy and its date.
