# -*- coding: utf-8 -*-
import re,io,sys,os
sys.path.insert(0,os.path.dirname(__file__))
import ill
from reportlab.lib.pagesizes import A5
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT,TA_CENTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate,PageTemplate,Frame,Paragraph,Spacer,PageBreak,Table,TableStyle,ListFlowable,ListItem,Flowable,KeepTogether,CondPageBreak
from svglib.svglib import svg2rlg
FD='/usr/share/fonts/truetype/google-fonts/'
for n,f in [('Poppins','Regular'),('Poppins-Bold','Bold'),('Poppins-Italic','Italic'),('Poppins-BoldItalic','BoldItalic'),('Poppins-Medium','Medium'),('Poppins-Light','Light')]:
    pdfmetrics.registerFont(TTFont(n,FD+f'Poppins-{f}.ttf'))
pdfmetrics.registerFontFamily('Poppins',normal='Poppins',bold='Poppins-Bold',italic='Poppins-Italic',boldItalic='Poppins-BoldItalic')
NAVY=colors.HexColor('#0A1B33'); BLUE=colors.HexColor('#1D4FD8'); ORANGE=colors.HexColor('#FF8A1E'); INK=colors.HexColor('#243044'); MUTED=colors.HexColor('#6B7A90'); LIGHT=colors.HexColor('#F5F7FB'); LINE=colors.HexColor('#D5DBE6')
PW,PH=A5; MX=34; MT=38; MB=46; FW=PW-2*MX
body=ParagraphStyle('b',fontName='Poppins',fontSize=9.4,leading=14.4,textColor=INK,spaceAfter=6,alignment=TA_LEFT)
h3=ParagraphStyle('h3',parent=body,fontName='Poppins-Bold',fontSize=11,leading=14,textColor=BLUE,spaceBefore=8,spaceAfter=3,keepWithNext=1)
cell=ParagraphStyle('c',parent=body,fontSize=8.2,leading=11,spaceAfter=0)
cellh=ParagraphStyle('ch',parent=cell,fontName='Poppins-Bold',textColor=colors.white)
def fx(t):
    t=t.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
    return re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
def P(t,st=body): return Paragraph(fx(t),st)
def draw_svg(c,name,x,y,w,radius=10):
    d=svg2rlg_cache(name); s=w/d.width; h=d.height*s
    c.saveState(); p=c.beginPath(); p.roundRect(x,y,w,h,radius); c.clipPath(p,stroke=0,fill=0)
    c.translate(x,y); c.scale(s,s)
    from reportlab.graphics import renderPDF
    renderPDF.draw(d,c,0,0); c.restoreState(); return h
_cache={}
def svg2rlg_cache(name):
    if name not in _cache:
        open('/tmp/_ill.svg','w').write(ill.svg(name)); _cache[name]=svg2rlg('/tmp/_ill.svg')
    return _cache[name]
class Banner(Flowable):
    def __init__(s,name,label,title,key=None): super().__init__(); s.name=name; s.label=label; s.title=title; s.key=key or title; s.h=0
    def wrap(s,aw,ah):
        from reportlab.lib.utils import simpleSplit
        d=svg2rlg_cache(s.name); s.w=aw; s.ih=d.height*aw/d.width; s.nl=len(simpleSplit(s.title,'Poppins-Bold',17,aw)[:3]); s.h=s.ih+(36 if s.label else 22)+22*s.nl+8; return aw,s.h
    def draw(s):
        c=s.canv; draw_svg(c,s.name,0,s.h-s.ih,s.w,12)
        y=s.h-s.ih-24
        if s.label:
            c.setFont('Poppins-Medium',8.5); c.setFillColor(ORANGE); c.drawString(0,y,s.label.upper())
            y-=8
        from reportlab.lib.utils import simpleSplit
        c.setFont('Poppins-Bold',17); c.setFillColor(NAVY)
        for ln in simpleSplit(s.title,'Poppins-Bold',17,s.w)[:3]:
            y-=21; c.drawString(0,y,ln)
class MiniIll(Flowable):
    def __init__(s,name,frac=0.62): super().__init__(); s.name=name; s.frac=frac
    def wrap(s,aw,ah):
        d=svg2rlg_cache(s.name); s.w=aw*s.frac; s.h=d.height*s.w/d.width; s.aw=aw; return aw,s.h+8
    def draw(s): draw_svg(s.canv,s.name,(s.aw-s.w)/2,4,s.w,10)
