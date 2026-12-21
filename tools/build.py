#!/usr/bin/env python3
"""Build the published site (dist/) from the bilingual source (site/). Standard library only.

    python3 tools/build.py

Source rules (site/):
  * Every page is site/<path>/index.html, written ONCE with both languages side by side:
        <span lang="en">Hello</span><span lang="ms">Hai</span>
    Any element with lang="en" or lang="ms" (spans, <title>, <meta>, JSON-LD <script>, ...)
    is kept only in that language's page.
  * Links with data-switch="ms" / data-switch="en" become the language switcher.
  * The text __SITE_URL__ is replaced with SITE_URL (for og:image, JSON-LD, ...).
  * Every other file in site/ is copied as-is.

Output (dist/):
  /<path>/      Bahasa Melayu (default)       /en/<path>/   English
  plus canonical + hreflang tags, og:url/og:locale, FAQPage JSON-LD generated from the
  page's <details> FAQ, sitemap.xml and robots.txt.
"""
import html
import json
import os
import shutil
import subprocess
import sys
from html.parser import HTMLParser

# The live address. Change this one line if the site moves to a custom domain.
# Netlify previews use their own address, so share images and links on a preview show the preview's files
_preview = os.environ.get("DEPLOY_PRIME_URL") if os.environ.get("CONTEXT") not in (None, "production") else None
SITE_URL = (os.environ.get("SITE_URL") or _preview or "https://mbaservices.netlify.app").rstrip("/")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "site")
OUT = os.path.join(ROOT, "dist")
LANGS = ("ms", "en")            # first one is the default language, served at /
OG_LOCALE = {"ms": "ms_MY", "en": "en_MY"}
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta",
        "source", "track", "wbr"}


def page_url(rel, lang):
    """rel is '' for the home page or 'apel-t7/' for site/apel-t7/index.html."""
    return f"/{rel}" if lang == LANGS[0] else f"/{lang}/{rel}"


class LangFilter(HTMLParser):
    """Re-emits the source unchanged, except elements in the other language are dropped."""

    def __init__(self, lang, urls):
        super().__init__(convert_charrefs=False)
        self.lang, self.urls = lang, urls
        self.out, self.skip = [], 0
        self.eat_newline = False

    def emit(self, s):
        if self.eat_newline:
            self.eat_newline = False
            if s.startswith("\n") and (not self.out or self.out[-1].endswith("\n")):
                s = s[1:]   # dropped element was on its own line: don't leave a blank line
        if s:
            self.out.append(s)

    def _drop_starts(self, tag, attrs):
        a = dict(attrs)
        return tag != "html" and a.get("lang") in LANGS and a.get("lang") != self.lang

    def handle_starttag(self, tag, attrs):
        if self.skip:
            if tag not in VOID:
                self.skip += 1
            return
        if self._drop_starts(tag, attrs):
            if tag in VOID:
                self.eat_newline = True
            else:
                self.skip = 1
            return
        a = dict(attrs)
        if tag == "html" or "data-switch" in a:
            new = []
            for k, v in attrs:
                if tag == "html" and k == "lang":
                    v = self.lang
                if k == "href" and a.get("data-switch") in self.urls:
                    v = self.urls[a["data-switch"]]
                new.append(k if v is None else f'{k}="{html.escape(v, quote=True)}"')
            if a.get("data-switch") == self.lang:
                new.append('aria-current="page"')
            self.emit(f"<{tag} {' '.join(new)}>")
        else:
            self.emit(self.get_starttag_text())

    def handle_startendtag(self, tag, attrs):
        if self.skip:
            return
        if self._drop_starts(tag, attrs):
            self.eat_newline = True
            return
        self.emit(self.get_starttag_text())

    def handle_endtag(self, tag):
        if self.skip:
            if tag not in VOID:
                self.skip -= 1
                if not self.skip:
                    self.eat_newline = True
            return
        self.emit(f"</{tag}>")

    def handle_data(self, data):
        if not self.skip:
            self.emit(data)

    def handle_entityref(self, name):
        if not self.skip:
            self.emit(f"&{name};")

    def handle_charref(self, name):
        if not self.skip:
            self.emit(f"&#{name};")

    def handle_comment(self, data):
        if not self.skip:
            self.emit(f"<!--{data}-->")

    def handle_decl(self, decl):
        self.emit(f"<!{decl}>")

    def handle_pi(self, data):
        self.emit(f"<?{data}>")


