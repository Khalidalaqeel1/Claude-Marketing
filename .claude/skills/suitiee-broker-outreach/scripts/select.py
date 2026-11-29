"""Select new outreach candidates from crawled Dealapp profiles.

Usage: python3 -I select.py <workdir>
Reads  <workdir>/prof*.jsonl, exclude_emails.txt, exclude_domains.txt (optional), bounced.txt (optional)
Writes <workdir>/cand.json  (sorted by score, each with email/name/org/city/greet/team)
Review the list by eye before sending.
"""
import glob, json, os, re, sys, collections

W = sys.argv[1]

def norm(e):
    e = e.strip().lower(); u, _, d = e.partition('@')
    if d in ('gmail.com', 'googlemail.com'):
        u = u.split('+')[0].replace('.', '')
    return u + '@' + d

def lines(name):
    p = os.path.join(W, name)
    return [l.strip() for l in open(p)] if os.path.exists(p) else []

ex = {norm(l) for l in lines('exclude_emails.txt') + lines('bounced.txt') if '@' in l}
exd = {l.lower() for l in lines('exclude_domains.txt') if l}
FREE = {'gmail.com', 'hotmail.com', 'outlook.com', 'yahoo.com', 'icloud.com', 'live.com', 'outlook.sa',
        'hotmail.co.uk', 'msn.com', 'me.com', 'yahoo.co.uk', 'googlemail.com', 'windowslive.com',
        'yahoo.com.sa', 'hotmail.fr', 'aol.com', 'mail.com', 'ymail.com', 'yandex.com'}
FURN = re.compile('مفروش|يومي|فندقي|استراحات|شاليهات')
RENT = re.compile('تأجير|تاجير|إيجار|ايجار|أملاك|املاك|إدارة العقار|ادارة العقار|إدارة الأملاك')
BADORG = re.compile(r'(مطور|تطوير|مقاول|بنك|مصرف|تمويل|تقييم|مثمن|قابضة|استثمار|فندق|فنادق|جامعة|منصة|'
                    r'hotel|bank|holding|develop|invest|university)', re.I)
BADMAIL = re.compile(r'(gmali|gmaul|gmaail|gmial|gamil\.com|gmai\.com|gmail\.co$|hotmial|hotmal|hotmil|htmail|'
                     r'hormail|icluod|outlok|yaho\.|jmail\.com|\.con$|example|dealapp|deal-app|test@|'
                     r'zozaco|kslaka|^brb@|\.edu\.|^hr@)', re.I)
GENERIC_NAME = re.compile('قسم|المبيعات|خدمة العملاء|الادارة|الإدارة')
TEAM = re.compile('مكتب|مؤسس|شرك|مجموعة|للعقار|العقارية|العقاريه|للتسويق|للخدمات')
DROP = {'آل', 'ال', 'بن', 'ابن', 'أبو', 'ابو', 'بنت', 'عبد', 'أم', 'ام'}

def greet(name):
    n = re.sub(r'[^\w\s]', ' ', name or '').strip()
    if TEAM.search(n):
        return 'السلام عليكم فريق ' + ' '.join(n.split()[:5]) + '،', True
    if not n or re.search(r'[A-Za-z0-9]', n) or re.search(r'(وسيط|مسوق|مكتب$)', n):
        return 'السلام عليكم،', False
    w = n.split()[:3]
    while w and w[-1] in DROP:
        w.pop()
    return ('السلام عليكم ' + ' '.join(w) + '،' if w else 'السلام عليكم،'), False

seen, seen_dom, seen_org, out = set(), set(), set(), []
for f in sorted(glob.glob(os.path.join(W, 'prof*.jsonl'))):
    for l in open(f):
        try:
            d = json.loads(l)
        except Exception:
            continue
        e = (d.get('email') or '').strip()
        if not re.match(r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$', e) or BADMAIL.search(e):
            continue
        n = norm(e); dom = n.split('@')[1]
        if n in ex or n in seen or dom in exd:
            continue
        name = (d.get('name') or '').strip()
        org = ((d.get('worksFor') or {}).get('name') or '').strip()
        desc = d.get('description') or ''
        title = d.get('_title') or ''
        if not name or GENERIC_NAME.search(name):
            continue
        if BADORG.search(name + ' ' + org + ' ' + title) or (BADORG.search(desc) and not RENT.search(desc)):
            continue
        if dom not in FREE:
            if dom in seen_dom:
                continue
            seen_dom.add(dom)
        if org and org in seen_org:
            continue
        if org:
            seen_org.add(org)
        s = (6 if FURN.search(desc) else 0) + (3 if RENT.search(desc) else 0) + (1 if org else 0)
        g, team = greet(name)
        seen.add(n)
        out.append({'email': e, 'name': name, 'org': org,
                    'city': (d.get('address') or {}).get('addressLocality') or '',
                    'score': s, 'greet': g, 'team': team, 'url': d.get('url')})

out.sort(key=lambda x: -x['score'])
json.dump(out, open(os.path.join(W, 'cand.json'), 'w'), ensure_ascii=False, indent=0)
print(len(out), 'candidates', dict(collections.Counter(min(x['score'], 6) for x in out)))
for i, x in enumerate(out[:40]):
    print(i, x['email'], '|', x['greet'], '|', x['org'])
