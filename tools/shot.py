"""Full-page screenshots of the local preview servers. Usage: python3 tools/shot.py <site> <path> [mobile]"""
import sys
from playwright.sync_api import sync_playwright
PORT = {"web": 8701, "apps": 8702, "publish": 8703}
key, path = sys.argv[1], sys.argv[2]; mobile = "mobile" in sys.argv
w, h = (390, 844) if mobile else (1366, 900)
with sync_playwright() as pw:
    b = pw.chromium.launch()
    ctx = b.new_context(viewport={"width": w, "height": h}, device_scale_factor=1, is_mobile=mobile, has_touch=mobile)
    p = ctx.new_page()
    p.route("**/*", lambda r: r.abort() if any(x in r.request.url for x in ("googletagmanager", "facebook")) else r.continue_())
    p.goto(f"http://localhost:{PORT[key]}{path}", wait_until="networkidle")
    p.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')")
    p.evaluate("document.fonts.ready")
    full = p.evaluate("document.documentElement.scrollHeight")
    p.set_viewport_size({"width": w, "height": min(full, 16000)})
    p.wait_for_timeout(1800)
    out = f"/tmp/shot-{key}{path.replace('/', '_')}{'-m' if mobile else ''}.png"
    p.screenshot(path=out, full_page=True)
    print(out, full)
    b.close()
