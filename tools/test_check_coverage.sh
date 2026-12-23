#!/usr/bin/env bash
# Tests tools/check-coverage.py against small temporary layouts.
cd "$(dirname "$0")/.." || exit 1
TOOL="$PWD/tools/check-coverage.py"; pass=0; fail=0
ok() { if [ "$1" = "$2" ]; then pass=$((pass+1)); else fail=$((fail+1)); echo "FAIL: $3 (got $1, wanted $2)"; fi; }
HDR='| Area | Topic | Playbook | Status | Evidence |\n|---|---|---|---|---|\n'
mk() { D=$(mktemp -d); mkdir -p "$D/root/docs" "$D/root/playbooks" "$D/j/session-logs"
  printf 'Reference: Session 21 real run.\n' > "$D/root/playbooks/a.md"
  printf 'Guidance. Not yet proven in this project: nothing was run.\n' > "$D/root/playbooks/g.md"
  : > "$D/j/session-logs/session21-x.md"
  printf "$HDR"'| A | a | a.md | proven | Session 21 (session log) |\n| A | g | g.md | guidance | none run |\n| B | later | - | none | Planned: Session 99 |\n' > "$D/root/docs/coverage.md"; }
run() { python3 "$TOOL" "$@" >/dev/null 2>&1; }
mk; run "$D/root"; ok $? 0 "consistent map passes"; run --journey "$D/j" "$D/root"; ok $? 0 "consistent map passes with journey logs"; rm -rf "$D"
mk; printf 'x\n' > "$D/root/playbooks/new.md"; run "$D/root"; ok $? 1 "playbook missing from the map is caught"; rm -rf "$D"
mk; sed -i 's/| guidance |/| maybe |/' "$D/root/docs/coverage.md"; run "$D/root"; ok $? 1 "unknown status is caught"; rm -rf "$D"
mk; printf 'Guidance without the label.\n' > "$D/root/playbooks/g.md"; run "$D/root"; ok $? 1 "guidance without the label is caught"; rm -rf "$D"
mk; printf 'Session 21. Not yet proven in this project: x\n' > "$D/root/playbooks/a.md"; run "$D/root"; ok $? 1 "proven but labelled not-yet-proven is caught"; rm -rf "$D"
mk; sed -i 's/Session 21 (session log)/Session 77 (session log)/' "$D/root/docs/coverage.md"; run "$D/root"; ok $? 1 "evidence session absent from the playbook is caught"; rm -rf "$D"
mk; sed -i 's/| - | none |/| a.md | none |/' "$D/root/docs/coverage.md"; run "$D/root"; ok $? 1 "none row naming a playbook is caught"; rm -rf "$D"
mk; rm "$D/j/session-logs/session21-x.md"; run --journey "$D/j" "$D/root"; ok $? 1 "claimed session log that does not exist is caught"; rm -rf "$D"
mk; rm "$D/j/session-logs/session21-x.md"; sed -i 's/(session log)/(commits only)/' "$D/root/docs/coverage.md"; run --journey "$D/j" "$D/root"; ok $? 0 "commits only needs no log"; rm -rf "$D"
mk; printf '| A | a again | a.md | proven | Session 21 (session log) |\n' >> "$D/root/docs/coverage.md"; run "$D/root"; ok $? 1 "playbook listed twice is caught"; rm -rf "$D"
mk; rm "$D/root/docs/coverage.md"; run "$D/root"; ok $? 2 "missing map is a usage error"; rm -rf "$D"
echo "passed=$pass failed=$fail"; [ "$fail" = 0 ]
