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
    "taste-skill": ("Leonxlnx/taste-skill", "bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb", "MIT", {
        "LICENSE": "LICENSE",
        "skills/taste-skill/SKILL.md": "SKILL.md",
        "skills/taste-copywriting/SKILL.md": "taste-copywriting/SKILL.md",
        **{f"skills/taste-skill/references/{n}.md": f"references/{n}.md" for n in (
            "writing", "copy-tells", "craft", "layouts", "sections", "story", "type-elements",
            "motion", "photos", "backgrounds", "moments", "interactions", "perf")},
    }),
    "impeccable": ("pbakaus/impeccable", "509ebf43a9540fce3ce67f904ce05768db76649d", "Apache-2.0", {
        "LICENSE": "LICENSE",
        ".claude/skills/impeccable/SKILL.md": "SKILL.md",
        **{f".claude/skills/impeccable/reference/{n}.md": f"reference/{n}.md" for n in (
            "craft-floor", "critique", "critique-rubric", "audit", "polish", "quieter", "bolder",
            "colorize", "animate", "typeset", "layout", "delight", "clarify", "distill",
            "mode-persuade", "new-work", "new-work-world", "new-work-comp", "routing")},
    }),
    "marketingskills": ("coreyhaines31/marketingskills", "90606af73c0848bc7d86e011a2e305c83961e0b3", "MIT", {
        "LICENSE": "LICENSE",
        "skills/copywriting/SKILL.md": "copywriting/SKILL.md",
        **{f"skills/copywriting/references/{n}.md": f"copywriting/references/{n}.md" for n in ("ai-tells", "copy-frameworks", "natural-transitions")},
        "skills/cro/SKILL.md": "cro/SKILL.md",
        **{f"skills/cro/references/{n}.md": f"cro/references/{n}.md" for n in ("form", "screen-simplification")},
        "skills/seo-audit/SKILL.md": "seo-audit/SKILL.md",
        **{f"skills/seo-audit/references/{n}.md": f"seo-audit/references/{n}.md" for n in ("title-tags", "on-page-and-content", "technical-seo", "international-seo")},
        "skills/copy-editing/SKILL.md": "copy-editing/SKILL.md",
        **{f"skills/copy-editing/references/{n}.md": f"copy-editing/references/{n}.md" for n in ("checklist", "plain-english-alternatives")},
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
