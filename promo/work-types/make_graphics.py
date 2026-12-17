import os, sys
OUT = sys.argv[1]
N,A,P,L,W,R,G = '#1d2735','#f0405a','#ff7a8c','#f6f5f3','#ffffff','#d42a47','#e6e8ec'

def star(x,y,s,c):
    return f'<path d="M{x} {y-s} Q{x+s*.18} {y-s*.18} {x+s} {y} Q{x+s*.18} {y+s*.18} {x} {y+s} Q{x-s*.18} {y+s*.18} {x-s} {y} Q{x-s*.18} {y-s*.18} {x} {y-s}Z" fill="{c}"/>'

def lines(x,y,ws,c,h=18,gap=34):
    return ''.join(f'<rect x="{x}" y="{y+i*gap}" width="{w}" height="{h}" rx="{h/2}" fill="{c}"/>' for i,w in enumerate(ws))

def motion(k,p,i):
    s=f'<rect x="200" y="150" width="680" height="420" rx="28" fill="{p}" stroke="{k}" stroke-width="12"/>'
    s+=f'<rect x="236" y="186" width="608" height="300" rx="14" fill="{N}"/>'
    s+=f'<circle cx="540" cy="336" r="78" fill="{A}"/><path d="M515 296 L585 336 L515 376Z" fill="{W}"/>'
    s+=f'<rect x="236" y="512" width="608" height="20" rx="10" fill="{G}"/><rect x="236" y="512" width="370" height="20" rx="10" fill="{A}"/><circle cx="606" cy="522" r="20" fill="{W}" stroke="{k}" stroke-width="8"/>'
    s+=''.join(f'<rect x="{90+j*14}" y="{300+j*60}" width="{80-j*20}" height="14" rx="7" fill="{P}"/>' for j in range(3))
    s+=f'<circle cx="910" cy="190" r="34" fill="{P}"/><path d="M820 300 Q860 150 910 190" fill="none" stroke="{P}" stroke-width="8" stroke-dasharray="4 18" stroke-linecap="round"/>'
    return s

def web(k,p,i):
    s=f'<rect x="170" y="140" width="740" height="470" rx="26" fill="{p}" stroke="{k}" stroke-width="12"/>'
    s+=f'<path d="M170 210 H910" stroke="{k}" stroke-width="12"/>'+''.join(f'<circle cx="{215+j*38}" cy="175" r="11" fill="{c}"/>' for j,c in enumerate([A,P,G]))
    s+=f'<rect x="210" y="240" width="660" height="180" rx="10" fill="{N}"/>'+lines(250,290,[260,190],W,26,44)+f'<rect x="250" y="376" width="130" height="24" rx="12" fill="{A}"/>'
    s+=f'<rect x="680" y="262" width="160" height="136" rx="8" fill="{P}"/>'
    s+=''.join(f'<rect x="{210+j*228}" y="450" width="204" height="120" rx="10" fill="{G}"/>' for j in range(3))
    s+=f'<path d="M760 500 L760 640 L795 605 L822 662 L846 650 L820 595 L868 592Z" fill="{W}" stroke="{N}" stroke-width="10" stroke-linejoin="round"/>'
    return s

def decks(k,p,i):
    s=f'<g transform="rotate(-9 540 380)"><rect x="230" y="190" width="600" height="340" rx="18" fill="{P}" stroke="{k}" stroke-width="12"/></g>'
    s+=f'<g transform="rotate(6 540 380)"><rect x="230" y="190" width="600" height="340" rx="18" fill="{N if p==W and k==N else A}" stroke="{k}" stroke-width="12"/></g>'
    s+=f'<rect x="230" y="210" width="600" height="340" rx="18" fill="{p}" stroke="{k}" stroke-width="12"/>'
    s+=lines(280,256,[240,150],N,26,42)
    s+=''.join(f'<rect x="{560+j*62}" y="{500-h}" width="44" height="{h}" rx="6" fill="{c}"/>' for j,(h,c) in enumerate([(90,P),(140,P),(200,A),(250,A)]))
    s+=f'<path d="M280 500 H520" stroke="{G}" stroke-width="12" stroke-linecap="round"/><path d="M280 460 H460" stroke="{G}" stroke-width="12" stroke-linecap="round"/>'
    return s

def brand(k,p,i):
    s=f'<circle cx="420" cy="350" r="210" fill="{p}" stroke="{k}" stroke-width="12"/>'
    s+=f'<circle cx="420" cy="350" r="160" fill="none" stroke="{A}" stroke-width="10" stroke-dasharray="2 22" stroke-linecap="round"/>'
    s+=star(420,350,110,A)+star(520,250,30,P)
    s+=''.join(f'<rect x="700" y="{170+j*130}" width="180" height="110" rx="18" fill="{c}" stroke="{k}" stroke-width="{10 if c in (W,L) else 0}"/>' for j,c in enumerate([N if k==N else W,A,P]))
    return s

