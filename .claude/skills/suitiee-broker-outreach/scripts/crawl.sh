#!/usr/bin/env bash
# Usage: crawl.sh <workdir> <queries.txt>
# queries.txt lines: <url-encoded city> <CITIZEN|OFFICE|ENTITY> <page> <unique-key>
# Writes: <workdir>/lists_<ts>/*.txt, new IDs appended to seen_ids.txt, profiles to prof_<ts>.jsonl
set -u
W="$1"; Q="$2"; HERE="$(cd "$(dirname "$0")" && pwd)"
TS=$(date +%s); L="$W/lists_$TS"; mkdir -p "$L"; touch "$W/seen_ids.txt"
export L
cat "$Q" | xargs -P 16 -n 4 sh -c 'curl -sSL -A "Mozilla/5.0" --max-time 30 "https://dealapp.sa/ar/tabs/marketplace/brokers?cityName=$0&falAgentType=$1&page=$2" 2>/dev/null | grep -o "profile/[0-9a-f]\{24\}" | cut -d/ -f2 | sort -u > "$L/$3.txt"'
cat "$L"/*.txt | sort -u | comm -23 - <(sort -u "$W/seen_ids.txt") > "$W/new_ids_$TS.txt"
echo "new ids: $(wc -l < "$W/new_ids_$TS.txt")  (empty pages: $(find "$L" -size 0 | wc -l) / $(ls "$L" | wc -l))"
cat "$W/new_ids_$TS.txt" | xargs -P 8 -I{} sh -c "curl -sSL -A 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36' --max-time 30 'https://dealapp.sa/en/profile/{}?x=1' 2>/dev/null | python3 -I '$HERE/dprof.py' >> '$W/prof_$TS.jsonl'"
cat "$W/new_ids_$TS.txt" >> "$W/seen_ids.txt"
echo "profiles: $(wc -l < "$W/prof_$TS.jsonl")"