def box(text,kind='tip'):
    lab={'tip':'TIPS','case':'STUDI KASUS (ILUSTRASI)','warn':'PERHATIAN','note':'CATATAN'}[kind]
    bg={'tip':'#FFF4E5','case':'#E9F0FE','warn':'#FDECEC','note':'#EEF2FA'}[kind]; bar={'tip':ORANGE,'case':BLUE,'warn':colors.HexColor('#D64545'),'note':NAVY}[kind]
    lst=ParagraphStyle('l',parent=cell,fontName='Poppins-Bold',fontSize=7.4,textColor=bar,spaceAfter=2)
    t=Table([[ [Paragraph(lab,lst),P(text,ParagraphStyle('tb',parent=body,fontSize=8.9,leading=13.4,spaceAfter=0))] ]],colWidths=[FW])
    t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,-1),colors.HexColor(bg)),('LINEBEFORE',(0,0),(0,-1),3,bar),('LEFTPADDING',(0,0),(-1,-1),10),('RIGHTPADDING',(0,0),(-1,-1),9),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),8)]))
    return [t,Spacer(1,8)]
def table(head,rows):
    n=len(head); wide=max(len(str(r[0])) for r in rows+[head]) if rows else 10
    cw=[FW/n]*n
    if n==2: cw=[FW*0.36,FW*0.64]
    data=[[Paragraph(fx(h),cellh) for h in head]]+[[Paragraph(fx(str(x)) if x!='' else '&nbsp;',cell) for x in r] for r in rows]
    blank=all(all(x=='' for x in r[1:]) for r in rows) if rows else False
    t=Table(data,colWidths=cw,repeatRows=1,rowHeights=[None]+[ (24 if all(x=='' for x in r) or (r[0]=='' ) else None) for r in rows])
    st=[('BACKGROUND',(0,0),(-1,0),NAVY),('GRID',(0,0),(-1,-1),0.5,LINE),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),5),('RIGHTPADDING',(0,0),(-1,-1),5),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]
    for i in range(1,len(rows)+1):
        if i%2==0: st.append(('BACKGROUND',(0,i),(-1,i),LIGHT))
    t.setStyle(TableStyle(st)); return [Spacer(1,2),t,Spacer(1,9)]
def lst(items,ordered=False):
    its=[ListItem(P(i,ParagraphStyle('li',parent=body,spaceAfter=2)),leftIndent=14,bulletColor=ORANGE) for i in items]
    return [ListFlowable(its,bulletType='1' if ordered else 'bullet',start='1' if ordered else '•',bulletFontName='Poppins-Bold',bulletFontSize=9.4,bulletColor=ORANGE,leftIndent=14),Spacer(1,5)]
def chk(items):
    rows=[['',P(i,ParagraphStyle('ck',parent=body,spaceAfter=0))] for i in items]
    t=Table(rows,colWidths=[16,FW-16]); t.setStyle(TableStyle([('BOX',(0,0),(0,-1),0,colors.white),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]+[('BOX',(0,i),(0,i),0.9,NAVY) for i in range(len(items))]+[('LINEBELOW',(1,i),(1,i),0.3,LINE) for i in range(len(items))]))
    return [t,Spacer(1,8)]
def blocks(bl):
    out=[]
    for b in bl:
        k=b[0]
        if k=='p': out.append(P(b[1]))
        elif k=='h3': out.append(Paragraph(fx(b[1]),h3))
        elif k=='ul': out+=lst(b[1])
        elif k=='ol': out+=lst(b[1],True)
        elif k in('tip','case','warn','note'): out+=box(b[1],k)
        elif k=='tbl': out+=table(b[1],b[2])
        elif k=='chk': out+=chk(b[1])
        elif k=='ill': out.append(MiniIll(b[1]))
        elif k=='quote':
            out.append(Table([[P(b[1],ParagraphStyle('q',parent=body,fontName='Poppins-Italic',fontSize=10,leading=15,textColor=NAVY,spaceAfter=0))]],colWidths=[FW],style=TableStyle([('LINEBEFORE',(0,0),(0,-1),3,ORANGE),('LEFTPADDING',(0,0),(-1,-1),12),('TOPPADDING',(0,0),(-1,-1),4),('BOTTOMPADDING',(0,0),(-1,-1),4)]))); out.append(Spacer(1,8))
    return out
class Doc(BaseDocTemplate):
    def __init__(s,fn,E,pages_map,**kw):
        super().__init__(fn,pagesize=A5,leftMargin=MX,rightMargin=MX,topMargin=MT,bottomMargin=MB,title=E['title'],author='Republik Cuan',subject=E['sub'],**kw)
        s.E=E; s.pm=pages_map; s.found={}
    def afterFlowable(s,f):
        if isinstance(f,Banner): s.found[f.key]=s.page
