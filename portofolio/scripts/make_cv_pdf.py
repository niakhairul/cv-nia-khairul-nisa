from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import Image, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


OUT = "cv-nia-khairul-nisa.pdf"
PHOTO = "assets/nia.png"

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="Name", fontName="Helvetica-Bold", fontSize=24, leading=28, textColor=colors.HexColor("#0f172a")))
styles.add(ParagraphStyle(name="Role", fontSize=10.5, leading=14, textColor=colors.HexColor("#334155")))
styles.add(ParagraphStyle(name="Section", fontName="Helvetica-Bold", fontSize=13, leading=16, textColor=colors.HexColor("#0f766e"), spaceBefore=12, spaceAfter=6))
styles.add(ParagraphStyle(name="BodyTextCv", fontSize=9.5, leading=13.5, textColor=colors.HexColor("#334155")))
styles.add(ParagraphStyle(name="Small", fontSize=8.5, leading=12, textColor=colors.HexColor("#64748b")))


def p(text, style="BodyTextCv"):
    return Paragraph(text, styles[style])


doc = SimpleDocTemplate(
    OUT,
    pagesize=A4,
    rightMargin=1.45 * cm,
    leftMargin=1.45 * cm,
    topMargin=1.35 * cm,
    bottomMargin=1.35 * cm,
)

photo = Image(PHOTO, width=3.2 * cm, height=4.0 * cm)
header_text = [
    p("Nia Khairul Nisa", "Name"),
    p("Mahasiswa Universitas Duta Bangsa Surakarta | Web & Mobile Developer | Aktif Organisasi", "Role"),
    Spacer(1, 6),
    p("HP: 085711307725 | Email: niakhairulnisa03@gmail.com | Instagram: @ni_i0a | LinkedIn: Nia Khairul", "Small"),
]

story = [
    Table([[header_text, photo]], colWidths=[14.1 * cm, 3.4 * cm], style=TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
    ])),
    Spacer(1, 12),
    p("Profil", "Section"),
    p("Lahir di Karanganyar pada 11 Maret 2005 dan berdomisili di Gedangan, Nangsri RT 03 RW 05, Kebakkramat, Karanganyar. Tertarik pada pengembangan web, aplikasi mobile, desain antarmuka, dan pembuatan aplikasi sederhana yang membantu kebutuhan pengguna. Aktif dalam kegiatan organisasi dan terbiasa bekerja dalam tim."),
    p("Pendidikan", "Section"),
    p("<b>Universitas Duta Bangsa Surakarta</b> - 2023 sampai sekarang"),
    p("<b>SMAN Kebakkramat</b> - Jurusan IPS, 2021 - 2023"),
    p("Pengalaman Organisasi dan Kerja", "Section"),
    p("2024 - Panitia LDK Fakultas Ilmu Komputer divisi Humas."),
    p("2023 - 2025 - Anggota HIMA Prodi TRPL divisi PSDM."),
    p("2024 & 2025 - Peserta Musyawarah Bersama Himpunan Mahasiswa Teknologi Rekayasa Perangkat Lunak."),
    p("2025 - Panitia seminar public speaking prodi sebagai sie acara dan MC."),
    p("2025 - Ketua panitia open recruitment Himpunan Mahasiswa Teknologi Rekayasa Perangkat Lunak."),
    p("2026 - Part time sebagai penjaga stand kebab."),
    p("2026 - Part time sebagai penjaga stand minuman."),
    p("Kemampuan", "Section"),
    p("Flutter, XAMPP, Python, HTML, CI4 / CodeIgniter 4."),
    p("Projek", "Section"),
    p("<b>Web Cleaning Service</b> - github.com/Abduldinata/project_home_service"),
    p("<b>Mobile Barang Bekas Rebox</b> - github.com/elisandksr/reboxproject1"),
    p("<b>Web Posyandu Desa Kemuning</b> - belum ada link GitHub."),
    p("<b>Web Klinik Rawat Jalan</b> - github.com/niakhairul/klinik_rawat_jalan"),
    p("Sertifikat", "Section"),
    p("Sertifikat Pelatihan Web dan sertifikat organisasi/kepanitiaan. Ganti dengan sertifikat asli bila sudah tersedia."),
]

doc.build(story)
