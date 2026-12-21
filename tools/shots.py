#!/usr/bin/env python3
"""Screenshots of the built site at phone and desktop widths, for Claude to look at (stdlib only).

    python3 tools/shots.py                 # every section of / and /en/ at 390px and 1280px
    python3 tools/shots.py graduan ask     # only these section ids

Builds the site, serves dist/ on a local port, and uses headless Chrome/Chromium to take one
viewport-sized screenshot per section. Each page is loaded inside an exact-size frame (390px for
phones, since headless Chrome won't make a window that narrow) and scrolled to the section by script.
If no browser is installed it prints a note and exits 0, so it never blocks the flow.
Set CHROME=/path/to/chrome to choose a browser.
"""
import functools
import http.server
import os
import re
import shutil
import socketserver
import subprocess
import sys
import tempfile
import threading
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build  # noqa: E402

SIZES = {"phone": (390, 844), "desktop": (1280, 800)}
CANDIDATES = [
    os.environ.get("CHROME", ""),
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Chromium.app/Contents/MacOS/Chromium",
]


WRAPPER = """<!doctype html><html><body style="margin:0;background:#9a9a9a">
<iframe id="f" src="{src}" style="border:0;display:block;width:{w}px;height:{h}px"></iframe>
<script>
f.onload = () => {{
  const win = f.contentWindow, doc = f.contentDocument, el = doc.getElementById("{sid}");
  doc.documentElement.style.scrollBehavior = "auto";
  if (el && "{sid}" !== "top") win.scrollTo(0, el.getBoundingClientRect().top + win.scrollY - 70);
}};
</script></body></html>"""


def find_browser():
    for c in CANDIDATES:
        if c and (shutil.which(c) or os.path.isfile(c)):
            return shutil.which(c) or c
    return None


def main():
    browser = find_browser()
    if not browser:
        print("No Chrome/Chromium found: skipped screenshots. Check the preview link on a phone and a computer instead.")
        return 0
    out_root = tempfile.mkdtemp(prefix="shots-")
    dist = os.path.join(out_root, "dist")
    build.build(out_dir=dist, quiet=True)
    with open(os.path.join(dist, "index.html"), encoding="utf-8") as f:
        ids = ["top"] + re.findall(r'<section[^>]*\sid="([^"]+)"', f.read())
    wanted = [a for a in sys.argv[1:] if not a.startswith("-")]
    if wanted:
        ids = [i for i in ids if i in wanted] or wanted

    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):   # keep output short (it's read by Claude)
            pass
    handler = functools.partial(Quiet, directory=dist)
    with socketserver.TCPServer(("127.0.0.1", 0), handler) as httpd:
        port = httpd.server_address[1]
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
        shots = []
        for lang, base in (("ms", "/"), ("en", "/en/")):
            for size, (w, h) in SIZES.items():
                for sid in ids:
                    png = os.path.join(out_root, f"{lang}-{size}-{sid}.png")
                    frame = f"__shot-{lang}-{size}-{sid}.html"
                    with open(os.path.join(dist, frame), "w", encoding="utf-8") as fh:
                        fh.write(WRAPPER.format(src=base, w=w, h=h, sid=sid))
                    url = f"http://127.0.0.1:{port}/{frame}"
                    profile = tempfile.mkdtemp(prefix="chrome-")
                    cmd = [browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-first-run",
                           f"--user-data-dir={profile}", f"--window-size={max(w, 500)},{h}", "--force-device-scale-factor=1",
                           "--virtual-time-budget=4000", f"--screenshot={png}", url]
                    try:
                        subprocess.run(cmd, capture_output=True, timeout=60)
                    finally:
                        shutil.rmtree(profile, ignore_errors=True)
                    if os.path.exists(png):
                        shots.append(png)
        httpd.shutdown()
    time.sleep(0.2)
    print(f"{len(shots)} screenshot(s) in {out_root}:")
    print("\n".join(shots))
    return 0


if __name__ == "__main__":
    sys.exit(main())
