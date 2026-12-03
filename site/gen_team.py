#!/usr/bin/env python3
"""Teampagina. Iemand toevoegen: zet een regel in FOUNDERS of PARTNERS en draai `python3 gen_team.py && python3 build.py`.
Een foto zet je in assets/img/<bestandsnaam>.jpg en vul je in als derde waarde; zonder foto komen de initialen te staan."""
import os,re,html
S=os.path.dirname(os.path.abspath(__file__))+'/'
# naam, LinkedIn (of ''), foto (naam van het bestand in assets/img zonder extensie, of '')
FOUNDERS=[('Tim Huijsmans','https://www.linkedin.com/in/tim-huijsmans-88b9761a7/','tim'),
          ('Damian Zoetemelk','https://www.linkedin.com/in/damian-zoetemelk-8524091a1/','damian'),
          ('Thimo van Soldt','https://www.linkedin.com/in/thimo-van-soldt-37118b220/','thimo')]
PARTNERS=[('Thomas Posthuma','',''),('Floor Luth','',''),('Joris van Soldt','',''),('Luc Scholler','','')]
LI='<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.9 8.6H3.8V20h3.1V8.6zM5.4 3.6a1.8 1.8 0 100 3.6 1.8 1.8 0 000-3.6zM20.2 13.5c0-3.1-1.7-5.1-4.4-5.1-1.3 0-2.4.6-3 1.5V8.6H9.8V20h3.1v-6.1c0-1.5.8-2.5 2.1-2.5s2 .9 2 2.5V20h3.1z"/></svg>'
T={'nl':dict(bub='Wie zit er achter NXEO?',h1='De mensen die je spreekt.',de='Een klein team. Je werkt direct met de mensen die NXEO bouwen en met de salespartners die je op weg helpen.',
             e1='Oprichters',h2a='Zij bouwen NXEO.',pa='In februari 2026 zijn we begonnen met bouwen.',role_f='Oprichter',
             e2='Salespartners',h2b='Zij helpen je op weg.',pb='Onze salespartners laten je zien of AI jouw bedrijf noemt, en wat NXEO daaraan doet.',role_p='Salespartner',
             h2c='Zelf bij het team?',pc='We zoeken mensen die ondernemers willen helpen om gevonden te worden in AI.',b1='Werken bij NXEO',b2='Meer over NXEO'),
   'en':dict(bub='Who is behind NXEO?',h1='The people you talk to.',de='A small team. You work directly with the people who build NXEO and with the sales partners who help you get started.',
             e1='Founders',h2a='They build NXEO.',pa='We started building in February 2026.',role_f='Founder',
             e2='Sales partners',h2b='They help you get started.',pb='Our sales partners show you whether AI mentions your business, and what NXEO does about it.',role_p='Sales partner',
             h2c='Want to join the team?',pc='We are looking for people who want to help business owners get found in AI.',b1='Careers at NXEO',b2='More about NXEO')}
def ini(n):
    w=n.split(); return (w[0][0]+w[-1][0]).upper()
def page(t):
    f=''.join('<figure><img src="{{%s}}" alt="%s" loading="lazy"><figcaption><div><b>%s</b><span>%s</span></div>%s</figcaption></figure>'%(p,html.escape(n),html.escape(n),t['role_f'],('<a href="%s" target="_blank" rel="noopener" aria-label="LinkedIn %s">%s</a>'%(u,html.escape(n.split()[0]),LI) if u else '')) for n,u,p in FOUNDERS)
    def card(n,u,p):
        av='<img src="{{%s}}" alt="%s" loading="lazy">'%(p,html.escape(n)) if p else '<span aria-hidden="true">%s</span>'%ini(n)
        return '<div class="tm-card" data-reveal><div class="tm-av">%s</div><div class="tm-who"><b>%s</b><span>%s</span></div>%s</div>'%(av,html.escape(n),t['role_p'],('<a class="tm-li" href="%s" target="_blank" rel="noopener" aria-label="LinkedIn %s">%s</a>'%(u,html.escape(n.split()[0]),LI) if u else ''))
    return '''<section class="page" id="page-team">
  <div class="hero hero-c nul-hero wk-hero tm-hero">
    <div class="hero-bg" aria-hidden="true"></div>
    <div class="wrap hero-stack">
      <div class="bubble bubble-blue" aria-hidden="true">%(bub)s</div>
      <h1>%(h1)s<span class="cursor" aria-hidden="true"></span></h1>
      <p class="def">%(de)s</p>
    </div>
  </div>

  <div class="sec">
    <div class="wrap">
      <div class="sec-head center" data-reveal><span class="eyebrow">%(e1)s</span><h2>%(h2a)s</h2><p class="lead">%(pa)s</p></div>
      <div class="ab-trio tm-trio" data-reveal>@@F@@</div>
    </div>
  </div>

  <div class="sec" style="padding-top:0">
    <div class="wrap">
      <div class="sec-head center" data-reveal><span class="eyebrow">%(e2)s</span><h2>%(h2b)s</h2><p class="lead">%(pb)s</p></div>
      <div class="tm-grid">@@P@@</div>
    </div>
  </div>

  <div class="sec" style="padding-top:0">
    <div class="wrap">
      <div class="tm-join" data-reveal><div><h2>%(h2c)s</h2><p>%(pc)s</p></div><div class="tm-btns"><a class="btn btn-blue" href="#werken" data-link>%(b1)s <span class="arr">→</span></a><a class="btn btn-ghost" href="#over" data-link>%(b2)s</a></div></div>
    </div>
  </div>
</section>
'''.replace('@@F@@',f).replace('@@P@@',''.join(card(*x) for x in PARTNERS))%t
if __name__=='__main__':
    for l in T: open(S+'content/%s/team.html'%l,'w').write(page(T[l]))
    print('team: %d oprichters, %d salespartners'%(len(FOUNDERS),len(PARTNERS)))
