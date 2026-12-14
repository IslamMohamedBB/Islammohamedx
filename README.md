# e3lan.ctrlsolutions-eg.com — source

Static site generator (Python 3 + Jinja2 + Pillow). `python3 build.py` → `dist/`.
- content.py: all page copy, packages (all-inclusive, fee = 20% of ad spend), FAQs, SEO titles.
- templates/: base/home/page/404 + parts (packages, faq, lead form).
- static/: site.css, site.js (receipt tabs, lead form → WhatsApp, GA4 + Meta pixel 3745542455604817 events), htaccess.
Deploy: upload dist/ to Hostinger public_html/e3lan/ of ctrlsolutions-eg.com (account u271342724), e.g. Hostinger connector hosting_files_generate-upload-url + TUS curl per file (path e3lan/<file>, override=true).
