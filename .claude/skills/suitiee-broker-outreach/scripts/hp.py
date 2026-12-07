import re,json,sys
h=sys.stdin.read()
out=[]
def walk(o):
    if isinstance(o,dict):
        if o.get('@type')=='RealEstateListing': out.append(o)
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
for m in re.finditer(r'<script[^>]*application/ld\+json[^>]*>(.*?)</script>',h,re.S):
    try: walk(json.loads(m.group(1)))
    except Exception: pass
for o in out:
    off=o.get('offers') or {}
    d=o.get('description') or ''
    print(json.dumps({'name':o.get('name'),'seller':(off.get('seller') or {}).get('name'),'city':(off.get('availableAtOrFrom') or {}).get('name'),'url':o.get('url'),'desc':d},ensure_ascii=False))
