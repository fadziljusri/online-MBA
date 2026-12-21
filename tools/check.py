#!/usr/bin/env python3
"""Quality gate for the website. Run before every pull request:

    python3 tools/check.py

1. Builds the site (tools/build.py) into a temporary folder.
2. Checks the SOURCE (site/**/index.html): HTML structure, EN/BM pairs, files exist,
   enquiry form intact.
3. Checks every BUILT page (/ and /en/): title, description, one <h1>, canonical/hreflang,
   social tags, structured data, no leftover other-language text, price consistency.
4. Performance budget: image sizes, first-load weight, no third-party scripts.
   JavaScript syntax check (when Node.js is available).
5. Writing: banned "AI-sounding" phrases and em dashes (warnings).

ERROR = must fix before the PR. WARNING = tell the owner in plain words.
Exit code 1 if there are errors.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from html.parser import HTMLParser
from urllib.parse import urlparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build  # noqa: E402

ROOT = build.ROOT
SRC = build.SRC
BANNED = os.path.join(ROOT, ".claude", "skills", "brand-guidelines", "banned-phrases.txt")

VOID = build.VOID
AUTO_CLOSE = {"p", "li", "dt", "dd", "option"}
SVG_SELF = {"use", "path", "symbol"}
REF_ATTRS = ("src", "href", "poster")
IMG_EXT = (".jpg", ".jpeg", ".png", ".webp", ".avif", ".gif", ".svg")

# Budgets
TITLE_RANGE = (30, 65)
DESC_RANGE = (70, 160)
PHOTO_KB = 150          # warn above this for photos (jpg/webp)
ANY_IMAGE_KB = 300      # warn above this for any image
FIRST_LOAD_KB = 500     # html + css + fonts + non-lazy images

errors, warnings = [], []


def err(where, msg):
    errors.append(f"{where}: {msg}")


def warn(where, msg):
    warnings.append(f"{where}: {msg}")


# ---------------------------------------------------------------- source checks
class SourceChecker(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.root, self.groups = [], [], []
        self.ids, self.refs = {}, []
        self.netlify_form = self.form_name = self.has_form = False
        self.problems = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        line = self.getpos()[0]
        if "id" in a:
            if a["id"] in self.ids:
                self.problems.append((line, f"id '{a['id']}' is used twice (also line {self.ids[a['id']]})"))
            self.ids.setdefault(a["id"], line)
        for k in REF_ATTRS:
            if a.get(k):
                self.refs.append((line, tag, k, a[k], a))
        if tag == "form":
            self.has_form = True
            self.netlify_form = self.netlify_form or a.get("data-netlify") == "true"
        if tag == "input" and a.get("name") == "form-name":
            self.form_name = True
        lang = a.get("lang") if tag not in ("html", "title", "meta", "script") and a.get("lang") in build.LANGS else None
        (self.stack[-1][2] if self.stack else self.root).append((lang, line, "data-one-lang" in a))
        if tag not in VOID:
            self.stack.append([tag, line, []])

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID and self.stack and self.stack[-1][0] == tag:
            self.groups.append(self.stack.pop()[2])

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                for t, ln, _ in self.stack[i + 1:]:
                    if t not in AUTO_CLOSE and t not in SVG_SELF:
                        self.problems.append((ln, f"<{t}> is never closed"))
                self.groups.extend(k for _, _, k in self.stack[i:])
                del self.stack[i:]
                return
        self.problems.append((self.getpos()[0], f"</{tag}> has no matching opening tag"))

    def finish(self):
        for t, ln, kids in self.stack:
            if t not in ("html", "head", "body"):
                self.problems.append((ln, f"<{t}> is never closed"))
            self.groups.append(kids)
        self.groups.append(self.root)


def check_source(path):
    where = os.path.relpath(path, ROOT)
    c = SourceChecker()
    with open(path, encoding="utf-8") as f:
        text = f.read()
    c.feed(text)
    c.close()
    c.finish()
    for line, msg in c.problems:
        err(f"{where} line {line}", msg)

    # head: one title + description per language
    for lang in build.LANGS:
        if not re.search(rf'<title lang="{lang}">', text):
            err(where, f'missing <title lang="{lang}">')
        if not re.search(rf'<meta lang="{lang}" name="description"', text):
            err(where, f'missing <meta lang="{lang}" name="description">')

    # every lang="en" element sits right next to its lang="ms" twin
    for kids in c.groups:
        for i, (lang, line, one) in enumerate(kids):
            if lang is None or one:
                continue
            other = "ms" if lang == "en" else "en"
            near = {kids[j][0] for j in (i - 1, i + 1) if 0 <= j < len(kids)}
            if other not in near:
                err(f"{where} line {line}", f'lang="{lang}" text has no lang="{other}" version next to it')

    # files exist; assets use root-absolute paths (so they work on /en/ too)
    for line, tag, attr, val, a in c.refs:
        if val.startswith(("#", "mailto:", "tel:", "data:")) or urlparse(val).scheme or val.startswith("//"):
            if val.startswith("#") and len(val) > 1 and val[1:] not in c.ids:
                err(f"{where} line {line}", f"link to {val} but nothing has id=\"{val[1:]}\"")
            continue
        if "data-switch" in a:
            continue
        if not val.startswith("/"):
            err(f"{where} line {line}", f'{attr}="{val}" must start with "/" (e.g. "/{val}") so it also works on the English page')
            continue
        p = urlparse(val).path
        target = os.path.join(SRC, p.lstrip("/"))
        if p.endswith("/"):
            target = os.path.join(target, "index.html")
        if not os.path.exists(target):
            err(f"{where} line {line}", f'{attr}="{val}" points to a file that does not exist in site/')
        if tag == "img" and not (a.get("width") and a.get("height")):
            warn(f"{where} line {line}", f"image {val} has no width/height (causes layout jumps)")

    if c.has_form and not (c.netlify_form and c.form_name):
        err(where, 'the enquiry form lost data-netlify="true" or its hidden form-name input: Netlify would stop saving enquiries')


# ---------------------------------------------------------------- built-page checks
class PageReader(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.titles, self.h1, self.meta, self.links, self.jsonld = [], 0, {}, [], []
        self.langs_found = set()
        self.text, self.skip = [], 0
        self.scripts_ext, self.styles_ext = [], []
        self.images = []      # (src, lazy)
        self.preloads = []
        self._in_title = self._in_ld = False
        self._buf = ""

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag not in ("html",) and a.get("lang"):
            self.langs_found.add(a["lang"])
        if tag == "title":
            self._in_title, self._buf = True, ""
        elif tag == "h1":
            self.h1 += 1
        elif tag == "meta":
            key = a.get("name") or a.get("property")
            if key:
                self.meta.setdefault(key, []).append(a.get("content", ""))
        elif tag == "link":
            self.links.append(a)
            if a.get("rel") == "stylesheet" and urlparse(a.get("href", "")).scheme:
                self.styles_ext.append(a["href"])
            if a.get("rel") == "preload":
                self.preloads.append(a.get("href", ""))
        elif tag == "script":
            if a.get("type") == "application/ld+json":
                self._in_ld, self._buf = True, ""
            elif a.get("src") and urlparse(a["src"]).scheme:
                self.scripts_ext.append(a["src"])
            self.skip += 1
        elif tag == "style":
            self.skip += 1
        elif tag == "img":
            self.images.append((a.get("src", ""), a.get("loading") == "lazy"))

    def handle_endtag(self, tag):
        if tag == "title" and self._in_title:
            self.titles.append(self._buf.strip())
            self._in_title = False
        elif tag == "script":
            if self._in_ld:
                self.jsonld.append(self._buf)
                self._in_ld = False
            self.skip = max(0, self.skip - 1)
        elif tag == "style":
            self.skip = max(0, self.skip - 1)

    def handle_data(self, data):
        if self._in_title or self._in_ld:
            self._buf += data
        elif not self.skip:
            self.text.append(data)


def load_banned():
    out = []
    if not os.path.exists(BANNED):
        return out
    for raw in open(BANNED, encoding="utf-8"):
        p = raw.strip()
        if not p or p.startswith("#"):
            continue
        rx = r"\b" + r"\s+".join(re.escape(w) if w != "*" else r"[\w’'-]+(?:\s+[\w’'-]+){0,6}" for w in p.split()) + r"\b"
        out.append((p, re.compile(rx, re.IGNORECASE)))
    return out


def check_built(path, url, lang, banned):
    where = url
    r = PageReader()
    with open(path, encoding="utf-8") as f:
        page = f.read()
    r.feed(page)

    if len(r.titles) != 1:
        err(where, f"page has {len(r.titles)} <title> tags (needs exactly 1)")
    else:
        n = len(r.titles[0])
        if not TITLE_RANGE[0] <= n <= TITLE_RANGE[1]:
            warn(where, f"title is {n} characters (aim for {TITLE_RANGE[0]}–{TITLE_RANGE[1]}): {r.titles[0]!r}")
    desc = r.meta.get("description", [])
    if len(desc) != 1:
        err(where, f"page has {len(desc)} meta descriptions (needs exactly 1)")
    elif not DESC_RANGE[0] <= len(desc[0]) <= DESC_RANGE[1]:
        warn(where, f"description is {len(desc[0])} characters (aim for {DESC_RANGE[0]}–{DESC_RANGE[1]})")
    if r.h1 != 1:
        err(where, f"page has {r.h1} <h1> headings (needs exactly 1)")
    for key in ("og:title", "og:description", "og:image", "og:url"):
        if len(r.meta.get(key, [])) != 1:
            err(where, f"needs exactly one {key} tag (found {len(r.meta.get(key, []))})")
    canon = [l.get("href") for l in r.links if l.get("rel") == "canonical"]
    if len(canon) != 1 or not canon[0].endswith(url):
        err(where, f"canonical should point to itself ({url}), found {canon}")
    alts = {l.get("hreflang") for l in r.links if l.get("rel") == "alternate"}
    if not set(build.LANGS) | {"x-default"} <= alts:
        err(where, f"hreflang links missing; found {sorted(a for a in alts if a)}")
    leftover = r.langs_found - {lang}
    if leftover:
        err(where, f"contains text marked lang={sorted(leftover)}: the other language leaked into this page")

    visible = " ".join(" ".join(r.text).split())
    for block in r.jsonld:
        try:
            data = json.loads(block)
        except ValueError as e:
            err(where, f"structured data (JSON-LD) is not valid JSON: {e}")
            continue
        for node in data.get("@graph", [data]):
            offer = node.get("offers") if isinstance(node, dict) else None
            if isinstance(offer, dict) and offer.get("price"):
                shown = f"RM{int(float(offer['price'])):,}"
                if shown not in visible:
                    err(where, f"structured data says the course costs {shown} but the page text never shows {shown}: update the price in the JSON-LD too")

    if r.scripts_ext or r.styles_ext:
        warn(where, f"loads third-party files {r.scripts_ext + r.styles_ext}: slower page and privacy questions")

    # performance: first-load weight (html + fonts + non-lazy images)
    total = len(page.encode())
    depth = url.strip("/").count("/") + 1 if url.strip("/") else 0
    dist_root = os.path.dirname(path)
    for _ in range(depth):
        dist_root = os.path.dirname(dist_root)
    for href in r.preloads:
        f = os.path.join(dist_root, href.lstrip("/"))
        if os.path.exists(f):
            total += os.path.getsize(f)
    for src, lazy in r.images:
        f = os.path.join(dist_root, urlparse(src).path.lstrip("/"))
        if not lazy and os.path.exists(f):
            total += os.path.getsize(f)
    if total > FIRST_LOAD_KB * 1024:
        warn(where, f"first load is {total // 1024} KB (budget {FIRST_LOAD_KB} KB): page may feel slow on mobile data")

    # writing
    for phrase, rx in banned:
        for m in rx.finditer(visible):
            s = max(0, m.start() - 40)
            warn(where, f'sounds generic/AI-written: "{phrase}" in “…{visible[s:m.end() + 40]}…”')
    for m in re.finditer("—", visible):
        s = max(0, m.start() - 40)
        warn(where, f"em dash (—) in “…{visible[s:m.end() + 40]}…”: rewrite as two sentences or use a comma/colon")


def check_scripts(path, where):
    """Syntax-check the page's own JavaScript (needs Node.js; skipped with a warning if missing).
    One typo here silently breaks the planner, the form and the video, so it's an ERROR."""
    node = shutil.which("node")
    if not node:
        warn(where, "Node.js not found: couldn't check the page's JavaScript for typos")
        return
    with open(path, encoding="utf-8") as f:
        scripts = re.findall(r"<script>(.*?)</script>", f.read(), re.S)
    for i, code in enumerate(scripts):
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False, encoding="utf-8") as t:
            t.write(code)
        try:
            r = subprocess.run([node, "--check", t.name], capture_output=True, text=True, timeout=30)
        finally:
            os.unlink(t.name)
        if r.returncode:
            msg = next((l for l in r.stderr.splitlines() if "Error" in l), r.stderr.strip()[:200])
            err(where, f"JavaScript error in <script> #{i + 1}: {msg} (the page's interactive parts would stop working)")


