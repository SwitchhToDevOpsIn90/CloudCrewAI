#!/usr/bin/env python3
"""Check docs/coverage.md against the playbooks.

Usage: check-coverage.py [--journey PATH] [REPO_ROOT]
Rules (exit 1 on any problem, 2 on usage error):
  - every playbooks/*.md appears in exactly one row, and every row naming a playbook names a real file
  - Status is one of proven, partial, practice, guidance, none; none has no playbook ("-")
  - proven and partial rows have Evidence; each "Session N" in it appears in the playbook text
  - guidance rows: the playbook says "Not yet proven in this project"; proven rows: it does not
  - with --journey: every Evidence segment (split on ";") of a proven row that is not marked
    "commits only" needs a session log file for each session it names in PATH/session-logs
It checks that the map and the playbooks agree; it cannot judge whether the evidence is good.
"""
import re, sys
from pathlib import Path

STATUSES = {"proven", "partial", "practice", "guidance", "none"}
LABEL = "Not yet proven in this project"

def main(argv):
    args = argv[1:]; journey = None
    if args[:1] == ["--journey"]:
        if len(args) < 2: print(__doc__.strip().splitlines()[2]); return 2
        journey = Path(args[1]); args = args[2:]
    root = Path(args[0]) if args else Path(".")
    cov = root / "docs" / "coverage.md"
    if not cov.is_file() or not (root / "playbooks").is_dir():
        print(f"missing docs/coverage.md or playbooks/ under {root}"); return 2
    if journey is not None and not (journey / "session-logs").is_dir():
        print(f"no session-logs folder under {journey}"); return 2
    bad = []
    rows = []
    for line in cov.read_text().splitlines():
        if not line.startswith("| "): continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 5 or cells[0] in ("Area",) or set(cells[0]) <= {"-"}: continue
        rows.append(cells)
    seen = {}
    for area, topic, pb, status, ev in rows:
        if status not in STATUSES:
            bad.append(f"{topic}: unknown status '{status}'"); continue
        if status == "none":
            if pb != "-": bad.append(f"{topic}: status none but names a playbook")
            if not ev: bad.append(f"{topic}: status none needs a planned-for note")
            continue
        f = root / "playbooks" / pb
        if not f.is_file():
            bad.append(f"{topic}: playbook {pb} not found"); continue
        seen[pb] = seen.get(pb, 0) + 1
        text = f.read_text()
        if status in ("proven", "partial"):
            if not ev: bad.append(f"{pb}: {status} needs Evidence")
            for n in sorted(set(re.findall(r"Session (\d+)", ev))):
                if not re.search(r"Sessions? [\d, and-]*\b" + n + r"\b", text):
                    bad.append(f"{pb}: Evidence names Session {n} but the playbook does not")
        if status == "guidance" and LABEL not in text:
            bad.append(f"{pb}: status guidance but the playbook lacks '{LABEL}'")
        if status == "proven" and LABEL in text:
            bad.append(f"{pb}: status proven but the playbook says '{LABEL}'")
        if status == "proven" and journey is not None:
            for seg in ev.split(";"):
                if "commits only" in seg: continue
                for n in re.findall(r"Session (\d+)", seg):
                    logs = list((journey / "session-logs").glob(f"session{n}-*.md")) + \
                           list((journey / "session-logs").glob(f"session{n}b-*.md"))
                    if not logs: bad.append(f"{pb}: Session {n} has no session log (mark it 'commits only' or add the log)")
    for f in sorted((root / "playbooks").glob("*.md")):
        c = seen.get(f.name, 0)
        if c == 0: bad.append(f"{f.name}: not in the coverage map")
        if c > 1: bad.append(f"{f.name}: appears {c} times in the coverage map")
    for b in bad: print("PROBLEM:", b)
    print(f"check-coverage: {len(rows)} row(s), {len(bad)} problem(s)")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
