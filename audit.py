from pathlib import Path
from lxml import html
from urllib.parse import urlparse
import re, json, sys
OUT=Path(__file__).parent/'dist'; DOMAIN='https://stakecasino.media'; AFF='https://r1wbjhb.com/?p=7dm1'; CLARITY='z3t71hez6o'
errs=[]; pages=[]; titles={};descs={}
for p in OUT.rglob('index.html'):
    rel=p.parent.relative_to(OUT).as_posix()
    if rel=='.' or rel=='404': continue
    t=html.fromstring(p.read_text(encoding='utf-8')); pages.append(p)
    url=DOMAIN+'/'+rel+'/'
    def one(q,label):
        x=t.xpath(q)
        if len(x)!=1: errs.append(f'{rel}: {label} count {len(x)}')
        return x[0] if x else None
    h1=one('//h1','h1'); title=one('//title','title'); md=one('//meta[@name="description"]','description'); can=one('//link[@rel="canonical"]','canonical')
    if title is not None:
        s=(title.text or '').strip(); titles.setdefault(s,[]).append(rel)
        if len(s)<20 or len(s)>115: errs.append(f'{rel}: title length {len(s)}')
    if md is not None:
        s=md.get('content','').strip(); descs.setdefault(s,[]).append(rel)
        if len(s)<80 or len(s)>320: errs.append(f'{rel}: description length {len(s)}')
    if can is not None and can.get('href')!=url: errs.append(f'{rel}: canonical {can.get("href")} != {url}')
    for q,n in [('//meta[@property="og:site_name"]','og:site_name'),('//meta[@property="og:locale"]','og:locale'),('//meta[@property="og:image:width"]','og:image:width'),('//meta[@property="og:image:height"]','og:image:height'),('//meta[@property="og:image:alt"]','og:image:alt'),('//meta[@name="twitter:card"]','twitter:card'),('//meta[@name="twitter:title"]','twitter:title'),('//meta[@name="twitter:description"]','twitter:description'),('//meta[@name="twitter:image"]','twitter:image'),('//script[@type="application/ld+json"]','schema')]: one(q,n)
    raw=p.read_text(encoding='utf-8')
    if CLARITY not in raw: errs.append(f'{rel}: Clarity missing')
    if '—' in t.text_content() or '–' in t.text_content(): errs.append(f'{rel}: long dash')
    if t.xpath('//figcaption'): errs.append(f'{rel}: figcaption present')
    for im in t.xpath('//img'):
        if not (im.get('alt') or '').strip(): errs.append(f'{rel}: empty alt')
        a=im.getparent()
        while a is not None and a.tag!='a': a=a.getparent()
        if a is None or a.get('href')!=AFF: errs.append(f'{rel}: image not affiliate {im.get("src")}')
    # All locale pages must carry full hreflang set; GEO pages have 3 regionals + x-default.
    al=t.xpath('//link[@rel="alternate"]')
    expected=4 if rel in ('en-us','en-ca','en-au') else 18
    if len(al)!=expected: errs.append(f'{rel}: hreflang {len(al)} != {expected}')
for d,name in [(titles,'title'),(descs,'description')]:
    for s,rels in d.items():
        if len(rels)>1: errs.append(f'duplicate {name}: {rels[:4]}')
sm=(OUT/'sitemap.xml').read_text(); locs=re.findall(r'<loc>(.*?)</loc>',sm)
if len(locs)!=428 or len(set(locs))!=428: errs.append(f'sitemap URLs {len(locs)} unique {len(set(locs))}')
if len(pages)!=428: errs.append(f'HTML pages {len(pages)}')
for f in ['google9caaa3450099ab62.html','BingSiteAuth.xml','yandex_c1ec74ce5347d84a.html','b18d9f7a64c34f72a80625d39fd19c21.txt','robots.txt','sitemap.xml']:
    if not (OUT/f).exists(): errs.append('missing '+f)
print(json.dumps({'pages':len(pages),'sitemap_urls':len(locs),'unique_titles':len(titles),'unique_descriptions':len(descs),'errors':len(errs),'sample_errors':errs[:60]},ensure_ascii=False,indent=2))
sys.exit(bool(errs))
