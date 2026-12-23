#!/usr/bin/env bash
# Tests tools/check-freshness.py against small temporary playbook folders.
cd "$(dirname "$0")/.." || exit 1
TOOL="$PWD/tools/check-freshness.py"; pass=0; fail=0
ok() { if [ "$1" = "$2" ]; then pass=$((pass+1)); else fail=$((fail+1)); echo "FAIL: $3 (got $1, wanted $2)"; fi; }
GOOD='**Freshness:** evidence reviewed 2026-12-23 · versions stated: none stated · docs checked: not yet'
mk() { D=$(mktemp -d); printf '# Playbook: A\n\n%s\n\n## WHY\n' "$GOOD" > "$D/a.md"; }
run() { python3 "$TOOL" "$@" >/dev/null 2>&1; }
mk; run --today 2026-12-24 "$D"; ok $? 0 "valid line passes"; rm -rf "$D"
mk; sed -i '/Freshness/d' "$D/a.md"; run --today 2026-12-24 "$D"; ok $? 1 "missing line is caught"; rm -rf "$D"
mk; printf '%s\n' "$GOOD" >> "$D/a.md"; sed -i '$d' "$D/a.md"; sed -i '3a '"$GOOD" "$D/a.md"; run --today 2026-12-24 "$D"; ok $? 1 "duplicate line is caught"; rm -rf "$D"
mk; sed -i 's/ · docs checked: not yet//' "$D/a.md"; run --today 2026-12-24 "$D"; ok $? 1 "missing field is caught"; rm -rf "$D"
mk; sed -i 's/2026-12-23/2026-13-45/' "$D/a.md"; run --today 2026-12-24 "$D"; ok $? 1 "impossible date is caught"; rm -rf "$D"
mk; run --today 2026-12-01 "$D"; ok $? 1 "future date is caught"; rm -rf "$D"
mk; run --max-age-days 180 --today 2027-08-01 "$D"; ok $? 1 "stale evidence date is caught"; rm -rf "$D"
mk; run --max-age-days 180 --today 2027-02-01 "$D"; ok $? 0 "recent evidence date passes"; rm -rf "$D"
mk; sed -i 's/docs checked: not yet/docs checked: 2026-01-01 (full pages)/' "$D/a.md"; run --max-age-days 180 --today 2026-12-24 "$D"; ok $? 1 "stale docs-checked date is caught"; rm -rf "$D"
mk; run --max-age-days 180 --today 2026-12-24 --report "$D"; ok $? 0 "'not yet' is never stale by itself"; rm -rf "$D"
run --today 2026-12-24 /nonexistent; ok $? 2 "missing folder is a usage error"
run --bogus; ok $? 2 "unknown option is a usage error"
echo "passed=$pass failed=$fail"; [ "$fail" = 0 ]