def app(k,p,i):
    s=f'<rect x="380" y="110" width="320" height="560" rx="48" fill="{p}" stroke="{k}" stroke-width="12"/>'
    s+=f'<rect x="490" y="134" width="100" height="16" rx="8" fill="{k}"/>'
    s+=f'<rect x="414" y="176" width="252" height="150" rx="16" fill="{N}"/>'
    s+=f'<path d="M434 196 h90 v60 h-90z M534 196 h112 v110 h-112z M434 266 h90 v40 h-90z" fill="none" stroke="{P}" stroke-width="6"/>'
    s+=''.join(f'<rect x="414" y="{346+j*86}" width="252" height="70" rx="14" fill="{G}"/><circle cx="450" cy="{381+j*86}" r="18" fill="{c}"/>'+lines(482,373+j*86,[150],N,14) for j,c in enumerate([A,P,A]))
    s+=f'<rect x="740" y="250" width="170" height="110" rx="20" fill="{A}"/>'+lines(766,280,[118,80],W,16,32)
    s+=f'<rect x="170" y="420" width="170" height="110" rx="20" fill="{P}"/>'+lines(196,450,[118,70],W,16,32)
    return s

def campaign(k,p,i):
    s=f'<path d="M250 300 L620 170 L620 580 L250 450Z" fill="{p}" stroke="{k}" stroke-width="12" stroke-linejoin="round"/>'
    s+=f'<rect x="170" y="290" width="100" height="170" rx="20" fill="{A}" stroke="{k}" stroke-width="12"/>'
    s+=f'<path d="M270 450 L320 600 L390 600 L350 470" fill="{P}" stroke="{k}" stroke-width="12" stroke-linejoin="round"/>'
    s+=f'<ellipse cx="620" cy="375" rx="40" ry="205" fill="{N if k==N else W}" stroke="{k}" stroke-width="12"/>'
    s+=''.join(f'<path d="M{700} {375+d} L{820+abs(d)*.2} {375+d*1.6}" stroke="{c}" stroke-width="18" stroke-linecap="round"/>' for d,c in [(-120,P),(0,A),(120,P)])
    s+=star(880,200,40,A)
    return s

def report(k,p,i):
    s=f'<g transform="rotate(-7 470 380)"><rect x="300" y="140" width="340" height="460" rx="14" fill="{P}" stroke="{k}" stroke-width="12"/></g>'
    s+=f'<rect x="420" y="130" width="360" height="480" rx="14" fill="{p}" stroke="{k}" stroke-width="12"/>'
    s+=f'<rect x="420" y="130" width="360" height="110" rx="14" fill="{N}"/><rect x="420" y="200" width="360" height="40" fill="{N}"/>'+lines(452,168,[200],W,22)
    s+=f'<circle cx="530" cy="360" r="70" fill="none" stroke="{G}" stroke-width="34"/><circle cx="530" cy="360" r="70" fill="none" stroke="{A}" stroke-width="34" stroke-dasharray="290 440" transform="rotate(-90 530 360)"/>'
    s+=lines(630,320,[110,80,100],N,14,30)+lines(452,470,[290,250,280,180],G,14,30)
    return s

def ipdf(k,p,i):
    s=f'<rect x="210" y="130" width="660" height="480" rx="40" fill="{N if k==N else W}" stroke="{k}" stroke-width="12"/>'
    s+=f'<rect x="250" y="170" width="580" height="400" rx="12" fill="{p if p!=N else W}"/>'
    s+=''.join(f'<rect x="{270+j*112}" y="190" width="100" height="36" rx="18" fill="{A if j==1 else G}"/>' for j in range(5))
    s+=f'<rect x="270" y="250" width="250" height="290" rx="10" fill="{P}"/>'+lines(545,260,[250,200,230],N,18,36)+lines(545,380,[250,210],G,14,30)
    s+=f'<rect x="545" y="470" width="150" height="46" rx="23" fill="{A}"/>'
    s+=''.join(f'<circle cx="640" cy="495" r="{r}" fill="none" stroke="{A}" stroke-width="6" opacity="{o}"/>' for r,o in [(60,.6),(95,.3)])
    s+=f'<path d="M640 500 v-60 a20 20 0 0 1 40 0 v50 l40 -8 a24 24 0 0 1 26 30 l-20 90 h-90 l-40 -60 a20 20 0 0 1 32 -26z" fill="{W}" stroke="{N}" stroke-width="10" stroke-linejoin="round"/>'
    return s

