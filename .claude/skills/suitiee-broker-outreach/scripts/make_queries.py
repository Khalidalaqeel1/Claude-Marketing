"""Build a Dealapp list-page query file for crawl.sh.

Usage: python3 -I make_queries.py <out.txt> "<city>:<TYPE>:<from>-<to>" ...
Example:
  python3 -I make_queries.py q.txt "الرياض:ENTITY:81-600" "جدة:OFFICE:121-400" "الخبر:CITIZEN:1-250"
TYPE is CITIZEN (individual brokers), OFFICE or ENTITY.
"""
import sys, urllib.parse as u

out, specs = sys.argv[1], sys.argv[2:]
lines = []
for s in specs:
    city, typ, rng = s.rsplit(':', 2)
    a, b = map(int, rng.split('-'))
    for p in range(a, b + 1):
        lines.append(f"{u.quote(city)} {typ} {p} q{len(lines)}")
open(out, 'w').write('\n'.join(lines) + '\n')
print(len(lines), 'queries')
