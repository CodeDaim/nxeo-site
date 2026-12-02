"""Blogs uit het NXEO-platform.

tools/nxeo-sync.py haalt de gepubliceerde artikelen op en zet ze als json in
site/nxeo/posts/<slug>.json, met de foto's in site/nxeo/img/<slug>/.
build.py leest ze hier in en bouwt er gewone blogpagina's van.
"""
import os,re,json,html
from html.parser import HTMLParser
S=os.path.dirname(os.path.abspath(__file__))+'/'
POSTS=S+'nxeo/posts/'; IMG=S+'nxeo/img/'
SLUG=re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
IMGTOKEN='@@NXIMG@@'   # build.py zet hier het pad naar assets/img/nxeo/ neer

KEEP={'p','h2','h3','h4','ul','ol','li','strong','em','b','i','u','a','img','blockquote','br','figure','figcaption','table','thead','tbody','tr','th','td','hr','code','pre','sup','sub'}
DROP_WITH_CONTENT={'script','style','iframe','object','embed','noscript','template','svg','math','form','textarea','select','button','head','title'}
VOID={'img','br','hr'}
ATTRS={'a':{'href','title'},'img':{'src','alt','width','height'},'td':{'colspan','rowspan'},'th':{'colspan','rowspan','scope'}}

def safe_url(u,img=False):
    u=(u or '').strip()
    if img: return u if (u.startswith(IMGTOKEN) or re.match(r'https?://',u,re.I)) else ''
    if re.match(r'(https?:|mailto:|tel:|/|#)',u,re.I): return u
    return ''

class _Clean(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.out=[]; self.skip=0; self.open=[]
    def handle_starttag(self,tag,attrs):
        if tag in DROP_WITH_CONTENT: self.skip+=1; return
        if self.skip: return
        if tag=='h1': tag='h2'
        if tag not in KEEP: return
        keep=[]
        for k,v in attrs:
            k=k.lower()
            if k.startswith('on') or k not in ATTRS.get(tag,()): continue
            v=v or ''
            if k in ('href','src'):
                v=safe_url(v,img=(k=='src'))
                if not v:
                    if tag=='img': return
                    continue
            if k in ('width','height','colspan','rowspan') and not re.fullmatch(r'\d{1,5}',v): continue
            keep.append((k,v))
        if tag=='img':
            if not any(k=='src' for k,_ in keep): return
            if not any(k=='alt' for k,_ in keep): keep.append(('alt',''))
            keep.append(('loading','lazy')); keep.append(('decoding','async'))
        if tag=='a':
            if not dict(keep).get('href'): return   # link zonder geldig adres: alleen de tekst blijft staan
            h=dict(keep).get('href','')
            if re.match(r'https?://',h,re.I) and not re.match(r'https?://(www\.)?nxeo\.io(/|$)',h,re.I): keep+=[('target','_blank'),('rel','noopener')]
        self.out.append('<%s%s>'%(tag,''.join(' %s="%s"'%(k,html.escape(v,quote=True)) for k,v in keep)))
        if tag not in VOID: self.open.append(tag)
    def handle_startendtag(self,tag,attrs): self.handle_starttag(tag,attrs)
    def handle_endtag(self,tag):
        if tag in DROP_WITH_CONTENT:
            self.skip=max(0,self.skip-1); return
        if self.skip: return
        if tag=='h1': tag='h2'
        if tag in VOID or tag not in KEEP or tag not in self.open: return
        while self.open:
            t=self.open.pop(); self.out.append('</%s>'%t)
            if t==tag: break
    def handle_data(self,d):
        if not self.skip: self.out.append(html.escape(d,quote=False))
    def result(self):
        while self.open: self.out.append('</%s>'%self.open.pop())
        return ''.join(self.out)

def sanitize(h):
    """alleen gewone opmaak blijft over; script, style, iframe en on*-attributen gaan eruit"""
    p=_Clean(); p.feed(h or ''); p.close()
    return re.sub(r'<p>\s*</p>','',p.result()).strip()

def text_of(h): return ' '.join(html.unescape(re.sub(r'<[^>]+>',' ',h)).split())

def load():
    """alle opgeslagen artikelen, als lijst van dicts in de vorm die build.py gebruikt"""
    posts=[]
    if not os.path.isdir(POSTS): return posts
    for f in sorted(os.listdir(POSTS)):
        if not f.endswith('.json'): continue
        p=json.load(open(POSTS+f,encoding='utf8')); slug=p.get('slug','')
        if not SLUG.match(slug) or slug+'.json'!=f: continue
        body=sanitize(p.get('content_html',''))
        date=(p.get('published_at') or '')[:10]
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}',date) or not p.get('title') or not body: continue
        txt=text_of(body); desc=(p.get('meta_description') or '').strip() or txt[:155]
        tags=[t for t in (p.get('tags') or []) if isinstance(t,str) and t.strip()]
        posts.append(dict(slug=slug,title=p['title'].strip(),description=desc,date=date,published_at=p.get('published_at') or date,
                          tags=tags,html=body,image=p.get('image') or '',words=len(re.findall(r'\w+',txt))))
    return posts