def social(k,p,i):
    s=f'<rect x="250" y="130" width="400" height="500" rx="26" fill="{p}" stroke="{k}" stroke-width="12"/>'
    s+=f'<circle cx="300" cy="180" r="24" fill="{A}"/>'+lines(340,172,[150],N,16)
    s+=f'<rect x="250" y="226" width="400" height="300" fill="{N}"/><circle cx="450" cy="376" r="90" fill="{P}"/>'+star(450,376,50,W)
    s+=f'<path d="M296 580 c-14-16-40-4-30 16 l30 28 l30-28 c10-20-16-32-30-16z" fill="{A}"/>'+lines(350,570,[120],G,16)
    s+=f'<path d="M700 220 h200 a26 26 0 0 1 26 26 v110 a26 26 0 0 1 -26 26 h-140 l-50 40 v-40 h-10 a26 26 0 0 1 -26 -26 v-110 a26 26 0 0 1 26 -26z" fill="{A}"/>'+lines(724,262,[150,100],W,18,36)
    s+=f'<circle cx="650" cy="130" r="46" fill="{A}" stroke="{k if k==W else W}" stroke-width="10"/><text x="650" y="148" text-anchor="middle" font-family="Urbanist,sans-serif" font-weight="700" font-size="52" fill="{W}">9</text>'
    return s

def email(k,p,i):
    s=f'<rect x="300" y="100" width="480" height="380" rx="16" fill="{p if p!=N else W}" stroke="{k}" stroke-width="12"/>'
    s+=f'<rect x="300" y="100" width="480" height="90" rx="16" fill="{A}"/><rect x="300" y="160" width="480" height="30" fill="{A}"/>'+lines(340,134,[160],W,22)
    s+=lines(340,220,[380,300,340],G,16,32)+f'<rect x="340" y="330" width="170" height="50" rx="25" fill="{N}"/>'
    s+=f'<path d="M210 330 L540 560 L870 330 V640 a20 20 0 0 1 -20 20 H230 a20 20 0 0 1 -20 -20Z" fill="{P}" stroke="{k}" stroke-width="12" stroke-linejoin="round"/>'
    s+=f'<path d="M210 650 L460 480 M870 650 L620 480" stroke="{k}" stroke-width="12" stroke-linecap="round"/>'
    s+=star(880,180,42,A)
    return s

def poster(k,p,i):
    s=f'<rect x="330" y="110" width="420" height="560" rx="10" fill="{p}" stroke="{k}" stroke-width="12"/>'
    s+=f'<rect x="366" y="146" width="348" height="420" fill="{N}"/>'
    s+=f'<circle cx="560" cy="330" r="120" fill="{A}"/><circle cx="470" cy="420" r="80" fill="{P}" opacity=".9"/><rect x="560" y="380" width="120" height="150" fill="{W}" opacity=".15"/>'
    s+=star(640,210,34,W)+lines(366,592,[230,150],N if p!=N else W,18,32)
    s+=f'<circle cx="540" cy="110" r="22" fill="{A}" stroke="{k}" stroke-width="8"/>'
    s+=f'<rect x="170" y="300" width="120" height="170" rx="8" fill="{P}" stroke="{k}" stroke-width="10" transform="rotate(-10 230 385)"/>'
    s+=f'<rect x="800" y="330" width="120" height="170" rx="8" fill="{A}" stroke="{k}" stroke-width="10" transform="rotate(8 860 415)"/>'
    return s

def books(k,p,i):
    s=f'<g transform="rotate(12 700 420)"><rect x="600" y="180" width="250" height="380" rx="10" fill="{P}" stroke="{k}" stroke-width="12"/>'+lines(640,460,[170,120],W,18,34)+'</g>'
    s+=f'<rect x="270" y="130" width="330" height="480" rx="10" fill="{N}" stroke="{k}" stroke-width="12"/>'
    s+=f'<rect x="270" y="130" width="40" height="480" fill="{A}"/>'
    s+=f'<circle cx="455" cy="300" r="84" fill="{P}"/><circle cx="490" cy="276" r="74" fill="{N}"/>'+star(380,220,18,W)+star(530,380,12,W)
    s+=lines(345,450,[200,150],W,22,40)+lines(345,550,[110],P,14)
    s+=f'<path d="M560 130 v80 l22 -18 l22 18 v-80" fill="{A}"/>'
    return s

T=[('motion','Motion','Graphics',motion),('web','Web','Design',web),('decks','Pitch','Decks',decks),('brand','Brand','& Logos',brand),
   ('app','App','Design',app),('campaign','Campaign','Ads',campaign),('report','Reports','& Docs',report),('ipdf','Interactive','PDFs',ipdf),
   ('social','Social','Media',social),('email','Email','Campaigns',email),('poster','Posters','& Print',poster),('books','Book','Covers',books)]

