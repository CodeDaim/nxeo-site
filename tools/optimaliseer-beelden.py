#!/usr/bin/env python3
"""Maakt van elke png en jpg in site/assets/img een lichte webp ernaast en legt de maten vast.

De bouw (site/build.py) gebruikt daarna vanzelf de webp op de pagina's en zet breedte en hoogte
op elke afbeelding. De png en jpg blijven staan: mails, deelkaarten en bedrijfsdata gebruiken die.
tools/beeldbreedtes.json bevat per afbeelding de breedste weergave op de site (gemeten); ontbreekt een
afbeelding daarin, dan blijft die op volle grootte.
Draai dit na het toevoegen of vervangen van een afbeelding:  python3 tools/optimaliseer-beelden.py
"""
import json, os
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site', 'assets', 'img') + '/'
SKIP = {'og.png', 'favicon.png'}          # deelkaart en favicon blijven png
sizes = {}
try: WIDE = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'beeldbreedtes.json')))
except OSError: WIDE = {}
for f in sorted(os.listdir(D)):
    base, ext = os.path.splitext(f)
    if ext.lower() not in ('.png', '.jpg', '.jpeg', '.webp'): continue
    im = Image.open(D + f)
    if ext.lower() == '.webp':
        sizes.setdefault(base, list(im.size)); continue
    sizes[base] = list(im.size)
    if f in SKIP: continue
    out = D + base + '.webp'
    photo = im.mode == 'RGB'
    w = WIDE.get(base)   # breedste weergave op de site; twee keer zo breed is genoeg voor scherpe schermen
    if w and w * 2 < im.width: im = im.resize((w * 2, max(1, round(im.height * w * 2 / im.width))), Image.LANCZOS)
    im.save(out, 'WEBP', quality=82 if photo else 90, method=6, alpha_quality=100)
    if not photo:   # logo's: verliesvrij is vaak nog lichter, dan nemen we die
        tmp = out + '.tmp'; im.save(tmp, 'WEBP', lossless=True, method=6)
        if os.path.getsize(tmp) < os.path.getsize(out): os.replace(tmp, out)
        else: os.remove(tmp)
    if os.path.getsize(out) >= os.path.getsize(D + f): os.remove(out)   # alleen houden als het echt lichter is
json.dump(sizes, open(D + 'maten.json', 'w'), indent=0, sort_keys=True)
print(len(sizes), 'afbeeldingen,', sum(1 for b in sizes if os.path.exists(D + b + '.webp')), 'met webp')
