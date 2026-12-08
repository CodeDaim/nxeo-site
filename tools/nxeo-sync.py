#!/usr/bin/env python3
"""Haalt de gepubliceerde blogs van nxeo.io op uit het NXEO-platform en zet ze in de site.

  python3 tools/nxeo-sync.py            ophalen, opslaan en de site opnieuw bouwen als er iets veranderd is
  python3 tools/nxeo-sync.py --check    alleen laten zien wat er zou veranderen

De bron is openbaar en geeft alleen gepubliceerde artikelen. Er zijn geen sleutels nodig.
Geeft de bron geen success:true, dan verandert er niets en stopt het script met een fout.
"""
import os,sys,re,json,hashlib,shutil,subprocess,urllib.request
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
sys.path.insert(0,ROOT+'site')
import nxeo_posts as nx
SOURCE=os.environ.get('NXEO_BLOGS_URL','https://cbvmdwpgieepnmqyzghg.supabase.co/functions/v1/openbare-blogs?site=nxeo.io')
MAXIMG=8*1024*1024
EXT={'image/jpeg':'jpg','image/png':'png','image/webp':'webp','image/gif':'gif','image/avif':'avif'}
UA={'User-Agent':'nxeo-site-sync/1.0'}

def get(url,limit=None):
    with urllib.request.urlopen(urllib.request.Request(url,headers=UA),timeout=30) as r:
        data=r.read((limit or 20*1024*1024)+1)
        return data,(r.headers.get('Content-Type') or '').split(';')[0].strip().lower()

def magic(data):
    if data[:3]==b'\xff\xd8\xff': return 'jpg'
    if data[:8]==b'\x89PNG\r\n\x1a\n': return 'png'
    if data[:4]==b'RIFF' and data[8:12]==b'WEBP': return 'webp'
    if data[:6] in (b'GIF87a',b'GIF89a'): return 'gif'
    if data[4:12] in (b'ftypavif',b'ftypavis'): return 'avif'
    return None

def fetch_image(url,store):
    """bewaart de foto lokaal en geeft de bestandsnaam terug, of None als het niet lukt"""
    if not re.match(r'https?://',url or '',re.I): return None
    try: data,ctype=get(url,MAXIMG)
    except Exception as e:
        print('   foto overgeslagen (%s): %s'%(type(e).__name__,url[:90])); return None
    ext=magic(data)
    if not ext or len(data)>MAXIMG or (ctype and ctype not in EXT and ctype!='application/octet-stream'):
        print('   foto overgeslagen (geen bruikbare afbeelding): %s'%url[:90]); return None
    name=hashlib.sha1(data).hexdigest()[:16]+'.'+ext
    store[name]=data
    return name

def light(name,blob,maxw=1600):
    """maakt van een foto een lichte webp van hooguit maxw breed; de maat staat in de naam (stam-BREEDTExHOOGTE.webp),
    zodat de bouw breedte en hoogte kan meegeven zonder de foto te openen. Zonder Pillow of bij een fout: None."""
    try:
        import io
        from PIL import Image
        im=Image.open(io.BytesIO(blob))
        if getattr(im,'is_animated',False): return None
        im=im.convert('RGBA' if im.mode in ('RGBA','LA','P') else 'RGB')
        if im.width>maxw: im=im.resize((maxw,max(1,round(im.height*maxw/im.width))),Image.LANCZOS)
        out=io.BytesIO(); im.save(out,'WEBP',quality=82,method=6)
        if out.tell()>=len(blob): return None
        return '%s-%dx%d.webp'%(name.rsplit('.',1)[0],im.width,im.height),out.getvalue()
    except Exception as e:
        print('   geen lichte versie (%s): %s'%(type(e).__name__,name)); return None

