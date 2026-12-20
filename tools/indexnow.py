"""Tell Bing and the other IndexNow engines about new or changed URLs of one site.
Usage: python3 tools/indexnow.py <site> / /prices/ ...   (paths on the site)"""
import json, os, subprocess, sys
key_site = sys.argv[1]; HOST = f"{key_site}.ctrlsolutions-eg.com"
key = open(os.path.join(os.path.dirname(__file__), "..", "static", "indexnow.key"), encoding="utf-8").read().strip()
body = {"host": HOST, "key": key, "keyLocation": f"https://{HOST}/{key}.txt", "urlList": [f"https://{HOST}{p}" for p in sys.argv[2:]]}
r = subprocess.run(["curl", "-s", "-m", "30", "-w", "\n%{http_code}", "-X", "POST", "https://api.indexnow.org/indexnow",
                    "-H", "Content-Type: application/json; charset=utf-8", "-d", json.dumps(body)], capture_output=True, text=True)
print(r.stdout.strip() or r.stderr)
