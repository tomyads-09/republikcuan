# -*- coding: utf-8 -*-
# Ilustrasi datar bergaya Republik Cuan (SVG), dipakai untuk PDF dan halaman web.
NAVY='#0A1B33'; BLUE='#1D4FD8'; ORANGE='#FF8A1E'; GREEN='#22C55E'; LIGHT='#F5F7FB'; SKY='#DCE6FB'; WHITE='#FFFFFF'; SAND='#FFE3C2'
def wrap(inner,bg=SKY,w=400,h=200):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{bg}"/>{inner}</svg>'
def deco(c1=BLUE,c2=ORANGE):
    return (f'<circle cx="35" cy="40" r="26" fill="{c2}" opacity="0.25"/><circle cx="370" cy="165" r="36" fill="{c1}" opacity="0.18"/>'
            f'<circle cx="345" cy="35" r="8" fill="{c2}"/><circle cx="60" cy="170" r="6" fill="{c1}"/>')
def person(x,y,s=1,body=BLUE,skin='#F2C9A0',hair=NAVY):
    return (f'<g transform="translate({x},{y}) scale({s})"><circle cx="0" cy="-34" r="14" fill="{skin}"/><path d="M-14,-38 a14,14 0 0 1 28,0 z" fill="{hair}"/>'
            f'<path d="M-24,30 v-26 a24,22 0 0 1 48,0 v26 z" fill="{body}"/></g>')
def bulb():
    return deco()+(f'<circle cx="200" cy="85" r="50" fill="{ORANGE}"/><circle cx="200" cy="85" r="38" fill="#FFB347"/>'
      f'<rect x="178" y="128" width="44" height="12" rx="4" fill="{NAVY}"/><rect x="183" y="142" width="34" height="10" rx="4" fill="{BLUE}"/><rect x="190" y="154" width="20" height="8" rx="4" fill="{NAVY}"/>'
      f'<path d="M185,92 l15,-22 l15,22" stroke="{WHITE}" stroke-width="5" fill="none" stroke-linecap="round"/>'
      f'<path d="M110,60 l-20,-8 M290,60 l20,-8 M115,115 l-22,6 M285,115 l22,6 M200,18 v-14" stroke="{NAVY}" stroke-width="5" stroke-linecap="round"/>')
def calc():
    keys=''.join(f'<rect x="{150+c*38}" y="{108+r*26}" width="30" height="20" rx="5" fill="{ORANGE if (r,c)==(2,2) else BLUE}"/>' for r in range(3) for c in range(3))
    return deco()+(f'<rect x="140" y="28" width="120" height="160" rx="14" fill="{NAVY}"/><rect x="150" y="40" width="100" height="50" rx="8" fill="{GREEN}"/>'
      f'<text x="240" y="76" font-family="Helvetica-Bold" font-size="26" text-anchor="end" fill="{NAVY}">12.143</text>'+keys+
      f'<circle cx="300" cy="150" r="22" fill="{ORANGE}"/><circle cx="300" cy="150" r="14" fill="#FFB347"/><circle cx="320" cy="172" r="16" fill="{ORANGE}"/><circle cx="320" cy="172" r="9" fill="#FFB347"/>')
def chart():
    bars=''.join(f'<rect x="{110+i*46}" y="{170-h}" width="32" height="{h}" rx="5" fill="{ORANGE if i==5 else GREEN}"/>' for i,h in enumerate([35,60,48,92,78,125]))
    return deco()+bars+f'<path d="M105,128 L180,92 L230,105 L330,45" stroke="{NAVY}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M308,40 L335,42 L328,68" stroke="{NAVY}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="95" y="172" width="250" height="6" rx="3" fill="{NAVY}"/>'
def shop():
    aw=''.join(f'<rect x="{100+i*50}" y="62" width="50" height="34" fill="{ORANGE if i%2==0 else WHITE}"/>' for i in range(4))
    return deco()+(f'<rect x="100" y="96" width="300" height="0" fill="none"/><rect x="108" y="96" width="184" height="84" fill="{WHITE}"/>{aw}'
      f'<rect x="100" y="56" width="200" height="8" rx="3" fill="{NAVY}"/><rect x="130" y="112" width="56" height="68" rx="4" fill="{BLUE}"/><rect x="204" y="112" width="68" height="40" rx="4" fill="{SKY}"/>'
      f'<rect x="100" y="180" width="200" height="8" rx="3" fill="{NAVY}"/><rect x="214" y="124" width="14" height="28" rx="3" fill="{GREEN}"/><rect x="234" y="132" width="14" height="20" rx="3" fill="{ORANGE}"/><rect x="254" y="128" width="12" height="24" rx="3" fill="{BLUE}"/>'
      +person(340,150,0.9,GREEN))
