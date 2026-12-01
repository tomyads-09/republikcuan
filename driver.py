import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import importlib,render_pdf
CLOSE=[('p','Terima kasih sudah membaca. Semoga isi ebook ini membantu langkahmu, baik saat berusaha sendiri maupun bersama mitra. Mulailah dari satu langkah kecil yang bisa kamu kerjakan hari ini, lalu ulangi dengan konsisten.'),
('h3','Catatan penting'),
('ul',['Isi ebook ini bersifat informasi umum dan edukasi, bukan nasihat hukum, keuangan, atau pajak.','Angka dan contoh adalah ilustrasi. Hasil setiap usaha berbeda dan tidak ada jaminan penghasilan.','Aturan perizinan, pajak, dan platform dapat berubah. Selalu periksa sumber resmi terbaru.','Untuk perjanjian usaha bersama dan pendirian badan usaha, konsultasikan dengan notaris atau konsultan yang berwenang.']),
('h3','Alat bantu gratis di Republik Cuan'),
('ul',['Kalkulator Usaha: harga jual, titik impas, dan laba bersih','Kalkulator Modal Warung Sembako','Template Pembukuan Warung (Excel dan Google Sheets)','Ebook gratis lainnya dan artikel praktis di republikcuan.web.id']),
('h3','Sumber resmi untuk bacaan lanjutan'),
('ul',['OSS (Perizinan Berusaha Terintegrasi): oss.go.id','AHU Online Kemenkum: ahu.go.id','Direktorat Jenderal Pajak: pajak.go.id','Kementerian UMKM: kemenkopukm.go.id','Sikapi Uangmu (edukasi keuangan OJK): sikapiuangmu.ojk.go.id']),
('h3','Tentang Republik Cuan'),
('p','Republik Cuan adalah platform edukasi dan informasi bisnis digital di bawah Generasi Rebahan Kreatif (perusahaan perorangan). Kami menyajikan panduan praktis untuk pemula, pelaku UMKM, freelancer, dan calon pengusaha. Kunjungi republikcuan.web.id. Pertanyaan dan saran: halo@republikcuan.web.id.')]
def run(E,out):
    E.setdefault('closing',CLOSE)
    return render_pdf.build(E,out)
