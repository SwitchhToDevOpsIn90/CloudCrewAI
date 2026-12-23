#!/usr/bin/env python3
"""Check that every commit hash cited in a playbook exists in the given repositories.

Usage: check-references.py PLAYBOOK_DIR REPO [REPO ...]
Exit 0 = every cited hash found in at least one repo, 1 = at least one not found, 2 = usage error.
A "cited hash" is a 7-character lowercase hex word that contains a digit and a letter, so
ordinary words, plain numbers and 8-character digest prefixes are not matched. Limits: a real
hash made only of digits or only of letters is skipped, and finding a commit proves it exists,
not that it supports the sentence it is cited in.
"""
import re, subprocess, sys
from pathlib import Path

HASH = re.compile(r"(?<![0-9A-Za-z])([0-9a-f]{7})(?![0-9A-Za-z])")

def exists(repo, h):
    r = subprocess.run(["git", "-C", repo, "cat-file", "-t", h], capture_output=True, text=True)
    return r.returncode == 0 and r.stdout.strip() == "commit"

def main(argv):
    if len(argv) < 3:
        print(__doc__.strip().splitlines()[2]); return 2
    pdir, repos = Path(argv[1]), argv[2:]
    if not pdir.is_dir():
        print(f"not a directory: {pdir}"); return 2
    for r in repos:
        if subprocess.run(["git", "-C", r, "rev-parse"], capture_output=True).returncode != 0:
            print(f"not a git repository: {r}"); return 2
    missing, total = [], 0
    for f in sorted(pdir.glob("*.md")):
        for h in sorted(set(HASH.findall(f.read_text()))):
            if not (re.search(r"\d", h) and re.search(r"[a-f]", h)):
                continue
            total += 1
            if not any(exists(r, h) for r in repos):
                missing.append((f.name, h))
    for name, h in missing:
        print(f"NOT FOUND: {name}: {h}")
    print(f"check-references: {total} hash(es) checked, {len(missing)} not found")
    return 1 if missing else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