class FaqCollector(HTMLParser):
    """Collects (question, answer) text from <details><summary>Q</summary>A</details>."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.items, self.cur, self.part = [], None, None

    def handle_starttag(self, tag, attrs):
        if tag == "details":
            self.cur, self.part = {"q": "", "a": ""}, "a"
        elif tag == "summary" and self.cur is not None:
            self.part = "q"

    def handle_endtag(self, tag):
        if tag == "summary" and self.cur is not None:
            self.part = "a"
        elif tag == "details" and self.cur is not None:
            q, a = (" ".join(self.cur[k].split()) for k in ("q", "a"))
            if q and a:
                self.items.append((q, a))
            self.cur = None

    def handle_data(self, data):
        if self.cur is not None:
            self.cur[self.part] += data


def faq_jsonld(page_html, lang):
    c = FaqCollector()
    c.feed(page_html)
    if not c.items:
        return ""
    data = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "inLanguage": lang,
        "mainEntity": [{"@type": "Question", "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c.items],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>\n"


def head_tags(rel, lang):
    tags = [f'<link rel="canonical" href="{SITE_URL}{page_url(rel, lang)}">']
    for l in LANGS:
        tags.append(f'<link rel="alternate" hreflang="{l}" href="{SITE_URL}{page_url(rel, l)}">')
    tags.append(f'<link rel="alternate" hreflang="x-default" href="{SITE_URL}{page_url(rel, LANGS[0])}">')
    tags.append(f'<meta property="og:url" content="{SITE_URL}{page_url(rel, lang)}">')
    tags.append(f'<meta property="og:locale" content="{OG_LOCALE[lang]}">')
    for l in LANGS:
        if l != lang:
            tags.append(f'<meta property="og:locale:alternate" content="{OG_LOCALE[l]}">')
    return "\n".join(tags) + "\n"


def build_page(src_path, rel, lang):
    with open(src_path, encoding="utf-8") as f:
        source = f.read().replace("__SITE_URL__", SITE_URL)
    urls = {l: page_url(rel, l) for l in LANGS}
    p = LangFilter(lang, urls)
    p.feed(source)
    p.close()
    if p.skip:
        raise SystemExit(f"{src_path}: a lang=\"…\" element is never closed")
    out = "".join(p.out)
    extra = head_tags(rel, lang) + faq_jsonld(out, lang)
    if "</head>" not in out:
        raise SystemExit(f"{src_path}: no </head> found")
    return out.replace("</head>", extra + "</head>", 1)


def git_date(path):
    try:
        d = subprocess.run(["git", "log", "-1", "--format=%cs", "--", path], cwd=ROOT,
                           capture_output=True, text=True, timeout=10).stdout.strip()
        return d or None
    except Exception:
        return None


def sitemap(pages):
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
             'xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for rel, src_path in pages:
        lastmod = git_date(src_path)
        for lang in LANGS:
            lines.append("  <url>")
            lines.append(f"    <loc>{SITE_URL}{page_url(rel, lang)}</loc>")
            if lastmod:
                lines.append(f"    <lastmod>{lastmod}</lastmod>")
            for l in LANGS:
                lines.append(f'    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE_URL}{page_url(rel, l)}"/>')
            lines.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE_URL}{page_url(rel, LANGS[0])}"/>')
            lines.append("  </url>")
    lines.append("</urlset>")
    return "\n".join(lines) + "\n"


def build(out_dir=OUT, src_dir=SRC, quiet=False):
    if os.path.isdir(os.path.join(src_dir, LANGS[1])):
        raise SystemExit(f"site/{LANGS[1]}/ is reserved for the generated English pages; rename that folder")
    if os.path.exists(out_dir):
        shutil.rmtree(out_dir)
    pages = []
    for d, dirs, files in os.walk(src_dir):
        dirs[:] = sorted(x for x in dirs if not x.startswith("."))
        for name in sorted(files):
            if name.startswith("."):
                continue
            src_path = os.path.join(d, name)
            rel_file = os.path.relpath(src_path, src_dir)
            if name == "index.html":
                rel = os.path.dirname(rel_file).replace(os.sep, "/")
                rel = f"{rel}/" if rel else ""
                pages.append((rel, src_path))
                for lang in LANGS:
                    dest = os.path.join(out_dir, page_url(rel, lang).lstrip("/"), "index.html")
                    os.makedirs(os.path.dirname(dest), exist_ok=True)
                    with open(dest, "w", encoding="utf-8") as f:
                        f.write(build_page(src_path, rel, lang))
            else:
                dest = os.path.join(out_dir, rel_file)
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                shutil.copy2(src_path, dest)
    with open(os.path.join(out_dir, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap(pages))
    with open(os.path.join(out_dir, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    if not quiet:
        print(f"Built {len(pages)} page(s) x {len(LANGS)} languages into {os.path.relpath(out_dir, ROOT)}/ for {SITE_URL}")
    return pages


if __name__ == "__main__":
    build()
    sys.exit(0)
