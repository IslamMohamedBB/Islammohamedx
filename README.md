# CTRL Solutions service sites — source

Three sites from one generator (Python 3 + Jinja2 + Pillow), all on Hostinger account u271342724 under ctrlsolutions-eg.com:

| site | folder (public_html/…) | offer | Meta pixel |
|---|---|---|---|
| https://web.ctrlsolutions-eg.com | web | websites and stores from 15,000 EGP, domain + hosting for one year included, dashboard, COD + online payment, pixel, support after delivery | 1924731358897520 |
| https://apps.ctrlsolutions-eg.com | apps | Android + iPhone apps from 20,000 EGP, published on Google Play and the App Store under the CTRL Solutions developer account | 1869745044048210 |
| https://publish.ctrlsolutions-eg.com | publish | publishing apps on Google Play / App Store from 3,000 EGP under the CTRL Solutions developer account | 997547036482467 |

GA4 G-E9BB37T159 on all. Contact is WhatsApp only (wa.me/islammohamedx), lead form → ready WhatsApp message.

- `common.py`: shared content (brands, portfolio shots, the 3 Play apps, official sources `SRC` + `src()` link helper, the family links).
- `sites/<site>.py`: everything a site says: nav, footer, form fields, what the price includes, steps, FAQs, pages (`PAGES`), related links (`REL`). Page options: `article` (guide: Article markup + update date), `offer` (Service offer in JSON-LD), `wide`, `no_trust`, `goal` (form preset).
- `templates/`: base, page, 404, `home_<site>.html` (each home has its own hero: browser with a store / real app screens / release tracker), `parts.html` (macros).
- `static/`: site.css, site.js (lead form, tabs, tracking), htaccess.tpl, indexnow.key.
- `build_og/`: share images `og-<site>[-<slug>].jpg`, made by `python3 tools/og.py <site> [slug ...]`. Cached a year on the sites: a changed image needs a new file name.
- `verify/<site>/`: Search Console verification file (googlef8106a62f25c1a73.html, account ctrlsolutions.eg@gmail.com). Never delete it.
- `state/<site>.json`: date of the last real content change per page (sitemap lastmod). Commit it with every change.

Flow: `python3 build.py all` → `python3 tools/check.py <site>` → keep a copy of the previous `dist/<site>` → deploy → `python3 tools/indexnow.py <site> <changed paths>`.
Deploy: Hostinger connector hosting_files_generate-upload-url (username u271342724, domain ctrlsolutions-eg.com), save {url, auth_key, rest_auth_key} in a temp file outside the repo, then `python3 tools/deploy.py <site> <previous dist/<site> or -> <that file>`. It writes only under public_html/<site>/.
Facts on the sites come from official pages (Google Play help 14151465, 6112435, 9006925; Apple enroll page, renewal help, review guidelines 4.2). No invented numbers, results or guarantees.
