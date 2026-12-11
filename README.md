# headshotmaker.app

Website for **Headshot Maker: AI Photo** (iOS, [App Store id6747951612](https://apps.apple.com/app/id6747951612)).
GitHub Pages, custom domain in `CNAME`; pushing to `main` publishes.

```bash
python3 build.py          # regenerate all pages, sitemap.xml, robots.txt, manifest.json
python3 build.py --ping   # after deploy: submit all URLs to IndexNow
```

- 4 languages: English (`/`), German (`/de/`), Spanish (`/es/`), French (`/fr/`)
- 22 pages per language (`content/pages_<lang>.py`): 11 uses (LinkedIn, CV, team…), 4 backgrounds, 7 guides
- Free browser tools: headshot cropper (`/headshot-cropper/`) and headshot checklist (`/headshot-checklist/`), `assets/tools.js`; nothing is uploaded
- Images are the app's real App Store screenshots and crops of the same real before/after example
- `privacy-policy.html`, `terms-of-use.html` (+ legacy `term-of-use.html`) are hand-written and not generated
- `sw.js` only unregisters the old caching service worker
- Ratings are shown only once there are at least 10 (`MIN_RATINGS`)
