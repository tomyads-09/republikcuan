# -*- coding: utf-8 -*-
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import e1,e1x,e2,e2x,e3,e3x,driver
def assemble():
    # --- Ebook 1 ---
    E1=e1.E1; E1['cover']='roadmap'; E1['welcome_ill']='bulb'; base=E1['chapters']
    for i,(c,il) in enumerate(zip(base[:4],['bulb','calc','shop','checklist'])): c['ill']=il; c['t']=c['t'].replace('Pekan','Bab %d: Pekan'%(i+1),1)
    kes=[c for c in base if c['t'].startswith('Kesalahan')][0]; kes['ill']='stock'; kes['t']='Bab 11: Kesalahan Umum yang Perlu Dihindari'
    dp=[c for c in base if c['t'].startswith('Daftar Periksa')][0]; dp['ill']='checklist'; dp['t']='Bab 12: Daftar Periksa 30 Hari'
    dp['b']=[b for b in dp['b'] if b[0]!='h3' or 'Sumber' not in b[1]]
    dp['b']=[b for b in dp['b'] if not (b[0]=='ul' and any('oss.go.id' in x for x in b[1]))]
    E1['chapters']=base[:4]+e1x.X1+[kes,dp]
    E1['for']='pemula, perorangan, dan calon mitra usaha bersama'; E1['kind']='Panduan praktis'
    # --- Ebook 2 ---
    E2=e2.E2; E2['cover']='calc'; E2['welcome_ill']='checklist'; base=E2['chapters']
    for c,il in zip(base,['bulb','wallet','calc','target','wallet','chart','checklist']): c['ill']=il
    last=base[-1]; last['t']='Bab 14: Rumus Ringkas'; last['ill']='checklist'
    E2['chapters']=base[:6]+e2x.X2+[last]
    E2['for']='pelaku UMKM, freelancer, dan mitra usaha bersama'; E2['kind']='Buku kerja'
    # --- Ebook 3 ---
    E3=e3.E3; E3['cover']='megaphone'; E3['welcome_ill']='phone'; base=E3['chapters']
    for c,il in zip(base,['target','phone','stock','megaphone','bulb','phone','chart','checklist']): c['ill']=il
    last=base[-1]; last['t']='Bab 15: Etika dan Aturan yang Perlu Diingat'; last['ill']='agreement'
    E3['chapters']=base[:-1]+e3x.X3+[last]
    E3['for']='pemilik usaha kecil yang ingin mulai memasarkan'; E3['kind']='Panduan praktis'
    return [E1,E2,E3]
if __name__=='__main__':
    out=sys.argv[1]; os.makedirs(out,exist_ok=True)
    for E in assemble():
        n=driver.run(E,f"{out}/{E['slug']}.pdf"); print(E['slug'],n,'halaman',os.path.getsize(f"{out}/{E['slug']}.pdf")//1024,'KB')