def people():
    return deco()+(f'<path d="M130,120 Q200,40 270,120" stroke="{NAVY}" stroke-width="5" fill="none" stroke-dasharray="2 9" stroke-linecap="round"/>'
      +person(120,130,1.1,BLUE)+person(200,115,1.3,ORANGE,'#E8B58A')+person(280,130,1.1,GREEN,'#F2C9A0')+
      f'<rect x="95" y="168" width="210" height="8" rx="4" fill="{NAVY}"/><circle cx="200" cy="40" r="16" fill="{WHITE}" stroke="{NAVY}" stroke-width="4"/><path d="M193,40 l5,6 l10,-12" stroke="{GREEN}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
def megaphone():
    return deco()+(f'<path d="M110,95 L250,45 L250,155 L110,125 Z" fill="{ORANGE}"/><rect x="85" y="92" width="40" height="36" rx="8" fill="{NAVY}"/><rect x="115" y="128" width="24" height="42" rx="6" fill="{BLUE}"/>'
      f'<path d="M275,80 q22,20 0,40 M292,65 q34,35 0,70 M309,50 q46,50 0,100" stroke="{NAVY}" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="250" cy="100" r="10" fill="{WHITE}"/>')
def phone():
    return deco()+(f'<rect x="150" y="14" width="100" height="176" rx="16" fill="{NAVY}"/><rect x="159" y="30" width="82" height="140" rx="6" fill="{WHITE}"/>'
      f'<rect x="166" y="40" width="46" height="16" rx="8" fill="{SKY}"/><rect x="190" y="62" width="44" height="16" rx="8" fill="{GREEN}"/><rect x="166" y="84" width="54" height="16" rx="8" fill="{SKY}"/><rect x="180" y="106" width="54" height="16" rx="8" fill="{GREEN}"/>'
      f'<rect x="166" y="136" width="68" height="22" rx="11" fill="{ORANGE}"/><circle cx="200" cy="180" r="4" fill="{WHITE}"/>'
      f'<path d="M270,70 h60 a10,10 0 0 1 10,10 v26 a10,10 0 0 1 -10,10 h-34 l-14,14 v-14 h-12 a10,10 0 0 1 -10,-10 v-26 a10,10 0 0 1 10,-10 z" fill="{BLUE}"/><circle cx="288" cy="93" r="4" fill="{WHITE}"/><circle cx="305" cy="93" r="4" fill="{WHITE}"/><circle cx="322" cy="93" r="4" fill="{WHITE}"/>')
def checklist():
    rows=''.join(f'<rect x="165" y="{52+i*34}" width="18" height="18" rx="4" fill="{WHITE}" stroke="{NAVY}" stroke-width="3"/><path d="M168,{61+i*34} l5,5 l9,-11" stroke="{GREEN}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/><rect x="192" y="{57+i*34}" width="{[84,70,92,60][i]}" height="8" rx="4" fill="{SKY}"/>' for i in range(4))
    return deco()+f'<rect x="145" y="22" width="150" height="166" rx="12" fill="{NAVY}"/><rect x="154" y="36" width="132" height="142" rx="6" fill="{WHITE}"/><rect x="190" y="14" width="60" height="24" rx="8" fill="{ORANGE}"/>'+rows
def target():
    return deco()+(f'<circle cx="190" cy="100" r="76" fill="{NAVY}"/><circle cx="190" cy="100" r="58" fill="{WHITE}"/><circle cx="190" cy="100" r="40" fill="{BLUE}"/><circle cx="190" cy="100" r="22" fill="{WHITE}"/><circle cx="190" cy="100" r="10" fill="{ORANGE}"/>'
      f'<path d="M190,100 L300,24" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/><path d="M280,18 l30,-6 l-6,30 z" fill="{ORANGE}"/><path d="M300,24 l16,-16 M296,34 l18,-10" stroke="{NAVY}" stroke-width="4" stroke-linecap="round"/>')
def wallet():
    return deco()+(f'<rect x="110" y="62" width="180" height="110" rx="16" fill="{BLUE}"/><rect x="110" y="62" width="180" height="26" rx="12" fill="{NAVY}"/><rect x="236" y="104" width="70" height="40" rx="12" fill="{ORANGE}"/><circle cx="256" cy="124" r="7" fill="{WHITE}"/>'
      f'<circle cx="150" cy="38" r="24" fill="{ORANGE}"/><circle cx="150" cy="38" r="15" fill="#FFB347"/><circle cx="206" cy="28" r="20" fill="{GREEN}"/><circle cx="206" cy="28" r="12" fill="#86EFAC"/><circle cx="256" cy="40" r="16" fill="{ORANGE}"/>')
def roadmap():
    return deco()+(f'<path d="M50,160 C120,160 110,100 190,100 C270,100 250,50 350,50" stroke="{NAVY}" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M50,160 C120,160 110,100 190,100 C270,100 250,50 350,50" stroke="{WHITE}" stroke-width="3" fill="none" stroke-dasharray="10 12" stroke-linecap="round"/>'
      f'<circle cx="50" cy="160" r="12" fill="{GREEN}"/><circle cx="190" cy="100" r="12" fill="{ORANGE}"/><rect x="346" y="14" width="5" height="40" fill="{NAVY}"/><path d="M351,14 l34,12 l-34,12 z" fill="{ORANGE}"/>'
      f'<text x="50" y="190" font-family="Helvetica-Bold" font-size="13" text-anchor="middle" fill="{NAVY}">Hari 1</text><text x="190" y="132" font-family="Helvetica-Bold" font-size="13" text-anchor="middle" fill="{NAVY}">Hari 15</text><text x="350" y="78" font-family="Helvetica-Bold" font-size="13" text-anchor="middle" fill="{NAVY}">Hari 30</text>')
def agreement():
    lines=''.join(f'<rect x="150" y="{58+i*22}" width="{[100,84,96,70][i]}" height="7" rx="3" fill="{SKY}"/>' for i in range(4))
    return deco()+(f'<rect x="130" y="18" width="140" height="170" rx="10" fill="{WHITE}" stroke="{NAVY}" stroke-width="4"/><rect x="150" y="34" width="70" height="10" rx="4" fill="{NAVY}"/>'+lines+
      f'<path d="M150,160 q16,-18 30,0 t30,0" stroke="{BLUE}" stroke-width="4" fill="none" stroke-linecap="round"/><circle cx="246" cy="156" r="18" fill="{ORANGE}"/><circle cx="246" cy="156" r="10" fill="#FFB347"/>'
      f'<path d="M300,60 l40,40 l-12,12 l-40,-40 z" fill="{BLUE}"/><path d="M300,60 l12,-12 l12,12 l-12,12 z" fill="{NAVY}"/>')
def stock():
    box=lambda x,y,c:f'<rect x="{x}" y="{y}" width="64" height="48" rx="4" fill="{c}"/><rect x="{x}" y="{y}" width="64" height="10" fill="{NAVY}" opacity="0.2"/><rect x="{x+22}" y="{y+16}" width="20" height="8" rx="2" fill="{WHITE}"/>'
    return deco()+box(110,120,ORANGE)+box(178,120,BLUE)+box(246,120,GREEN)+box(144,70,BLUE)+box(212,70,ORANGE)+box(178,22,GREEN)+f'<rect x="96" y="172" width="230" height="8" rx="4" fill="{NAVY}"/>'
ILL={'bulb':bulb,'calc':calc,'chart':chart,'shop':shop,'people':people,'megaphone':megaphone,'phone':phone,'checklist':checklist,'target':target,'wallet':wallet,'roadmap':roadmap,'agreement':agreement,'stock':stock}
BG={'bulb':SAND,'calc':SKY,'chart':'#E4F7EA','shop':SAND,'people':SKY,'megaphone':SAND,'phone':SKY,'checklist':'#E4F7EA','target':SKY,'wallet':SAND,'roadmap':'#E4F7EA','agreement':SKY,'stock':SAND}
def svg(name): return wrap(ILL[name](),BG[name])
if __name__=='__main__':
    from svglib.svglib import svg2rlg; from reportlab.graphics import renderPM
    import io,os
    os.makedirs('/home/claude/ilprev',exist_ok=True)
    for n in ILL:
        open(f'/home/claude/ilprev/{n}.svg','w').write(svg(n))
    print(len(ILL),'ilustrasi')
