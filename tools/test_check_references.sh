#!/usr/bin/env bash
# Tests tools/check-references.py against temporary git repositories.
cd "$(dirname "$0")/.." || exit 1
TOOL="$PWD/tools/check-references.py"; pass=0; fail=0
ok() { if [ "$1" = "$2" ]; then pass=$((pass+1)); else fail=$((fail+1)); echo "FAIL: $3 (got $1, wanted $2)"; fi; }
D=$(mktemp -d); trap 'rm -rf "$D"' EXIT
git init -q "$D/r1"; git init -q "$D/r2"; good() { echo "$1" | grep -q '[0-9]' && echo "$1" | grep -q '[a-f]'; }
mkc() { n=0; while :; do n=$((n+1)); git -C "$1" -c user.name=t -c user.email=t@t commit -q --allow-empty -m "$2 $n"; h=$(git -C "$1" rev-parse --short=7 HEAD); good "$h" && { echo "$h"; return; }; done; }
H1=$(mkc "$D/r1" one); H2=$(mkc "$D/r2" two)
mkdir "$D/pb"
printf 'Cited %s and %s.\n' "$H1" "$H2" > "$D/pb/a.md"
python3 "$TOOL" "$D/pb" "$D/r1" "$D/r2" >/dev/null; ok $? 0 "hashes found across two repos pass"
python3 "$TOOL" "$D/pb" "$D/r1" >/dev/null; ok $? 1 "hash missing from the only repo given is caught"
printf 'Cited %s and 1a2b3c4 here.\n' "$H1" > "$D/pb/a.md"
python3 "$TOOL" "$D/pb" "$D/r1" >/dev/null; ok $? 1 "invented hash is caught"
printf 'Words like defaced, a 2e3fb0e4 digest prefix and 12345678 are ignored.\n' > "$D/pb/a.md"
python3 "$TOOL" "$D/pb" "$D/r1" >/dev/null; ok $? 0 "words and 8-character prefixes are not matched"
python3 "$TOOL" "$D/pb" >/dev/null 2>&1; ok $? 2 "no repository given is a usage error"
python3 "$TOOL" "$D/pb" "$D/pb" >/dev/null 2>&1; ok $? 2 "a non-repository path is a usage error"
echo "passed=$pass failed=$fail"; [ "$fail" = 0 ]
