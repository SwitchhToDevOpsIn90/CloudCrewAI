#!/usr/bin/env python3
"""Check the Freshness line at the top of every playbook.

Usage: check-freshness.py [--max-age-days N] [--today YYYY-MM-DD] [--report] PLAYBOOK_DIR
Each playbook needs one line in its first 6 lines:
  **Freshness:** evidence reviewed YYYY-MM-DD · versions stated: TEXT · docs checked: not yet | YYYY-MM-DD [(note)]
Rules (exit 1 on a problem, 2 on a usage error):
  - the line exists exactly once, with the three fields in that order
  - dates are real and not in the future (--today overrides the clock, for tests)
  - with --max-age-days N: an evidence-reviewed date, or a docs-checked date, older than N days is a problem
  - 'docs checked: not yet' is allowed and never a problem by itself; --report lists those playbooks
It checks that the dates are present and not stale. It cannot tell whether a date is true.
"""
import re, sys, datetime
from pathlib import Path

LINE = re.compile(r"^\*\*Freshness:\*\* evidence reviewed (\S+) · versions stated: (.+?) · docs checked: (not yet|\d{4}-\d{2}-\d{2})(?: \(.*\))?$")

def main(argv):
    a = argv[1:]; maxage = None; today = datetime.date.today(); report = False; d = None
    while a:
        x = a.pop(0)
        try:
            if x == "--max-age-days": maxage = int(a.pop(0))
            elif x == "--today": today = datetime.date.fromisoformat(a.pop(0))
            elif x == "--report": report = True
            elif d is None: d = Path(x)
            else: raise ValueError
        except (ValueError, IndexError):
            print(__doc__.strip().splitlines()[2]); return 2
    if d is None or not d.is_dir():
        print("PLAYBOOK_DIR missing or not a folder"); return 2
    bad = []; notyet = []; files = sorted(d.glob("*.md"))
    for f in files:
        head = f.read_text().split("\n")[:6]
        hits = [l for l in head if l.startswith("**Freshness:**")]
        if len(hits) != 1: bad.append(f"{f.name}: needs exactly one Freshness line in its first 6 lines"); continue
        m = LINE.match(hits[0])
        if not m: bad.append(f"{f.name}: Freshness line does not match the required format"); continue
        for label, val in (("evidence reviewed", m.group(1)), ("docs checked", m.group(3))):
            if val == "not yet":
                if label == "docs checked": notyet.append(f.name)
                continue
            try: dt = datetime.date.fromisoformat(val)
            except ValueError: bad.append(f"{f.name}: {label} date '{val}' is not a real date"); continue
            if dt > today: bad.append(f"{f.name}: {label} date {val} is in the future")
            elif maxage is not None and (today - dt).days > maxage:
                bad.append(f"{f.name}: {label} {val} is older than {maxage} days")
    for b in bad: print("PROBLEM:", b)
    if report:
        print(f"docs never checked: {len(notyet)} of {len(files)}")
        for n in notyet: print("  ", n)
    print(f"check-freshness: {len(files)} playbook(s), {len(bad)} problem(s)")
    return 1 if bad else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv))
