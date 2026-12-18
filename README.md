# e3lan.ctrlsolutions-eg.com — source

Static site generator (Python 3 + Jinja2 + Pillow). `python3 build.py` → `dist/`.
- content.py: all page copy, packages (all-inclusive, fee = 20% of ad spend), FAQs, SEO titles, official sources (SRC).
- templates/: base/home/page/404 + parts (packages, faq, lead form, logos strip).
- static/: site.css, site.js (receipt tabs, lead form → WhatsApp, GA4 + Meta pixel 3745542455604817 events), htaccess, IndexNow key.
- lastmod.json: date of the last real content change per page, written by build.py and used in the sitemap. Commit it with every change.
- build_og/: share images, one per page (og-<slug>.jpg), made by `python3 tools/og.py [slug ...]`. Images are cached for a year: a changed image needs a new file name.
- tools/: check.py (links, JSON-LD, H1, titles), deploy.py (TUS upload of changed files), formtest.js (lead form, tracking, calculators, picture tool, copy buttons), og.py, sheet.py (sizes cheat sheet, JPG and PDF), indexnow.py, suggest.py (Google autocomplete).
- Page options in content.py: `goal` (lead form default), `article` (guide: Article markup + update date), `packages_first`, `ghost` (second hero button), `wide`. Helpers: tpl() ready ad text with a copy button, breakeven() orders calculator, offer_calc() discount calculator (restaurants by default; PIECE words for shops), cod_calc() cash-on-delivery profit (selling online), resizer() picture-size tool and safe_area() drawing (sizes), src() official source link. build.py wraps sizes like «1080 × 1350» so Arabic text does not flip them.

Daily flow: build the current source and keep a copy of `dist/` → edit → `python3 build.py` → `python3 tools/check.py dist` → commit and push → deploy → `python3 tools/indexnow.py <changed paths>`.
Deploy: Hostinger connector hosting_files_generate-upload-url (username u271342724, domain ctrlsolutions-eg.com), save {url, auth_key, rest_auth_key} in a temp file outside the repo, then `python3 tools/deploy.py dist <previous dist> <that file>`. It writes only under public_html/e3lan/.
