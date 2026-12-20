"""Lead form + tabs test on the local preview servers. Usage: python3 tools/formtest.py"""
import urllib.parse
from playwright.sync_api import sync_playwright
PORT = {"web": 8701, "apps": 8702, "publish": 8703}
with sync_playwright() as pw:
    b = pw.chromium.launch()
    for key, port in PORT.items():
        for path in ("/", "/prices/"):
            p = b.new_page()
            p.route("**/*", lambda r: r.abort() if any(x in r.request.url for x in ("googletagmanager", "facebook")) else r.continue_())
            p.add_init_script("window.__opened=[];window.open=function(u){window.__opened.push(u);return {};};"
                              "window.fbq=function(){(window.__fbq=window.__fbq||[]).push([].slice.call(arguments))};")
            p.goto(f"http://localhost:{port}{path}")
            f = p.locator("[data-lead]")
            # 1) empty submit -> error on brand
            f.locator("button[type=submit]").click()
            err1 = f.locator(".lerr").inner_text()
            f.locator("input[name=brand]").fill("عطور الأمل")
            f.locator("input[name=phone]").fill("٠١٠١٢٣٤٥٦٧٨")
            f.locator("input[name=link]").fill("facebook.com/amal")
            f.locator("button[type=submit]").click()
            opened = p.evaluate("window.__opened")
            fb = p.evaluate("window.__fbq||[]")
            msg = urllib.parse.unquote(opened[0].split("text=", 1)[1]) if opened else "(none)"
            print(f"== {key}{path}  empty-submit error: {err1!r}")
            print(msg)
            print("fbq:", [x for x in fb if x[0] == "track"])
            if key == "publish" and path == "/":
                p.locator("#tb-as").click()
                vis = p.evaluate("[document.getElementById('tp-gp').hidden, document.getElementById('tp-as').hidden]")
                href = urllib.parse.unquote(p.locator("[data-go]").get_attribute("href"))
                print("tabs hidden [gp, as]:", vis, "| go:", href.split("text=")[1])
            p.close()
    b.close()