def cover(c,doc):
    E=doc.E; c.saveState()
    c.setFillColor(NAVY); c.rect(0,0,PW,PH,stroke=0,fill=1)
    c.setFillColor(colors.HexColor('#102B52')); c.circle(PW-30,PH-60,130,stroke=0,fill=1)
    c.setFillColor(ORANGE); c.circle(40,95,9,stroke=0,fill=1); c.setFillColor(BLUE); c.circle(PW-55,170,6,stroke=0,fill=1)
    c.setFillColor(ORANGE); c.roundRect(MX,PH-62,116,19,9,stroke=0,fill=1)
    c.setFillColor(NAVY); c.setFont('Poppins-Bold',7.6); c.drawString(MX+11,PH-56,'EBOOK GRATIS')
    c.setFillColor(colors.white); c.setFont('Poppins-Medium',8.5); c.drawString(MX,PH-84,'REPUBLIK CUAN')
    from reportlab.lib.utils import simpleSplit
    y=PH-122; c.setFont('Poppins-Bold',27); c.setFillColor(colors.white)
    for ln in simpleSplit(E['title'],'Poppins-Bold',27,FW)[:4]:
        c.drawString(MX,y,ln); y-=33
    y-=2; c.setFont('Poppins',10.5); c.setFillColor(colors.HexColor('#C9D6EE'))
    for ln in simpleSplit(E['sub'],'Poppins',10.5,FW-20)[:4]:
        c.drawString(MX,y,ln); y-=15
    w=FW; d=svg2rlg_cache(E['cover']); h=d.height*w/d.width
    draw_svg(c,E['cover'],MX,70,w,14)
    c.setFillColor(colors.HexColor('#9FB4D8')); c.setFont('Poppins',8); c.drawString(MX,40,'republikcuan.web.id')
    c.drawRightString(PW-MX,40,'Belajar. Praktik. Hasilkan Cuan.')
    c.restoreState()
def later(c,doc):
    c.saveState(); c.setStrokeColor(LINE); c.setLineWidth(0.6); c.line(MX,MB-12,PW-MX,MB-12)
    c.setFont('Poppins',7.4); c.setFillColor(MUTED); c.drawString(MX,MB-24,'Republik Cuan  |  republikcuan.web.id  |  '+doc.E['title'][:46])
    c.drawRightString(PW-MX,MB-24,str(doc.page)); c.restoreState()
def build(E,out):
    pm={}
    for pas in (1,2):
        st=[]
        doc=Doc(out,E,pm)
        frame=Frame(MX,MB,FW,PH-MT-MB,id='f',leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
        doc.addPageTemplates([PageTemplate(id='cover',frames=[Frame(0,0,PW,PH,id='c')],onPage=cover,autoNextPageTemplate='main'),PageTemplate(id='main',frames=[frame],onPage=later)])
        # halaman sampul kosong (digambar oleh onPage)
        st.append(Spacer(1,1)); st.append(PageBreak())
        # selamat datang
        st.append(Banner(E.get('welcome_ill','bulb'),'Selamat datang','Sebelum mulai membaca'))
        st+=blocks(E['intro'])
        st.append(PageBreak())
        # daftar isi
        st.append(Paragraph('Daftar Isi',ParagraphStyle('dh',parent=h3,fontSize=17,textColor=NAVY,spaceAfter=10,fontName='Poppins-Bold')))
        rows=[[P(c['t'],ParagraphStyle('t',parent=body,spaceAfter=0,fontName='Poppins-Medium')),P(str(pm.get(c['t'],'-')),ParagraphStyle('n',parent=body,spaceAfter=0,alignment=2,fontName='Poppins-Bold',textColor=BLUE))] for c in E['chapters']]
        rows.append([P('Penutup dan sumber bacaan',ParagraphStyle('t',parent=body,spaceAfter=0,fontName='Poppins-Medium')),P(str(pm.get('Penutup dan sumber bacaan','-')),ParagraphStyle('n',parent=body,spaceAfter=0,alignment=2,fontName='Poppins-Bold',textColor=BLUE))])
        t=Table(rows,colWidths=[FW-30,30]); t.setStyle(TableStyle([('LINEBELOW',(0,0),(-1,-1),0.5,LINE),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),7),('LEFTPADDING',(0,0),(0,-1),0)]))
        st.append(t); st.append(Spacer(1,16))
        st+=box('Ebook ini gratis untuk dibaca dan dibagikan, selama isinya tidak diubah dan tidak dijual. Angka dan contoh di dalamnya adalah ilustrasi, bukan jaminan hasil.','note')
        for ch in E['chapters']:
            st.append(PageBreak())
            lab,_,ttl=ch['t'].partition(':')
            if not ttl: lab,ttl='',ch['t']
            st.append(Banner(ch.get('ill','bulb'),lab.strip(),ttl.strip(),key=ch['t']))
            st+=blocks(ch['b'])
        st.append(PageBreak())
        st.append(Banner('checklist','Penutup','Penutup dan sumber bacaan'))
        st+=blocks(E['closing'])
        # peta judul->halaman: Banner.title dipakai kunci
        doc.build(st)
        pm=dict(doc.found)
    return doc.page
