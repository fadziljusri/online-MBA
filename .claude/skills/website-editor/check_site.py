#!/usr/bin/env python3
"""Pre-PR safety check for site/index.html (standard library only).

Usage:  python3 .claude/skills/website-editor/check_site.py [path/to/site]

ERRORS (exit 1) block the PR. WARNINGS are shown to the owner but don't block.
"""
import os
import sys
from html.parser import HTMLParser
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "..", "..", "site"))
INDEX = os.path.join(SITE, "index.html")

VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
SVG_SELF = {"use", "path", "symbol"}
AUTO_CLOSE = {"p", "li", "dt", "dd", "option"}  # HTML lets these close implicitly
REF_ATTRS = ("src", "href", "poster")
BIG_IMAGE = 300 * 1024


class Checker(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []        # [tag, line, children] ; children = [(lang|None, line, one_lang)]
        self.root = []
        self.groups = []
        self.errors, self.warnings = [], []
        self.ids, self.refs = {}, []
        self.netlify_form = self.form_name = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        line = self.getpos()[0]
        if "id" in a:
            if a["id"] in self.ids:
                self.errors.append(f"line {line}: id '{a['id']}' is used twice (also line {self.ids[a['id']]})")
            self.ids.setdefault(a["id"], line)
        for k in REF_ATTRS:
            if a.get(k):
                self.refs.append((line, k, a[k]))
        if tag == "form" and a.get("data-netlify") == "true":
            self.netlify_form = True
        if tag == "input" and a.get("name") == "form-name":
            self.form_name = True
        lang = a.get("lang") if tag != "html" and a.get("lang") in ("en", "ms") else None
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
                        self.errors.append(f"line {ln}: <{t}> is never closed")
                self.groups.extend(kids for _, _, kids in self.stack[i:])
                del self.stack[i:]
                return
        self.errors.append(f"line {self.getpos()[0]}: </{tag}> has no matching opening tag")

    def finish(self):
        for t, ln, kids in self.stack:
            if t not in ("html", "head", "body"):
                self.errors.append(f"line {ln}: <{t}> is never closed")
            self.groups.append(kids)
        self.groups.append(self.root)


def main():
    if not os.path.exists(INDEX):
        print(f"ERROR: {INDEX} not found")
        return 1
    c = Checker()
    with open(INDEX, encoding="utf-8") as f:
        c.feed(f.read())
    c.close()
    c.finish()

    # 1. Every lang="en" element must sit right next to its lang="ms" twin
    for kids in c.groups:
        for i, (lang, line, one) in enumerate(kids):
            if lang is None or one:
                continue
            other = "ms" if lang == "en" else "en"
            near = {kids[j][0] for j in (i - 1, i + 1) if 0 <= j < len(kids)}
            if other not in near:
                c.errors.append(f"line {line}: lang=\"{lang}\" text has no lang=\"{other}\" version next to it")

    # 2. Local files and #anchors must exist
    for line, attr, val in c.refs:
        if val.startswith("#"):
            if len(val) > 1 and val[1:] not in c.ids:
                c.errors.append(f"line {line}: link to {val} but nothing has id=\"{val[1:]}\"")
            continue
        u = urlparse(val)
        if u.scheme or val.startswith(("//", "data:")):
            continue
        path = os.path.normpath(os.path.join(SITE, u.path.lstrip("/")))
        if not os.path.exists(path):
            c.errors.append(f"line {line}: {attr}=\"{val}\" points to a file that doesn't exist")
        elif path.lower().endswith((".jpg", ".jpeg", ".png", ".webp")) and os.path.getsize(path) > BIG_IMAGE:
            c.warnings.append(f"line {line}: {val} is {os.path.getsize(path) // 1024} KB (aim for under 300 KB)")

    # 3. Netlify Forms needs these to keep saving enquiries
    if not (c.netlify_form and c.form_name):
        c.errors.append("the enquiry form lost data-netlify=\"true\" or its hidden form-name input")

    for w in c.warnings:
        print("WARNING:", w)
    for e in c.errors:
        print("ERROR:", e)
    print(f"{len(c.errors)} error(s), {len(c.warnings)} warning(s)")
    return 1 if c.errors else 0


if __name__ == "__main__":
    sys.exit(main())