def check_images():
    for d, _, files in os.walk(SRC):
        for name in files:
            if not name.lower().endswith(IMG_EXT):
                continue
            f = os.path.join(d, name)
            kb = os.path.getsize(f) // 1024
            rel = os.path.relpath(f, ROOT)
            if kb > ANY_IMAGE_KB:
                warn(rel, f"{kb} KB: too heavy for mobile (aim for under {PHOTO_KB} KB for photos)")
            elif kb > PHOTO_KB and name.lower().endswith((".jpg", ".jpeg", ".webp")):
                warn(rel, f"{kb} KB: photos should be under {PHOTO_KB} KB")


def main():
    sources = []
    for d, dirs, files in os.walk(SRC):
        dirs[:] = [x for x in dirs if not x.startswith(".")]
        if "index.html" in files:
            sources.append(os.path.join(d, "index.html"))
    for s in sorted(sources):
        check_source(s)
    check_images()

    banned = load_banned()
    with tempfile.TemporaryDirectory() as tmp:
        try:
            pages = build.build(out_dir=tmp, quiet=True)
        except SystemExit as e:
            err("build", str(e))
            pages = []
        for rel, _ in pages:
            for lang in build.LANGS:
                url = build.page_url(rel, lang)
                built = os.path.join(tmp, url.lstrip("/"), "index.html")
                check_built(built, url, lang, banned)
                check_scripts(built, url)

    for w in warnings:
        print("WARNING:", w)
    for e in errors:
        print("ERROR:", e)
    print(f"\n{len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