def tile(i,key,a,b,fn,font=''):
    dark=i%2==1
    bg=N if dark else L; k=W if dark else N; p=W if dark else W
    la=P if dark else R; lb=W if dark else N
    deco=''
    if dark:
        import random; r=random.Random(i)
        deco=''.join(f'<circle cx="{r.randint(0,1080)}" cy="{r.randint(0,1080)}" r="{r.choice([3,4,6,9])}" fill="{r.choice([P,W,A])}" opacity="{r.choice([.25,.4,.6])}"/>' for _ in range(60))
        deco+=f'<circle cx="1000" cy="1040" r="380" fill="{A}" opacity=".18"/><circle cx="80" cy="60" r="260" fill="{P}" opacity=".08"/>'
    else:
        deco=f'<circle cx="1010" cy="70" r="160" fill="{P}" opacity=".18"/>'
    fs=104 if len(a)<10 else 92
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" width="1080" height="1080">{font}<rect width="1080" height="1080" fill="{bg}"/>{deco}<g transform="translate(0 40)">{fn(k,p,i)}</g>
<text font-family="Urbanist,system-ui,sans-serif" text-transform="uppercase" font-size="{fs}" letter-spacing="-1"><tspan x="96" y="860" font-weight="300" fill="{la}">{a.upper()}</tspan><tspan x="96" y="{860+fs*.95:.0f}" font-weight="700" fill="{lb}">{b.upper().replace("&","&amp;")}</tspan></text>
<text x="984" y="996" text-anchor="end" font-family="Urbanist,system-ui,sans-serif" font-weight="700" font-size="26" letter-spacing="2" fill="{A}">MATT MABIN</text></svg>'''

import json
meta=[]
for i,(key,a,b,fn) in enumerate(T):
    open(f'{OUT}/svg/{key}.svg','w').write(tile(i,key,a,b,fn))
    meta.append({'key':key,'a':a,'b':b})
json.dump(meta,open(f'{OUT}/meta.json','w'))

# ---- exploded views ----
import re
def split_top(svg):
    out=[];depth=0;start=None
    for m in re.finditer(r'<(/?)(\w+)[^>]*?(/?)>',svg):
        close,tag,selfc=m.group(1),m.group(2),m.group(3)
        if depth==0 and not close: start=m.start()
        if close: depth-=1
        elif not selfc: depth+=1
        if depth==0: out.append(svg[start:m.end()])
    return out

def exploded(i,key,a,b,fn):
    dark=i%2==1
    bg=N if dark else L; k=W if dark else N; p=W
    els=split_top(fn(k,p,i))
    n=4 if len(els)>=8 else 3
    per=-(-len(els)//n)
    layers=[els[j*per:(j+1)*per] for j in range(n)]
    layers=[l for l in layers if l]
    gap=150
    iso='matrix(0.866 0.5 -0.866 0.5 0 0)'
    plate=f'<rect x="120" y="70" width="840" height="620" rx="30" fill="{W}" fill-opacity="{.22 if not dark else .07}" stroke="{P}" stroke-width="4" stroke-dasharray="14 12"/>'
    tot=(len(layers)-1)*gap
    g=''
    # guide lines at plate corners
    cs=[(120,70),(960,70),(120,690),(960,690)]
    def isoP(x,y,dy):
        x-=540;y-=380
        return (540+0.866*x-0.866*y)*0.6+540*(1-0.6), (380+0.5*x+0.5*y)*0.6+540*(1-0.6)+dy
    for (cx,cy) in cs:
        x1,y1=isoP(cx,cy,tot/2); x2,y2=isoP(cx,cy,-tot/2)
        g+=f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{P}" stroke-width="3" stroke-dasharray="6 10" opacity=".8"/>'
    for j,l in enumerate(layers):
        dy=tot/2-j*gap
        g+=f'<g transform="translate(0 {dy:.0f}) translate(540 540) scale(0.6) translate(-540 -540) translate(540 380) {iso} translate(-540 -380)">{plate if j==0 or True else ""}{"".join(l)}</g>'
    deco=f'<circle cx="1010" cy="70" r="160" fill="{P}" opacity=".18"/>' if not dark else f'<circle cx="1000" cy="1040" r="380" fill="{A}" opacity=".18"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" width="1080" height="1080"><rect width="1080" height="1080" fill="{bg}"/>{deco}<g transform="translate(20 70)">{g}</g></svg>'

os.makedirs(f'{OUT}/exploded',exist_ok=True)
for i,(key,a,b,fn) in enumerate(T):
    open(f'{OUT}/exploded/{key}.svg','w').write(exploded(i,key,a,b,fn))