def prepare(post):
    """maakt van een artikel uit de bron het json-bestand en de set foto's voor de site"""
    slug=post.get('slug') or ''
    imgs={}
    body=nx.sanitize(post.get('content_html') or '')
    def swap(m):
        tag=m.group(0); src=re.search(r' src="([^"]*)"',tag)
        name=fetch_image(nx.html.unescape(src.group(1)),imgs) if src else None
        if not name: return ''
        return tag.replace(src.group(0),' src="%s/%s/%s"'%(nx.IMGTOKEN,slug,name))
    body=re.sub(r'<img\b[^>]*>',swap,body)
    body=re.sub(r'<figure>\s*(<figcaption>.*?</figcaption>)?\s*</figure>','',body,flags=re.S)
    lead=fetch_image(post.get('featured_image_url'),imgs) if post.get('featured_image_url') else None
    data=dict(external_id=post.get('external_id'),slug=slug,title=(post.get('title') or '').strip(),content_html=body,
              meta_description=(post.get('meta_description') or '').strip(),image=lead or '',
              tags=[t for t in (post.get('tags') or []) if isinstance(t,str)],published_at=post.get('published_at') or '')
    return data,imgs

def snapshot():
    out={}
    for base in (nx.POSTS,nx.IMG):
        for d,_,fs in os.walk(base):
            for f in fs:
                if f=='.gitkeep': continue
                p=os.path.join(d,f); out[os.path.relpath(p,ROOT)]=hashlib.sha1(open(p,'rb').read()).hexdigest()
    return out

def main():
    check='--check' in sys.argv
    try:
        raw,_=get(SOURCE); feed=json.loads(raw.decode('utf8'))
    except Exception as e:
        sys.exit('FOUT: de bron is niet te lezen (%s). Er is niets veranderd.'%e)
    if not isinstance(feed,dict) or feed.get('success') is not True or not isinstance(feed.get('posts'),list):
        sys.exit('FOUT: de bron gaf geen success:true. Er is niets veranderd.')
    own={f[:-3] for f in os.listdir(ROOT+'site/articles/nl') if f.endswith('.md')}
    want={}
    for post in feed['posts']:
        slug=post.get('slug') if isinstance(post,dict) else None
        if not isinstance(slug,str) or not nx.SLUG.match(slug): print(' overgeslagen, ongeldige slug:',repr(slug)[:60]); continue
        if slug in own: print(' overgeslagen, er staat al een eigen artikel op /nl/blog/%s/'%slug); continue
        if slug in want: print(' overgeslagen, dubbele slug:',slug); continue
        if not (post.get('title') and post.get('content_html') and re.match(r'\d{4}-\d{2}-\d{2}',post.get('published_at') or '')):
            print(' overgeslagen, onvolledig artikel:',slug); continue
        want[slug]=post
    before=snapshot()
    files={}
    for slug,post in sorted(want.items()):
        data,imgs=prepare(post)
        files['site/nxeo/posts/%s.json'%slug]=(json.dumps(data,ensure_ascii=False,indent=1,sort_keys=True)+'\n').encode('utf8')
        for name,blob in imgs.items(): files['site/nxeo/img/%s/%s'%(slug,name)]=blob
        for name,blob in imgs.items():
            for maxw in (1600,800):   # lichte versies voor op de pagina (groot en voor telefoons); het origineel blijft voor zoekmachines en deelkaarten
                lw=light(name,blob,maxw)
                if lw: files['site/nxeo/img/%s/%s'%(slug,lw[0])]=lw[1]
    after={k:hashlib.sha1(v).hexdigest() for k,v in files.items()}
    new=[k for k in after if k not in before]; gone=[k for k in before if k not in after]; changed=[k for k in after if k in before and before[k]!=after[k]]
    print('bron: %d artikelen | nieuw %d, gewijzigd %d, verwijderd %d bestanden'%(len(want),len(new),len(changed),len(gone)))
    if not (new or gone or changed): print('niets veranderd'); return
    if check: 
        for k in new: print(' +',k)
        for k in changed: print(' ~',k)
        for k in gone: print(' -',k)
        return
    for k in gone: os.remove(ROOT+k)
    for k in new+changed:
        os.makedirs(os.path.dirname(ROOT+k),exist_ok=True); open(ROOT+k,'wb').write(files[k])
    for d in os.listdir(nx.IMG):   # lege fotomappen van verwijderde artikelen opruimen
        p=nx.IMG+d
        if os.path.isdir(p) and not os.listdir(p): os.rmdir(p)
    subprocess.run([sys.executable,'build.py'],cwd=ROOT+'site',check=True)
    print('site opnieuw gebouwd')

if __name__=='__main__': main()
