"""Upload individual files to public_html of ctrlsolutions-eg.com with Hostinger's TUS endpoint.
Usage: python3 upload.py <creds.json> <local_root> <relative paths...>"""
import json, os, subprocess, sys, time, urllib.parse
creds, root, paths = sys.argv[1], sys.argv[2], sys.argv[3:]
c = json.load(open(creds)); url = c["url"].rstrip("/")
H = ["-H", f"X-Auth: {c['auth_key']}", "-H", f"X-Auth-Rest: {c['rest_auth_key']}", "-H", "Tus-Resumable: 1.0.0"]
bad = []
for p in paths:
    fp = os.path.join(root, p); size = os.path.getsize(fp)
    dst = f"{url}/{urllib.parse.quote(p)}?override=true"
    ok = False
    for attempt in range(3):
        a = subprocess.run(["curl", "-s", "-m", "60", "-o", "/dev/null", "-w", "%{http_code}", "-X", "POST", dst, *H,
                            "-H", f"Upload-Length: {size}", "-H", "Upload-Offset: 0"], capture_output=True, text=True).stdout
        b = subprocess.run(["curl", "-s", "-m", "120", "-o", "/dev/null", "-D", "-", "-w", "%{http_code}", "-X", "PATCH", dst, *H,
                            "-H", "Content-Type: application/offset+octet-stream", "-H", "Upload-Offset: 0",
                            "--data-binary", "@" + fp], capture_output=True, text=True).stdout
        off = [l.split(":", 1)[1].strip() for l in b.splitlines() if l.lower().startswith("upload-offset")]
        if a == "201" and b.strip().endswith("204") and off and off[-1] == str(size):
            ok = True; break
        print("retry", p, a, b[-120:].replace("\n", " ")); time.sleep(2)
    print("OK " if ok else "BAD", p, size)
    if not ok: bad.append(p)
sys.exit(1 if bad else 0)
