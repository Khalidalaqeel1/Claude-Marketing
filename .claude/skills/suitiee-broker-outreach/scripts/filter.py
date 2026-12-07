# usage: python3 -I filter.py all.jsonl sent_phones.txt out.csv
import json,re,csv,sys
src,sentf,outf=sys.argv[1:4]
try: sent=set(l.strip() for l in open(sentf))
except FileNotFoundError: sent=set()
org=re.compile(r'مكتب|مؤسس|شركة|عقار|تسويق|مجموعة|أملاك|املاك|فندق|للاستثمار|قابضة|تطوير|وساطة|وسيط|سويتس|للشقق|شقق|ريزدنس|مخدومة|للوحدات')
badtype=re.compile(r'ارض|أرض|Land|مستودع|Warehouse|محل|Shop|مكتب|Office|حوش|Compound|Farm|مزرعة')
def f(k,d):
    m=re.search(re.escape(k)+r'\s*:\s*([^\n]*)',d); return m.group(1).strip() if m else ''
seen=set();rows={}
for l in open(src):
    try: x=json.loads(l)
    except Exception: continue
    if x['url'] in seen: continue
    seen.add(x['url']); d=x['desc']
    lic=f('صاحب الترخيص',d); emp=f('الموظف المسؤول عن الإعلان',d); ph=re.sub(r'\D','',f('رقم جوال مسؤول الإعلان',d))
    if ph.startswith('966'): ph='0'+ph[3:]
    if len(ph)==9 and ph[0]=='5': ph='0'+ph
    if not re.fullmatch(r'05\d{8}',ph) or ph in sent or ph in rows: continue
    if org.search(lic) or org.search(x.get('seller') or '') or org.search(emp): continue
    typ=f('نوع العقار',d); pur=f('غرض الإعلان',d)
    if badtype.search(typ) or badtype.search(x.get('name') or ''): continue
    furn=bool(re.search(r'مفروش|مؤثث|موثث|يومي|فندقي',(x.get('name') or '')+d))
    rows[ph]=[lic or emp,ph,f('المدينة',d) or x.get('city'),f('الحي',d),typ,'إيجار' if pur in('Rent','إيجار') else ('بيع' if pur in('Sell','بيع') else pur),'نعم' if furn else 'لا',x.get('name'),x['url']]
rs=sorted(rows.values(),key=lambda r:(r[6]!='نعم',r[5]!='إيجار',r[2] or ''))
with open(outf,'w',encoding='utf-8-sig',newline='') as fh:
    w=csv.writer(fh); w.writerow(['الاسم','الجوال','المدينة','الحي','نوع العقار','الغرض','مفروشة','عنوان الإعلان','رابط الإعلان']); w.writerows(rs)
print(len(rs), sum(r[6]=='نعم' for r in rs))
