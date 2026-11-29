import sys,re,json
s=sys.stdin.read()
m=re.search(r'data-schema-markup-id="real-estate-agent-profile-([0-9a-f]+)">(.*?)</script>',s,re.S)
if not m: sys.exit(0)
try: d=json.loads(m.group(2))
except Exception: sys.exit(0)
t=re.search(r'<title>([^<]*)',s)
d['_id']=m.group(1); d['_title']=t.group(1) if t else ''
print(json.dumps(d,ensure_ascii=False))
