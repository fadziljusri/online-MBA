#!/usr/bin/env python3
"""Refresh the curated copies of outside skill packs in .claude/vendor/ (standard library only).

    python3 tools/vendor_skills.py            # download pinned files into .claude/vendor/
    python3 tools/vendor_skills.py --check    # download to a temp folder and report only

These packs are READ-ONLY reference material for the repo's own skills
(.claude/skills/website-editor and friends). They live outside .claude/skills/ on purpose,
so they never auto-trigger and their hooks/scripts never run.

To update a pack: change its commit in MANIFEST, run this script, read the diff, and read
every line it flags before committing.
"""
import datetime
import os
import re
import shutil
import sys
import tempfile
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VENDOR = os.path.join(ROOT, ".claude", "vendor")

# name: (repo, pinned commit, licence id, {source path: destination path inside the pack folder})
MANIFEST = {
    "frontend-design": ("anthropics/skills", "c82f95bc9d46711013adb11f692bcd915f559ce0", "Apache-2.0", {
        "skills/frontend-design/SKILL.md": "SKILL.md",
        "skills/frontend-design/LICENSE.txt": "LICENSE.txt",
    }),
    "marketingskills": ("coreyhaines31/marketingskills", "90606af73c0848bc7d86e011a2e305c83961e0b3", "MIT", {
        "LICENSE": "LICENSE",
        "skills/copywriting/SKILL.md": "copywriting/SKILL.md",
    }),
}

# Lines worth a human look before committing (commands, network, prompt-injection phrasing, secrets)
SUSPICIOUS = re.compile(r"\b(curl|wget|npx|npm i|pip install|ssh |scp |rm -rf|eval\(|base64 -d)\b|ignore (all )?(previous|prior) instructions|api[_ -]?key|secret|password|token=", re.I)


def fetch(repo, commit, path):
    url = f"https://raw.githubusercontent.com/{repo}/{commit}/{path}"
    with urllib.request.urlopen(url, timeout=30) as r:
        return r.read()


def main():
    check_only = "--check" in sys.argv
    tmp = tempfile.mkdtemp(prefix="vendor-")
    flagged, rows = [], []
    for name, (repo, commit, lic, files) in MANIFEST.items():
        for src, dst in files.items():
            data = fetch(repo, commit, src)
            out = os.path.join(tmp, name, dst)
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "wb") as f:
                f.write(data)
            for i, line in enumerate(data.decode("utf-8", "replace").splitlines(), 1):
                if SUSPICIOUS.search(line):
                    flagged.append(f"{name}/{dst}:{i}: {line.strip()[:160]}")
        rows.append(f"| `{name}/` | [{repo}](https://github.com/{repo}/tree/{commit}) | `{commit[:12]}` | {lic} | {len(files)} |")

    print(f"Downloaded into {tmp}")
    if flagged:
        print(f"\n{len(flagged)} line(s) to read before committing (commands, links or injection-like phrasing):")
        print("\n".join("  " + f for f in flagged))
    if check_only:
        return 0

    for name in MANIFEST:
        dest = os.path.join(VENDOR, name)
        if os.path.exists(dest):
            shutil.rmtree(dest)
        shutil.copytree(os.path.join(tmp, name), dest)
    with open(os.path.join(VENDOR, "VENDORED.md"), "w", encoding="utf-8") as f:
        f.write("# Vendored skill packs\n\n"
                f"Curated, unmodified copies fetched by `tools/vendor_skills.py` on {datetime.date.today()}. "
                "Read-only reference material for this repo's skills; `README.md` has the house rules that override them.\n\n"
                "| Folder | Source | Commit | Licence | Files |\n|---|---|---|---|---|\n" + "\n".join(rows) + "\n")
    print(f"\nUpdated {os.path.relpath(VENDOR, ROOT)}/ (review `git diff` before committing)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
