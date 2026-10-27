from pathlib import Path
from lxml import html
from collections import defaultdict
import re, json, sys

OUT=Path(__file__).parent/'dist'; DOMAIN='https://stakecasino.media'; AFF='https://r1wbjhb.com/?p=7dm1'; CLARITY='z3t71hez6o'
GEO={'en-us':'en-US','en-ca':'en-CA','en-au':'en-AU'}
errs=[]; pages=[]; titles=defaultdict(list); descs=defaultdict(list); h1s=defaultdict(list); canonicals={}; paragraphs=defaultdict(list)

def rel_to_url(rel): return DOMAIN+'/'+rel.strip('/')+'/'

for p in OUT.rglob('index.html'):
    rel=p.parent.relative_to(OUT).as_posix()
    if rel in ('.','404'): continue
    raw=p.read_text(encoding='utf-8'); t=html.fromstring(raw); pages.append((rel,p,t,raw)); url=rel_to_url(rel)
    def one(q,label):
        x=t.xpath(q)
        if len(x)!=1: errs.append(f'{rel}: {label} count {len(x)}')
        return x[0] if x else None
    h1=one('//h1','h1'); title=one('//title','title'); md=one('//meta[@name="description"]','description'); can=one('//link[@rel="canonical"]','canonical')
    if title is not None:
        s=(title.text or '').strip(); titles[s].append(rel)
        if not 20<=len(s)<=115: errs.append(f'{rel}: title length {len(s)}')
    if h1 is not None:
        s=' '.join(h1.text_content().split()); h1s[(t.get('lang'),s)].append(rel)
        if len(s)<8: errs.append(f'{rel}: short h1')
    if md is not None:
        s=md.get('content','').strip(); descs[s].append(rel)
        if not 80<=len(s)<=320: errs.append(f'{rel}: description length {len(s)}')
    if can is not None:
        c=can.get('href'); canonicals[rel]=c
        if c!=url: errs.append(f'{rel}: canonical {c} != {url}')
    for q,n in [('//meta[@property="og:site_name"]','og:site_name'),('//meta[@property="og:locale"]','og:locale'),('//meta[@property="og:image:width"]','og:image:width'),('//meta[@property="og:image:height"]','og:image:height'),('//meta[@property="og:image:alt"]','og:image:alt'),('//meta[@name="twitter:card"]','twitter:card'),('//meta[@name="twitter:title"]','twitter:title'),('//meta[@name="twitter:description"]','twitter:description'),('//meta[@name="twitter:image"]','twitter:image'),('//script[@type="application/ld+json"]','schema')]: one(q,n)
    if CLARITY not in raw: errs.append(f'{rel}: Clarity missing')
    text=' '.join(t.xpath('//body//text()'))
    if '—' in text or '–' in text: errs.append(f'{rel}: long dash')
    if re.search(r'[\U0001F300-\U0001FAFF]',text): errs.append(f'{rel}: emoji')
    if t.xpath('//figcaption'): errs.append(f'{rel}: figcaption present')
    for im in t.xpath('//img'):
        if not (im.get('alt') or '').strip(): errs.append(f'{rel}: empty alt')
        a=im.getparent()
        while a is not None and a.tag!='a': a=a.getparent()
        if a is None or a.get('href')!=AFF: errs.append(f'{rel}: image not affiliate {im.get("src")}')
    for a in t.xpath('//a[@href]'):
        href=a.get('href','')
        if href.startswith('/') and not href.startswith('//'):
            target=OUT/href.strip('/')
            if href.endswith('/'): target=target/'index.html'
            if not target.exists(): errs.append(f'{rel}: broken internal {href}')
    for x in t.xpath('//main//p'):
        s=' '.join(x.text_content().split())
        if len(s)>=100: paragraphs[s].append(rel)

for d,name in [(titles,'title'),(descs,'description'),(h1s,'lang+h1')]:
    for s,rels in d.items():
        if len(rels)>1: errs.append(f'duplicate {name}: {rels[:6]}')

sm=(OUT/'sitemap.xml').read_text(encoding='utf-8'); locs=re.findall(r'<loc>(.*?)</loc>',sm)
if len(locs)!=len(set(locs)): errs.append(f'sitemap duplicates: {len(locs)-len(set(locs))}')
if len(locs)!=len(pages): errs.append(f'sitemap URLs {len(locs)} != HTML pages {len(pages)}')
if set(locs)!={canonicals[r] for r in canonicals}: errs.append('sitemap and canonical sets differ')

geo_stats={}
for code,lang in GEO.items():
    gp=[x for x in pages if x[0]==code or x[0].startswith(code+'/')]
    expected={'','casino','slots','live-casino','originals','sports','bonus','vip','payments','withdrawals','app','login','registration','access','verification','support'}|{f'games/{g}' for g in ['plinko','mines','dice','crash','gates-olympus','sweet-bonanza','blackjack','roulette','crazy-time','ice-fishing']}
    actual={r[len(code):].strip('/') for r,_,_,_ in gp}
    if actual!=expected: errs.append(f'{code}: route set mismatch missing={sorted(expected-actual)} extra={sorted(actual-expected)}')
    words=[]
    for rel,p,t,raw in gp:
        wc=len(re.findall(r"\b[\w'-]+\b",' '.join(t.xpath('//main//text()')))); words.append(wc)
        if wc<650: errs.append(f'{rel}: thin GEO page {wc} words')
        if t.get('lang')!=lang: errs.append(f'{rel}: lang {t.get("lang")} != {lang}')
        al=t.xpath('//link[@rel="alternate"]/@hreflang')
        if set(al)!={'en-US','en-CA','en-AU','x-default'}: errs.append(f'{rel}: regional hreflang {al}')
        if len(t.xpath('//details'))<4: errs.append(f'{rel}: fewer than four FAQs')
        try:
            data=json.loads(t.xpath('//script[@type="application/ld+json"]')[0].text)
            types={x.get('@type') for x in data.get('@graph',[])}
            if not {'WebPage','BreadcrumbList','FAQPage'}<=types: errs.append(f'{rel}: incomplete schema {types}')
        except Exception as exc: errs.append(f'{rel}: invalid schema {exc}')
    geo_stats[code]={'pages':len(gp),'min_words':min(words),'max_words':max(words),'avg_words':round(sum(words)/len(words))}

for s,rels in paragraphs.items():
    georels=[r for r in rels if any(r==g or r.startswith(g+'/') for g in GEO)]
    if len(georels)>1: errs.append(f'duplicate GEO paragraph: {georels[:5]}')

for f in ['google9caaa3450099ab62.html','BingSiteAuth.xml','yandex_c1ec74ce5347d84a.html','b18d9f7a64c34f72a80625d39fd19c21.txt','robots.txt','sitemap.xml','assets/social-us.png','assets/social-ca.png','assets/social-au.png']:
    if not (OUT/f).exists(): errs.append('missing '+f)

result={'pages':len(pages),'sitemap_urls':len(locs),'unique_titles':len(titles),'unique_descriptions':len(descs),'geo':geo_stats,'errors':len(errs),'sample_errors':errs[:80]}
print(json.dumps(result,ensure_ascii=False,indent=2))
sys.exit(bool(errs))
