"""
DigestCare - Website Edukasi & Deteksi Awal Gangguan Pencernaan
Tugas UAS Dasar Pemrograman | Python + Streamlit
(Pengembangan dari kode awal App_Kesehatan.py / HealthWeb)

Seluruh program ditulis dengan Python saja.
Tidak ada HTML, CSS, maupun JavaScript di dalam kode ini.
"""

#==========================================
#Poin/Syarat G: Modul/Import - (Minggu 7 & 10)
#==========================================
import datetime
import streamlit as st
from PIL import Image, ImageDraw, ImageFont   # untuk menggambar ilustrasi dengan Python

#==========================================
#Poin/Syarat A: Tipe Data dan Variabel (String & Integer)
#==========================================
judul_aplikasi = "DigestCare - Edukasi & Deteksi Awal Pencernaan"
ikon_aplikasi = "🌿"
batas_usia_minimal = 0          # usia harus LEBIH dari nilai ini
batas_usia_maksimal = 120
batas_kecocokan = 35            # ambang skor kecocokan aturan (dalam persen)

# set_page_config harus menjadi perintah Streamlit pertama
st.set_page_config(page_title=judul_aplikasi, page_icon=ikon_aplikasi, layout="wide")

#==========================================
# DATA KELOMPOK (silakan ubah sesuai kelompok Anda)
#==========================================
NAMA_ANGGOTA = [
    "Nama Anggota 1",
    "Nama Anggota 2",
    "Nama Anggota 3",
    "Nama Anggota 4",
]
KELAS = "Isi kelas di sini"
PROGRAM_STUDI = "Isi program studi di sini"
KAMPUS = "Universitas Bina Sarana Informatika"
MATA_KULIAH = "Dasar Pemrograman"
DOSEN = "Isi nama dosen pengampu di sini"

#==========================================
#Poin/Syarat B: String (.format()) & Operator (Minggu 3)
#==========================================
# Tuple nama bulan (bahasa Indonesia), dipakai untuk tanggal & formulir
NAMA_BULAN = ("Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
              "Agustus", "September", "Oktober", "November", "Desember")

hari_ini = datetime.date.today()
tanggal_hari_ini = "{} {} {}".format(hari_ini.day, NAMA_BULAN[hari_ini.month - 1], hari_ini.year)
teks_status_aktif = "Sistem aktif • Hari ini: **{}**".format(tanggal_hari_ini)

DISCLAIMER = (
    "Disclaimer: Website ini hanya merupakan sistem edukasi dan deteksi awal berdasarkan gejala yang "
    "dimasukkan pengguna. Hasil analisis yang ditampilkan bukan diagnosis medis dan belum tentu sesuai "
    "dengan kondisi kesehatan yang sebenarnya. Website ini tidak menggantikan pemeriksaan, diagnosis, "
    "maupun konsultasi dengan dokter. Segera kunjungi fasilitas kesehatan atau rumah sakit terdekat "
    "apabila keluhan semakin parah, muncul tanda bahaya, atau kondisi kesehatan tidak membaik."
)

#==========================================
#Poin/Syarat C: Percabangan if, elif, else (Minggu 4)
#==========================================
jam_sekarang = datetime.datetime.now().hour
if jam_sekarang < 11:
    sapaan_waktu = "Selamat Pagi"
elif jam_sekarang < 15:
    sapaan_waktu = "Selamat Siang"
elif jam_sekarang < 18:
    sapaan_waktu = "Selamat Sore"
else:
    sapaan_waktu = "Selamat Malam"

#==========================================
#Poin/Syarat E: Tuple & List (Minggu 6)
#==========================================
# Tuple: menu utama (tidak berubah)
MENU_BERANDA = "🏠 Beranda"
MENU_DETEKSI = "🩺 Deteksi Penyakit"
MENU_INFO = "📚 Informasi Kesehatan"
MENU_TENTANG = "👥 Tentang Kami"
PILIHAN_MENU = (MENU_BERANDA, MENU_DETEKSI, MENU_INFO, MENU_TENTANG)

# Tuple: pilihan jumlah air yang bisa ditambahkan (ml)
PILIHAN_AIR = (150, 200, 250, 500)

# List: tips singkat dari kode awal (tetap dipertahankan)
kumpulan_tips = [
    "🧼 **Jaga Kebersihan**\n\nCuci tangan sebelum makan dan pastikan makanan serta air minum dimasak hingga matang.",
    "🥦 **Cukupi Serat & Air**\n\nKonsumsi sayur, buah, dan air putih yang cukup setiap hari untuk melancarkan pencernaan.",
    "⏱️ **Jangan Tunda BAB**\n\nSegera buang air besar saat terasa mulas dan hindari mengejan terlalu keras."
]

# List of dictionary: kartu edukasi di beranda
EDUKASI = [
    {"ikon": "🧼", "judul": "Cuci Tangan dengan Benar",
     "isi": "Cuci tangan pakai sabun dengan air mengalir selama 20–30 detik. Lakukan sebelum makan, "
            "sebelum menyiapkan makanan, dan setelah dari toilet."},
    {"ikon": "🍽️", "judul": "Makanan Bergizi Seimbang",
     "isi": "Ikuti pedoman Isi Piringku: setiap kali makan, isi piring dengan makanan pokok, lauk-pauk, "
            "sayur, dan buah dalam porsi yang seimbang."},
    {"ikon": "🥦", "judul": "Sayur & Buah Setiap Hari",
     "isi": "Sayur dan buah mengandung serat yang membantu BAB lancar. Biasakan ada sayur dan buah "
            "di setiap waktu makan."},
    {"ikon": "💧", "judul": "Cukupi Cairan Tubuh",
     "isi": "Minum air putih secara teratur sepanjang hari. Kebutuhan tiap orang berbeda, "
            "tergantung usia, aktivitas, dan cuaca."},
    {"ikon": "🧺", "judul": "Jaga Kebersihan Makanan",
     "isi": "Cuci bahan makanan, masak hingga matang, simpan makanan dalam wadah tertutup, "
            "dan jangan makan makanan yang sudah basi atau berbau."},
    {"ikon": "⏰", "judul": "Pola Makan Teratur",
     "isi": "Makan pada jam yang teratur, jangan sering telat makan, kunyah perlahan, "
            "dan hindari makan terlalu banyak sekaligus."},
]

# List: langkah cuci tangan 6 langkah
LANGKAH_CUCI_TANGAN = [
    "Basahi tangan dengan air mengalir, lalu beri sabun. Gosok kedua **telapak tangan**.",
    "Gosok **punggung tangan** kanan dan kiri bergantian.",
    "Gosok **sela-sela jari** hingga bersih.",
    "Gosok **punggung jari** dengan posisi jari saling mengunci.",
    "Gosok dan putar **ibu jari** secara bergantian.",
    "Gosok **ujung jari dan kuku** di telapak tangan, lalu bilas dan keringkan dengan lap bersih.",
]

#==========================================
# DAFTAR GEJALA (Dictionary: kode -> teks yang ditampilkan)
#==========================================
GEJALA = {
    "mual": "Mual",
    "muntah": "Muntah",
    "pusing": "Pusing",
    "sakit_kepala": "Sakit kepala",
    "diare": "Diare atau BAB cair",
    "sembelit": "Sembelit atau sulit BAB",
    "nyeri_perut": "Nyeri perut",
    "kembung": "Perut kembung",
    "cepat_kenyang": "Cepat kenyang / perut terasa penuh",
    "nyeri_ulu_hati": "Nyeri ulu hati",
    "panas_dada": "Sensasi panas di dada",
    "rasa_asam": "Rasa asam atau pahit naik ke mulut",
    "nafsu_turun": "Nafsu makan menurun",
    "demam": "Demam",
    "demam_bertahap": "Demam naik bertahap (sore/malam hari)",
    "lemas": "Lemas",
    "bb_turun": "Penurunan berat badan tanpa sebab yang jelas",
    "bab_darah": "BAB berdarah (darah merah segar)",
    "bab_lendir": "BAB berlendir",
    "nyeri_bab": "Nyeri atau harus mengejan keras saat BAB",
    "benjolan_anus": "Benjolan atau rasa tidak nyaman di anus",
    "nyeri_kanan_bawah": "Nyeri pada bagian kanan bawah perut",
    "nyeri_pusar": "Nyeri awalnya di sekitar pusar, lalu berpindah ke kanan bawah",
    "nyeri_gerak": "Nyeri perut bertambah saat bergerak, batuk, atau berjalan",
    # ---- Tanda bahaya ----
    "nyeri_berat": "Nyeri perut sangat berat atau semakin memburuk",
    "bab_hitam": "BAB berwarna hitam (seperti aspal)",
    "muntah_terus": "Muntah terus-menerus sehingga tidak dapat minum",
    "dehidrasi": "Tanda dehidrasi (mulut sangat kering, jarang BAK, mata cekung)",
    "demam_lemas": "Demam tinggi disertai tubuh sangat lemah",
    "kanan_bawah_memburuk": "Nyeri perut kanan bawah yang semakin memburuk",
    "pingsan": "Pingsan atau penurunan kesadaran",
}

# List: seluruh teks gejala (dipakai untuk menampilkan cakupan gejala)
DAFTAR_GEJALA = list(GEJALA.values())

# Dictionary: pengelompokan gejala agar formulir lebih rapi
KATEGORI_GEJALA = {
    "🍽️ Lambung & Kerongkongan": ["mual", "muntah", "nyeri_ulu_hati", "panas_dada", "rasa_asam",
                                   "kembung", "cepat_kenyang", "nafsu_turun"],
    "🚽 Buang Air Besar": ["diare", "sembelit", "bab_darah", "bab_lendir", "nyeri_bab", "benjolan_anus"],
    "🤕 Nyeri Perut": ["nyeri_perut", "nyeri_kanan_bawah", "nyeri_pusar", "nyeri_gerak"],
    "🌡️ Keluhan Umum": ["demam", "demam_bertahap", "sakit_kepala", "pusing", "lemas", "bb_turun"],
}
KATEGORI_BAHAYA = ["nyeri_berat", "bab_hitam", "muntah_terus", "dehidrasi",
                   "demam_lemas", "kanan_bawah_memburuk", "pingsan"]

# Tuple: kelompok tanda bahaya
TANDA_BAHAYA = tuple(KATEGORI_BAHAYA)      # langsung disarankan ke fasilitas kesehatan
TANDA_WASPADA = ("bab_darah",)             # perlu pemeriksaan, tetapi tidak selalu darurat

#==========================================
# DATA PENYAKIT (Dictionary di dalam Dictionary)
# "bobot"            : gejala -> bobot (makin penting, makin besar)
# "kunci_semua"      : SEMUA gejala ini harus ada (operator AND)
# "kunci_salah_satu" : minimal SATU gejala ini harus ada (operator OR)
#==========================================
PENYAKIT = {
    "Maag (Gastritis)": {
        "ikon": "🔥", "darurat": False,
        "bobot": {"nyeri_ulu_hati": 3, "mual": 2, "kembung": 2, "cepat_kenyang": 1,
                  "nafsu_turun": 1, "muntah": 1, "nyeri_perut": 1, "bab_hitam": 1},
        "kunci_semua": [], "kunci_salah_satu": ["nyeri_ulu_hati"],
        "pengertian": "Maag (gastritis) adalah peradangan atau iritasi pada dinding lambung. "
                      "Biasanya terasa perih atau nyeri di ulu hati (bagian atas tengah perut).",
        "penyebab": ["Pola makan tidak teratur atau sering telat makan",
                     "Sering makan makanan pedas, asam, atau berlemak",
                     "Kopi berlebihan, alkohol, dan merokok",
                     "Stres",
                     "Infeksi bakteri tertentu pada lambung (H. pylori)",
                     "Penggunaan obat pereda nyeri tertentu dalam jangka panjang"],
        "gejala": ["Nyeri atau perih di ulu hati", "Mual", "Perut kembung", "Cepat kenyang",
                   "Nafsu makan menurun"],
        "pencegahan": ["Makan teratur, porsi kecil tetapi sering", "Kurangi makanan dan minuman pemicu",
                       "Kelola stres dengan istirahat cukup", "Hindari merokok dan alkohol"],
        "pertolongan": ["Makan teratur dengan porsi kecil", "Hindari makanan pedas, asam, berlemak, dan kopi",
                        "Hindari langsung berbaring setelah makan",
                        "Istirahat cukup dan kelola stres"],
        "dokter": ["Keluhan berulang atau berlangsung lebih dari 2 minggu",
                   "Muntah darah atau BAB berwarna hitam", "Berat badan turun tanpa sebab",
                   "Nyeri perut hebat atau sulit menelan"],
    },
    "GERD (Gastroesophageal Reflux Disease)": {
        "ikon": "♨️", "darurat": False,
        "bobot": {"panas_dada": 3, "rasa_asam": 3, "nyeri_ulu_hati": 1, "kembung": 1, "mual": 1},
        "kunci_semua": [], "kunci_salah_satu": ["panas_dada", "rasa_asam"],
        "pengertian": "GERD terjadi ketika asam lambung naik kembali ke kerongkongan, sehingga "
                      "terasa panas di dada dan rasa asam di mulut.",
        "penyebab": ["Katup antara kerongkongan dan lambung yang melemah",
                     "Makan terlalu banyak atau terlalu dekat dengan waktu tidur",
                     "Berat badan berlebih", "Kehamilan",
                     "Makanan pemicu: berlemak, pedas, cokelat, kopi", "Merokok"],
        "gejala": ["Sensasi panas di dada (heartburn)", "Rasa asam atau pahit naik ke mulut",
                   "Nyeri ulu hati", "Perut kembung dan mual"],
        "pencegahan": ["Makan dalam porsi lebih kecil", "Jangan berbaring 2–3 jam setelah makan",
                       "Jaga berat badan ideal", "Kenali dan hindari makanan pemicu",
                       "Berhenti merokok"],
        "pertolongan": ["Duduk tegak dan longgarkan pakaian yang ketat",
                        "Makan dalam porsi lebih kecil", "Jangan berbaring setelah makan",
                        "Posisikan kepala lebih tinggi saat tidur",
                        "Perhatikan dan hindari makanan pemicu"],
        "dokter": ["Keluhan muncul sering atau berulang", "Sulit atau nyeri saat menelan",
                   "Berat badan turun atau muntah berulang",
                   "Nyeri dada hebat (segera ke IGD karena bisa mirip gangguan jantung)"],
    },
    "Diare": {
        "ikon": "💦", "darurat": False,
        "bobot": {"diare": 4, "nyeri_perut": 1, "lemas": 1, "mual": 1, "demam": 1,
                  "kembung": 1, "nafsu_turun": 1, "dehidrasi": 2},
        "kunci_semua": ["diare"], "kunci_salah_satu": [],
        "pengertian": "Diare adalah keadaan BAB cair, biasanya lebih dari 3 kali dalam sehari. "
                      "Bahaya utamanya adalah tubuh kehilangan banyak cairan (dehidrasi).",
        "penyebab": ["Infeksi virus, bakteri, atau parasit", "Makanan atau air minum yang tidak bersih",
                     "Intoleransi makanan tertentu", "Efek samping obat tertentu"],
        "gejala": ["BAB cair dan sering", "Mulas atau nyeri perut", "Mual", "Lemas", "Kadang demam"],
        "pencegahan": ["Cuci tangan pakai sabun", "Konsumsi makanan matang dan bersih",
                       "Minum air yang sudah dimasak", "Jaga kebersihan alat makan"],
        "pertolongan": ["Cukupi cairan: minum air putih sedikit demi sedikit tetapi sering",
                        "Gunakan oralit sesuai petunjuk pada kemasan",
                        "Makan makanan lunak dalam porsi kecil", "Istirahat yang cukup"],
        "dokter": ["BAB berdarah atau berwarna hitam", "Tidak bisa minum atau ada tanda dehidrasi",
                   "Demam tinggi atau nyeri perut hebat",
                   "Berlangsung lebih dari 2 hari (pada bayi, anak, dan lansia, periksa lebih cepat)"],
    },
    "Sembelit (Konstipasi)": {
        "ikon": "🧱", "darurat": False,
        "bobot": {"sembelit": 4, "nyeri_bab": 2, "kembung": 2, "nyeri_perut": 1, "nafsu_turun": 1},
        "kunci_semua": [], "kunci_salah_satu": ["sembelit"],
        "pengertian": "Sembelit adalah kondisi BAB jarang (kurang dari 3 kali seminggu), "
                      "tinja keras, dan sulit dikeluarkan.",
        "penyebab": ["Kurang makan makanan berserat", "Kurang minum air putih", "Jarang bergerak",
                     "Sering menunda BAB", "Stres atau perubahan rutinitas",
                     "Efek samping obat tertentu"],
        "gejala": ["BAB jarang dan sulit", "Tinja keras", "Harus mengejan", "Perut kembung",
                   "Rasa BAB belum tuntas"],
        "pencegahan": ["Makan sayur dan buah setiap hari", "Cukupi cairan", "Rutin bergerak",
                       "Jangan menunda BAB"],
        "pertolongan": ["Cukupi cairan tubuh", "Perbanyak makanan berserat (sayur, buah, kacang-kacangan)",
                        "Lakukan aktivitas fisik ringan seperti berjalan kaki",
                        "Biasakan BAB pada waktu yang teratur"],
        "dokter": ["Berlangsung lebih dari 2–3 minggu", "BAB berdarah atau nyeri perut hebat",
                   "Berat badan turun tanpa sebab",
                   "Perut sangat kembung dan tidak bisa buang angin"],
    },
    "Ambeien (Wasir)": {
        "ikon": "🔴", "darurat": False,
        "bobot": {"bab_darah": 3, "benjolan_anus": 3, "nyeri_bab": 2, "sembelit": 1},
        "kunci_semua": [], "kunci_salah_satu": ["benjolan_anus", "bab_darah"],
        "pengertian": "Ambeien (wasir) adalah pembengkakan pembuluh darah di sekitar anus. "
                      "Bisa menimbulkan benjolan, rasa tidak nyaman, atau darah merah segar saat BAB.",
        "penyebab": ["Sering mengejan keras saat BAB", "Sembelit atau diare yang lama",
                     "Terlalu lama duduk di toilet", "Kehamilan", "Berat badan berlebih",
                     "Sering mengangkat beban berat"],
        "gejala": ["Darah merah segar pada tinja atau tisu", "Benjolan di sekitar anus",
                   "Rasa nyeri, gatal, atau tidak nyaman di anus"],
        "pencegahan": ["Makan makanan tinggi serat", "Cukupi cairan", "Hindari mengejan keras",
                       "Jangan duduk terlalu lama di toilet"],
        "pertolongan": ["Perbanyak serat (sayur dan buah) serta air putih agar tinja lunak",
                        "Hindari mengejan dan duduk terlalu lama di toilet",
                        "Rendam area anus dengan air hangat untuk membantu meredakan nyeri",
                        "Jaga kebersihan area anus"],
        "dokter": ["Perdarahan banyak atau berulang", "BAB berwarna hitam atau pusing hebat",
                   "Benjolan sangat nyeri atau tidak membaik dalam 1 minggu",
                   "Baru pertama kali BAB berdarah, terutama pada usia di atas 40 tahun"],
    },
    "Radang Usus (Inflammatory Bowel Disease/IBD)": {
        "ikon": "🧬", "darurat": False,
        "bobot": {"bab_lendir": 3, "bb_turun": 3, "diare": 2, "bab_darah": 2, "nyeri_perut": 2,
                  "lemas": 1, "demam": 1, "nafsu_turun": 1},
        "kunci_semua": [], "kunci_salah_satu": ["bab_lendir", "bb_turun"],
        "pengertian": "IBD adalah peradangan jangka panjang pada saluran pencernaan. "
                      "Gejalanya hilang-timbul dan perlu penanganan tenaga kesehatan.",
        "penyebab": ["Penyebab pastinya belum diketahui", "Gangguan sistem kekebalan tubuh",
                     "Faktor keturunan", "Faktor lingkungan dan gaya hidup"],
        "gejala": ["Diare berulang atau lama", "BAB berlendir atau berdarah", "Nyeri perut",
                   "Berat badan turun", "Lemas dan kadang demam"],
        "pencegahan": ["Belum ada cara pencegahan yang pasti", "Hindari merokok",
                       "Kelola stres", "Periksakan diri sejak gejala awal"],
        "pertolongan": ["Segera lakukan pemeriksaan medis", "Catat frekuensi BAB dan keluhan Anda",
                        "Jaga asupan cairan", "Ikuti penanganan dari tenaga kesehatan"],
        "dokter": ["Diare atau nyeri perut berlangsung beberapa minggu", "Ada darah pada BAB",
                   "Berat badan turun tanpa sebab", "Demam atau lemas berkepanjangan"],
    },
    "Usus Buntu (Apendisitis)": {
        "ikon": "🚨", "darurat": True,
        "bobot": {"nyeri_kanan_bawah": 5, "kanan_bawah_memburuk": 3, "nyeri_pusar": 2, "nyeri_gerak": 2,
                  "nafsu_turun": 2, "mual": 1, "muntah": 1, "demam": 1},
        "kunci_semua": [], "kunci_salah_satu": ["nyeri_kanan_bawah", "kanan_bawah_memburuk"],
        "pengertian": "Usus buntu (apendisitis) adalah peradangan pada usus buntu, kantong kecil di "
                      "perut kanan bawah. Kondisi ini bisa berbahaya jika terlambat ditangani.",
        "penyebab": ["Penyumbatan pada usus buntu (misalnya oleh tinja yang mengeras)",
                     "Pembengkakan jaringan di sekitar usus buntu", "Infeksi"],
        "gejala": ["Nyeri di sekitar pusar yang berpindah ke perut kanan bawah",
                   "Nyeri bertambah saat bergerak atau batuk", "Mual dan muntah",
                   "Nafsu makan hilang", "Demam"],
        "pencegahan": ["Tidak ada cara pencegahan yang pasti",
                       "Pola makan tinggi serat dapat membantu menjaga pencernaan tetap sehat"],
        "pertolongan": ["Segera dapatkan pemeriksaan medis dan jangan menunda",
                        "Jangan mengonsumsi obat pencahar",
                        "Jangan mengompres hangat area perut",
                        "Hindari makan dan minum dulu sampai diperiksa dokter"],
        "dokter": ["SEGERA ke IGD jika dicurigai usus buntu",
                   "Nyeri perut kanan bawah yang makin berat",
                   "Perut keras, demam tinggi, atau muntah terus-menerus"],
    },
    "Muntaber (Gastroenteritis)": {
        "ikon": "🤢", "darurat": False,
        "bobot": {"muntah": 3, "diare": 3, "mual": 2, "dehidrasi": 2, "muntah_terus": 2,
                  "nyeri_perut": 1, "lemas": 1, "demam": 1},
        "kunci_semua": ["muntah", "diare"], "kunci_salah_satu": [],
        "pengertian": "Muntaber (gastroenteritis) adalah radang lambung dan usus yang menyebabkan "
                      "muntah dan diare bersamaan.",
        "penyebab": ["Infeksi virus (misalnya rotavirus dan norovirus)", "Infeksi bakteri",
                     "Makanan atau minuman yang terkontaminasi", "Kebersihan tangan yang kurang"],
        "gejala": ["Muntah", "BAB cair", "Mual", "Nyeri perut", "Demam dan lemas"],
        "pencegahan": ["Cuci tangan pakai sabun", "Makan makanan matang dan bersih",
                       "Minum air yang sudah dimasak", "Vaksin rotavirus pada bayi sesuai anjuran dokter"],
        "pertolongan": ["Jaga asupan cairan: minum sedikit demi sedikit tetapi sering",
                        "Gunakan oralit sesuai petunjuk pada kemasan",
                        "Istirahat yang cukup",
                        "Hindari makanan padat yang berat sampai muntah mereda"],
        "dokter": ["Tidak bisa minum atau muntah terus-menerus", "Tanda dehidrasi",
                   "BAB atau muntah berdarah", "Demam tinggi",
                   "Berlangsung lebih dari 2 hari, atau terjadi pada bayi, anak, dan lansia"],
    },
    "Tifus (Demam Tifoid)": {
        "ikon": "🌡️", "darurat": False,
        "bobot": {"demam": 3, "demam_bertahap": 2, "sakit_kepala": 2, "lemas": 2, "demam_lemas": 2,
                  "nafsu_turun": 1, "mual": 1, "nyeri_perut": 1, "diare": 1, "sembelit": 1},
        "kunci_semua": [], "kunci_salah_satu": ["demam", "demam_bertahap"],
        "pengertian": "Tifus (demam tifoid) adalah infeksi bakteri Salmonella typhi yang menular "
                      "lewat makanan atau minuman yang tercemar.",
        "penyebab": ["Makanan atau minuman yang terkontaminasi bakteri",
                     "Kebersihan tangan dan makanan yang kurang",
                     "Air yang tercemar", "Kontak dengan penderita atau pembawa kuman"],
        "gejala": ["Demam yang naik bertahap, biasanya terasa sore/malam", "Sakit kepala", "Lemas",
                   "Nafsu makan menurun", "Nyeri perut, diare atau sembelit"],
        "pencegahan": ["Cuci tangan pakai sabun", "Konsumsi makanan dan minuman matang",
                       "Gunakan air bersih", "Tanyakan ke dokter tentang vaksin tifoid"],
        "pertolongan": ["Segera lakukan pemeriksaan medis (biasanya perlu pemeriksaan darah)",
                        "Istirahat yang cukup", "Perbanyak minum", "Makan makanan lunak yang mudah dicerna"],
        "dokter": ["Demam berlangsung lebih dari 3 hari", "Sakit kepala hebat atau tubuh sangat lemah",
                   "Nyeri perut hebat atau BAB berwarna hitam", "Kesadaran menurun (segera ke IGD)"],
    },
}

# Dictionary: checklist makanan bergizi (kode -> (ikon, nama, contoh))
KATEGORI_GIZI = {
    "pokok": ("🍚", "Makanan pokok", "nasi, jagung, kentang, ubi, roti"),
    "lauk": ("🍗", "Lauk-pauk / sumber protein", "ikan, telur, ayam, tempe, tahu"),
    "sayur": ("🥬", "Sayur-sayuran", "bayam, wortel, brokoli, kangkung"),
    "buah": ("🍌", "Buah-buahan", "pisang, pepaya, jeruk, apel"),
    "kalsium": ("🥛", "Sumber kalsium", "susu, yogurt, keju, ikan teri"),
}

#==========================================
# FUNGSI MENGGAMBAR ILUSTRASI (Python + Pillow)
#==========================================
def ambil_font(ukuran):
    """Mencari font yang tersedia di komputer; jika tidak ada pakai font bawaan Pillow."""
    for nama_font in ("DejaVuSans-Bold.ttf", "arialbd.ttf", "Arial Bold.ttf", "arial.ttf"):
        try:
            return ImageFont.truetype(nama_font, ukuran)
        except OSError:
            continue
    try:
        return ImageFont.load_default(size=ukuran)
    except TypeError:
        return ImageFont.load_default()


def teks_tengah(pena, x, y, teks, font, warna):
    """Menulis teks rata tengah pada posisi x."""
    kotak = pena.textbbox((0, 0), teks, font=font)
    lebar_teks = kotak[2] - kotak[0]
    pena.text((x - lebar_teks / 2, y), teks, font=font, fill=warna)


def gambar_tetes_air(pena, x, y, r, warna):
    """Menggambar ikon tetes air."""
    pena.ellipse((x - r, y - r, x + r, y + r), fill=warna)
    pena.polygon([(x, y - r * 2.2), (x - r * 0.93, y - r * 0.35), (x + r * 0.93, y - r * 0.35)], fill=warna)


@st.cache_data
def buat_banner(judul, subjudul):
    """Membuat banner gradasi mint-biru dengan logo dan ikon kesehatan."""
    lebar, tinggi = 1200, 300
    gambar = Image.new("RGB", (lebar, tinggi))
    pena = ImageDraw.Draw(gambar)
    # Gradasi dari mint (kiri) ke biru muda (kanan)
    for x in range(lebar):
        r = int(190 + (195 - 190) * x / lebar)
        g = int(236 + (222 - 236) * x / lebar)
        b = int(218 + (248 - 218) * x / lebar)
        pena.line([(x, 0), (x, tinggi)], fill=(r, g, b))
    # Lingkaran transparan sebagai dekorasi
    lapisan = Image.new("RGBA", (lebar, tinggi), (0, 0, 0, 0))
    pena_lapisan = ImageDraw.Draw(lapisan)
    pena_lapisan.ellipse((820, -120, 1180, 240), fill=(255, 255, 255, 90))
    pena_lapisan.ellipse((-80, 180, 200, 460), fill=(255, 255, 255, 80))
    pena_lapisan.ellipse((560, 210, 760, 410), fill=(255, 255, 255, 70))
    gambar = Image.alpha_composite(gambar.convert("RGBA"), lapisan).convert("RGB")
    pena = ImageDraw.Draw(gambar)
    # Logo: lingkaran putih dengan tanda plus hijau
    pena.ellipse((60, 80, 200, 220), fill=(255, 255, 255))
    pena.rounded_rectangle((110, 100, 150, 200), radius=8, fill=(46, 158, 131))
    pena.rounded_rectangle((80, 130, 180, 170), radius=8, fill=(46, 158, 131))
    # Teks
    pena.text((240, 85), judul, font=ambil_font(76), fill=(22, 90, 80))
    pena.text((244, 190), subjudul, font=ambil_font(30), fill=(40, 110, 110))
    # Ikon di kanan: tetes air dan apel
    gambar_tetes_air(pena, 1030, 160, 42, (120, 190, 235))
    pena.ellipse((1085, 150, 1165, 230), fill=(240, 130, 120))
    pena.ellipse((1112, 112, 1152, 142), fill=(110, 190, 120))
    return gambar


@st.cache_data
def buat_piring_isi_piringku():
    """Ilustrasi Isi Piringku: 1/3 pokok, 1/3 sayur, 1/6 lauk, 1/6 buah."""
    gambar = Image.new("RGB", (900, 520), (244, 251, 248))
    pena = ImageDraw.Draw(gambar)
    kotak_piring = (40, 40, 480, 480)
    pena.ellipse((30, 30, 490, 490), fill=(255, 255, 255), outline=(190, 215, 210), width=6)
    # (nama, sudut, warna, keterangan)
    irisan = [
        ("Makanan pokok", 120, (245, 222, 150), "± 1/3 piring"),
        ("Sayur-sayuran", 120, (150, 208, 160), "± 1/3 piring"),
        ("Lauk-pauk", 60, (240, 178, 168), "± 1/6 piring"),
        ("Buah-buahan", 60, (250, 200, 130), "± 1/6 piring"),
    ]
    sudut_awal = -90
    for nama, sudut, warna, ket in irisan:
        pena.pieslice(kotak_piring, sudut_awal, sudut_awal + sudut, fill=warna, outline="white", width=5)
        sudut_awal += sudut
    # Legenda di sebelah kanan
    y = 110
    for nama, sudut, warna, ket in irisan:
        pena.rounded_rectangle((540, y, 580, y + 40), radius=8, fill=warna)
        pena.text((600, y - 6), nama, font=ambil_font(30), fill=(30, 80, 75))
        pena.text((600, y + 28), ket, font=ambil_font(22), fill=(80, 120, 115))
        y += 90
    pena.text((540, 55), "Isi Piringku", font=ambil_font(34), fill=(22, 90, 80))
    return gambar


@st.cache_data
def buat_peta_pencernaan():
    """Ilustrasi alur saluran pencernaan beserta gangguan yang sering terjadi di tiap bagian."""
    lebar, tinggi = 1200, 400
    gambar = Image.new("RGB", (lebar, tinggi), (244, 251, 248))
    pena = ImageDraw.Draw(gambar)
    teks_tengah(pena, lebar / 2, 20, "Peta Saluran Pencernaan", ambil_font(34), (22, 90, 80))
    stasiun = [
        ("Mulut", [], (190, 236, 218)),
        ("Kerongkongan", ["GERD"], (200, 230, 240)),
        ("Lambung", ["Maag", "Muntaber"], (190, 236, 218)),
        ("Usus Halus", ["Tifus", "Diare"], (200, 230, 240)),
        ("Usus Besar", ["Sembelit", "IBD", "Usus Buntu"], (190, 236, 218)),
        ("Anus", ["Ambeien"], (200, 230, 240)),
    ]
    jarak = 190
    x_awal = 105
    y_pusat = 160
    for i in range(len(stasiun)):
        nama, penyakit, warna = stasiun[i]
        x = x_awal + i * jarak
        if i < len(stasiun) - 1:     # panah ke stasiun berikutnya
            pena.line([(x + 60, y_pusat), (x + jarak - 68, y_pusat)], fill=(120, 170, 160), width=5)
            pena.polygon([(x + jarak - 62, y_pusat), (x + jarak - 80, y_pusat - 10),
                          (x + jarak - 80, y_pusat + 10)], fill=(120, 170, 160))
        pena.ellipse((x - 55, y_pusat - 55, x + 55, y_pusat + 55), fill=warna, outline=(46, 158, 131), width=4)
        teks_tengah(pena, x, y_pusat - 26, str(i + 1), ambil_font(48), (22, 90, 80))
        teks_tengah(pena, x, y_pusat + 75, nama, ambil_font(24), (22, 90, 80))
        y_teks = y_pusat + 115
        for p in penyakit:
            teks_tengah(pena, x, y_teks, "• " + p, ambil_font(22), (150, 70, 70))
            y_teks += 30
    return gambar

#==========================================
#Poin/Syarat F: Fungsi (Minggu 9)
#==========================================
def pindah_menu(tujuan):
    """Dipanggil tombol untuk berpindah halaman."""
    st.session_state["menu"] = tujuan


def tambah_air(jumlah):
    """Menambah jumlah air yang diminum dan mencatatnya di riwayat."""
    st.session_state["air_ml"] += jumlah
    st.session_state["riwayat_air"].append(jumlah)


def batalkan_air_terakhir():
    """Menghapus penambahan air yang paling akhir."""
    if len(st.session_state["riwayat_air"]) > 0:
        terakhir = st.session_state["riwayat_air"].pop()
        st.session_state["air_ml"] -= terakhir


def reset_air():
    """Mengatur ulang jumlah air menjadi 0."""
    st.session_state["air_ml"] = 0
    st.session_state["riwayat_air"] = []


def simpan_target():
    """Menyimpan target harian dari kolom input ke tempat penyimpanan tetap."""
    st.session_state["target_air"] = st.session_state["input_target"]


def pertahankan_state(daftar_kunci):
    """Agar isi widget tidak hilang ketika pengguna berpindah menu."""
    for kunci in daftar_kunci:
        if kunci in st.session_state:
            st.session_state[kunci] = st.session_state[kunci]


#==========================================
#Poin/Syarat G: Modul & Eksepsi try - except & raise (Minggu 7 & 10)
#==========================================
def validasi_biodata(nama_input, usia_input, tanggal, nama_bulan, tahun):
    """
    Memeriksa biodata pengguna. Jika ada yang tidak sesuai, fungsi ini
    memunculkan ValueError dengan pesan yang jelas (raise).
    Jika semua benar, fungsi mengembalikan (nama, usia, tanggal_lahir).
    """
    nama = nama_input.strip().title()
    if nama == "":
        raise ValueError("Nama lengkap wajib diisi.")
    nama_tanpa_tanda = nama.replace(" ", "").replace(".", "").replace("'", "")
    if not nama_tanpa_tanda.isalpha():
        raise ValueError("Nama hanya boleh berisi huruf (tanpa angka atau simbol).")

    if usia_input.strip() == "":
        raise ValueError("Usia wajib diisi.")
    try:
        usia = int(usia_input.strip())
    except ValueError:
        raise ValueError("Usia harus berupa angka bulat, bukan huruf atau simbol!")
    if usia <= batas_usia_minimal:
        raise ValueError("Usia harus lebih dari 0 tahun!")
    if usia > batas_usia_maksimal:
        raise ValueError("Usia tidak boleh lebih dari {} tahun.".format(batas_usia_maksimal))

    nomor_bulan = NAMA_BULAN.index(nama_bulan) + 1
    try:
        tanggal_lahir = datetime.date(tahun, nomor_bulan, tanggal)
    except ValueError:
        raise ValueError("Tanggal lahir tidak valid. Periksa kembali tanggal, bulan, dan tahun.")
    if tanggal_lahir > datetime.date.today():
        raise ValueError("Tanggal lahir tidak boleh di masa depan.")

    # Hitung usia dari tanggal lahir lalu cocokkan dengan usia yang diketik
    sudah_ulang_tahun = (hari_ini.month, hari_ini.day) >= (tanggal_lahir.month, tanggal_lahir.day)
    usia_hitung = hari_ini.year - tanggal_lahir.year
    if not sudah_ulang_tahun:
        usia_hitung = usia_hitung - 1
    if usia_hitung != usia:
        raise ValueError("Usia ({} tahun) tidak sesuai dengan tanggal lahir (seharusnya {} tahun).".format(
            usia, usia_hitung))
    return nama, usia, tanggal_lahir


def analisis_gejala(gejala_dipilih):
    """
    SISTEM ANALISIS GEJALA (berbasis aturan, bukan diagnosis).
    Untuk setiap penyakit:
      1. Jumlahkan bobot gejala yang cocok dengan pilihan pengguna.
      2. Skor kecocokan = (bobot cocok / total bobot penyakit) x 100.
      3. Penyakit ditampilkan hanya jika:
         - semua gejala "kunci_semua" ada (AND),
         - minimal satu gejala "kunci_salah_satu" ada (OR),
         - minimal 2 gejala cocok, DAN
         - skor kecocokan >= batas_kecocokan.
    Hasil diurutkan dari skor tertinggi dan diambil maksimal 3 kemungkinan.
    """
    daftar_hasil = []
    for nama_penyakit in PENYAKIT:
        data = PENYAKIT[nama_penyakit]
        total_bobot = 0
        skor = 0
        gejala_cocok = []
        for kode in data["bobot"]:
            total_bobot += data["bobot"][kode]
            if kode in gejala_dipilih:
                skor += data["bobot"][kode]
                gejala_cocok.append(kode)
        persen = round(skor / total_bobot * 100)

        semua_ada = all(kode in gejala_dipilih for kode in data["kunci_semua"])
        salah_satu_ada = len(data["kunci_salah_satu"]) == 0 or any(
            kode in gejala_dipilih for kode in data["kunci_salah_satu"])

        if semua_ada and salah_satu_ada and len(gejala_cocok) >= 2 and persen >= batas_kecocokan:
            daftar_hasil.append({"nama": nama_penyakit, "persen": persen, "cocok": gejala_cocok})

    daftar_hasil.sort(key=lambda item: item["persen"], reverse=True)
    return daftar_hasil[:3]


def proses_analisis():
    """Mengambil data formulir, memvalidasi, lalu menyimpan hasil analisis ke session_state."""
    try:
        nama, usia, tanggal_lahir = validasi_biodata(
            st.session_state["in_nama"], st.session_state["in_usia"],
            st.session_state["in_tgl"], st.session_state["in_bln"], st.session_state["in_thn"])
    except ValueError as ve:
        st.session_state["hasil"] = None
        st.error("❌ Peringatan Input Biodata: {}".format(ve))
        return

    gejala_dipilih = []
    for kode in GEJALA:
        if st.session_state["g_" + kode]:
            gejala_dipilih.append(kode)
    if len(gejala_dipilih) == 0:
        st.session_state["hasil"] = None
        st.warning("⚠️ Silakan pilih minimal satu gejala sebelum menekan tombol analisis.")
        return

    st.session_state["hasil"] = {
        "nama": nama,
        "usia": usia,
        "lahir": "{} {} {}".format(tanggal_lahir.day, NAMA_BULAN[tanggal_lahir.month - 1], tanggal_lahir.year),
        "gejala": gejala_dipilih,
        "bahaya": [k for k in gejala_dipilih if k in TANDA_BAHAYA],
        "waspada": [k for k in gejala_dipilih if k in TANDA_WASPADA],
        "kemungkinan": analisis_gejala(gejala_dipilih),
    }


def tampilkan_daftar(daftar):
    """Menampilkan list sebagai poin-poin."""
    for item in daftar:
        st.write("- " + item)


def tampilkan_hasil(hasil):
    """Menampilkan hasil analisis: nama, gejala, peringatan, kemungkinan, saran, dan disclaimer."""
    st.write("---")
    st.subheader("🩺 Hasil Analisis Sementara untuk :green[{}]".format(hasil["nama"]))
    st.caption("Usia {} tahun • Lahir {}".format(hasil["usia"], hasil["lahir"]))

    # Cek apakah ada kemungkinan penyakit yang bersifat darurat (usus buntu)
    ada_darurat = len(hasil["bahaya"]) > 0
    for item in hasil["kemungkinan"]:
        if PENYAKIT[item["nama"]]["darurat"]:
            ada_darurat = True

    # PRIORITAS 1: peringatan tanda bahaya
    if ada_darurat:
        with st.container(border=True):
            st.error("🚨 **PERINGATAN: TERDAPAT TANDA BAHAYA**")
            st.write("Berdasarkan gejala yang Anda pilih, **segera periksakan diri ke fasilitas kesehatan "
                     "atau IGD rumah sakit terdekat**. Jangan menunda dan jangan hanya mengandalkan "
                     "hasil analisis di website ini.")
            if len(hasil["bahaya"]) > 0:
                st.write("Tanda bahaya yang Anda pilih:")
                tampilkan_daftar([GEJALA[k] for k in hasil["bahaya"]])
    elif len(hasil["waspada"]) > 0:
        st.warning("⚠️ **Perlu diwaspadai:** BAB berdarah sebaiknya diperiksakan ke tenaga medis, "
                   "terutama jika terjadi berulang, banyak, atau disertai pusing dan lemas.")

    with st.expander("📋 Gejala yang Anda pilih ({} gejala)".format(len(hasil["gejala"])), expanded=True):
        tampilkan_daftar([GEJALA[k] for k in hasil["gejala"]])

    if len(hasil["kemungkinan"]) == 0:
        st.info("ℹ️ Gejala yang Anda pilih **belum cukup spesifik** untuk menunjukkan kemungkinan "
                "gangguan pencernaan tertentu. Perhatikan kondisi Anda dan konsultasikan dengan tenaga "
                "medis jika keluhan berlanjut.")
    else:
        st.markdown("### 🔎 Kemungkinan Gangguan yang Sesuai")
        st.caption("Skor di bawah hanya menunjukkan **kecocokan gejala Anda dengan aturan di dalam "
                   "program**. Skor ini BUKAN persentase kemungkinan seseorang menderita suatu penyakit.")
        for item in hasil["kemungkinan"]:
            data = PENYAKIT[item["nama"]]
            with st.container(border=True):
                st.markdown("#### {} {}".format(data["ikon"], item["nama"]))
                st.progress(item["persen"] / 100, text="Kecocokan aturan: {}%".format(item["persen"]))
                st.write(data["pengertian"])
                st.write("**Gejala Anda yang sesuai:** " + ", ".join(GEJALA[k] for k in item["cocok"]))
                kol_kiri, kol_kanan = st.columns(2)
                with kol_kiri:
                    st.success("**🩹 Pertolongan pertama yang aman**")
                    tampilkan_daftar(data["pertolongan"])
                with kol_kanan:
                    st.warning("**🏥 Kapan perlu ke tenaga medis**")
                    tampilkan_daftar(data["dokter"])

    st.info(DISCLAIMER)


#==========================================
# INISIALISASI SESSION STATE (data yang harus bertahan)
#==========================================
if "menu" not in st.session_state:
    st.session_state["menu"] = MENU_BERANDA
if "air_ml" not in st.session_state:
    st.session_state["air_ml"] = 0
if "target_air" not in st.session_state:
    st.session_state["target_air"] = 2000
if "riwayat_air" not in st.session_state:
    st.session_state["riwayat_air"] = []
if "tanggal_air" not in st.session_state:
    st.session_state["tanggal_air"] = hari_ini
if "hasil" not in st.session_state:
    st.session_state["hasil"] = None

# Nilai awal formulir deteksi
nilai_awal_form = {"in_nama": "", "in_usia": "", "in_tgl": 1, "in_bln": NAMA_BULAN[0],
                   "in_thn": hari_ini.year - 20}
for kunci_form in nilai_awal_form:
    if kunci_form not in st.session_state:
        st.session_state[kunci_form] = nilai_awal_form[kunci_form]
for kode_gejala in GEJALA:
    if "g_" + kode_gejala not in st.session_state:
        st.session_state["g_" + kode_gejala] = False
for kode_gizi in KATEGORI_GIZI:
    if "gizi_" + kode_gizi not in st.session_state:
        st.session_state["gizi_" + kode_gizi] = False

# Jika hari sudah berganti, jumlah air otomatis diatur ulang
if st.session_state["tanggal_air"] != hari_ini:
    reset_air()
    st.session_state["tanggal_air"] = hari_ini

# Pertahankan isi widget saat pindah menu
kunci_widget = list(nilai_awal_form.keys())
kunci_widget += ["g_" + k for k in GEJALA]
kunci_widget += ["gizi_" + k for k in KATEGORI_GIZI]
pertahankan_state(kunci_widget)

#==========================================
# SIDEBAR: NAVIGASI
#==========================================
with st.sidebar:
    st.title("🌿 DigestCare")
    st.caption("Edukasi & deteksi awal gangguan pencernaan")
    st.write("---")
    st.subheader("🧭 Navigasi")
    menu_terpilih = st.radio("Silakan pilih halaman menu:", PILIHAN_MENU, key="menu")
    st.write("---")
    with st.container(border=True):
        st.markdown("### 📊 Status Sistem")
        st.write(teks_status_aktif)
        st.info("🟢 Server: **Online**\n\n🩺 Fokus: **Kesehatan Pencernaan**")
    st.caption("DigestCare • {}".format(KAMPUS))

#==========================================
# HALAMAN 1: BERANDA
#==========================================
if menu_terpilih == MENU_BERANDA:
    st.image(buat_banner("DigestCare", "Edukasi & Deteksi Awal Gangguan Pencernaan"))

    st.subheader("{}, Selamat Datang di :green[DigestCare] 👋".format(sapaan_waktu))
    st.write("DigestCare adalah website edukasi kesehatan yang membantu Anda **mengenali gejala awal gangguan "
             "pencernaan**, mempelajari **pertolongan pertama yang aman**, dan menerapkan **pola hidup sehat** "
             "lewat kebiasaan minum air putih dan makan makanan bergizi.")
    st.write(teks_status_aktif)
    st.button("🩺 Mulai Deteksi Gejala", on_click=pindah_menu, args=(MENU_DETEKSI,), type="primary")

    # Kartu ringkasan fitur
    kol_a, kol_b, kol_c = st.columns(3)
    with kol_a:
        with st.container(border=True):
            st.markdown("### 🔍 Deteksi Awal")
            st.write("Pilih beberapa gejala sekaligus, lalu lihat kemungkinan gangguan yang sesuai.")
    with kol_b:
        with st.container(border=True):
            st.markdown("### 📚 {} Gangguan".format(len(PENYAKIT)))
            st.write("Pelajari penyebab, gejala, pencegahan, dan pertolongan pertama.")
    with kol_c:
        with st.container(border=True):
            st.markdown("### 💧 Hidup Sehat")
            st.write("Pantau air minum dan kelengkapan makanan bergizi setiap hari.")

    # ---- Edukasi kesehatan ----
    st.write("---")
    st.markdown("## 🌱 Edukasi Menjaga Kesehatan Pencernaan")
    #Poin/Syarat D: Perulangan for (Minggu 5)
    for baris in range(0, len(EDUKASI), 3):
        kolom_edukasi = st.columns(3)
        for posisi in range(3):
            kartu = EDUKASI[baris + posisi]
            with kolom_edukasi[posisi]:
                with st.container(border=True):
                    st.markdown("### {} {}".format(kartu["ikon"], kartu["judul"]))
                    st.write(kartu["isi"])

    kol_piring, kol_tangan = st.columns(2)
    with kol_piring:
        st.markdown("### 🍽️ Pedoman Gizi Seimbang: Isi Piringku")
        st.image(buat_piring_isi_piringku())
        st.caption("Isi Piringku menggambarkan porsi makan dalam satu piring. Selain itu, biasakan juga "
                   "cuci tangan pakai sabun, minum air putih, dan aktif bergerak setiap hari.")
    with kol_tangan:
        st.markdown("### 🧼 Cara Mencuci Tangan yang Benar")
        for nomor in range(len(LANGKAH_CUCI_TANGAN)):
            st.write("**{}.** {}".format(nomor + 1, LANGKAH_CUCI_TANGAN[nomor]))
        st.caption("Lakukan selama 20–30 detik, atau gunakan hand sanitizer jika sabun dan air tidak tersedia.")

    st.markdown("### 💡 Tips Cepat")
    kolom_tips = st.columns(3)
    for idx in range(len(kumpulan_tips)):
        with kolom_tips[idx]:
            st.info(kumpulan_tips[idx])

    # ---- Hydration Tracker & Nutrition Checklist ----
    st.write("---")
    st.markdown("## 🌟 Kebiasaan Sehat Harian")
    kol_air, kol_gizi = st.columns(2)

    with kol_air:
        with st.container(border=True):
            st.markdown("### 💧 Hydration Tracker")
            st.caption("Pelacak minum air putih hari ini")
            # Kolom target: nilai dipertahankan lewat session_state
            st.session_state["input_target"] = st.session_state["target_air"]
            st.number_input("Target minum harian (ml):", min_value=500, max_value=5000, step=100,
                            key="input_target", on_change=simpan_target)

            st.write("Tambah air yang diminum:")
            kolom_tombol = st.columns(len(PILIHAN_AIR))
            for i in range(len(PILIHAN_AIR)):
                with kolom_tombol[i]:
                    st.button("+{} ml".format(PILIHAN_AIR[i]), key="air_{}".format(PILIHAN_AIR[i]),
                              on_click=tambah_air, args=(PILIHAN_AIR[i],))

            air = st.session_state["air_ml"]
            target = st.session_state["target_air"]
            rasio = min(air / target, 1.0)
            kol_m1, kol_m2 = st.columns(2)
            kol_m1.metric("Sudah diminum", "{} ml".format(air))
            kol_m2.metric("Target harian", "{} ml".format(target))
            st.progress(rasio, text="Progres: {}%".format(int(rasio * 100)))

            if air >= target:
                st.success("🎉 Target tercapai! Terus pertahankan kebiasaan baik ini.")
            else:
                st.warning("Target belum tercapai. Masih kurang **{} ml** lagi.".format(target - air))

            if len(st.session_state["riwayat_air"]) > 0:
                catatan = ", ".join("+{}".format(j) for j in st.session_state["riwayat_air"])
                st.caption("Riwayat hari ini (ml): " + catatan)
            kol_r1, kol_r2 = st.columns(2)
            with kol_r1:
                st.button("↩️ Batalkan terakhir", on_click=batalkan_air_terakhir)
            with kol_r2:
                st.button("🔄 Reset", on_click=reset_air)
            st.caption("Kebutuhan cairan tiap orang berbeda, tergantung usia, aktivitas, dan cuaca.")

    with kol_gizi:
        with st.container(border=True):
            st.markdown("### 🥗 Nutrition Checklist")
            st.caption("Centang kategori makanan yang sudah Anda konsumsi hari ini")
            jumlah_centang = 0
            belum_dimakan = []
            for kode in KATEGORI_GIZI:
                ikon, nama_gizi, contoh = KATEGORI_GIZI[kode]
                st.checkbox("{} {} ({})".format(ikon, nama_gizi, contoh), key="gizi_" + kode)
                if st.session_state["gizi_" + kode]:
                    jumlah_centang += 1
                else:
                    belum_dimakan.append(nama_gizi.lower())

            st.progress(jumlah_centang / len(KATEGORI_GIZI),
                        text="{} dari {} kategori terpenuhi".format(jumlah_centang, len(KATEGORI_GIZI)))
            if jumlah_centang == len(KATEGORI_GIZI):
                st.success("✅ Hebat! Makanan Anda hari ini sudah lengkap dan bergizi seimbang.")
            elif jumlah_centang >= 3:
                st.info("👍 Sudah cukup baik. Coba lengkapi dengan: {}.".format(", ".join(belum_dimakan)))
            elif jumlah_centang > 0:
                st.warning("⚠️ Makanan Anda belum lengkap. Tambahkan: {}.".format(", ".join(belum_dimakan)))
            else:
                st.caption("Belum ada kategori yang dicentang.")

#==========================================
# HALAMAN 2: DETEKSI PENYAKIT
#==========================================
elif menu_terpilih == MENU_DETEKSI:
    st.image(buat_banner("Deteksi Penyakit", "Isi biodata dan pilih gejala yang Anda rasakan"))
    st.info(DISCLAIMER)

    with st.form("form_deteksi"):
        st.markdown("### 👤 1. Biodata Pengguna")
        kol_nama, kol_usia = st.columns(2)
        with kol_nama:
            st.text_input("Nama lengkap:", placeholder="Contoh: Budi Santoso", key="in_nama")
        with kol_usia:
            st.text_input("Usia (tahun):", placeholder="Contoh: 20", key="in_usia")

        st.write("Tanggal lahir:")
        kol_tgl, kol_bln, kol_thn = st.columns(3)
        with kol_tgl:
            st.selectbox("Tanggal", list(range(1, 32)), key="in_tgl")
        with kol_bln:
            st.selectbox("Bulan", NAMA_BULAN, key="in_bln")
        with kol_thn:
            st.number_input("Tahun", min_value=1900, max_value=hari_ini.year, step=1, key="in_thn")

        st.markdown("### 🤒 2. Pilih Gejala yang Dialami")
        st.caption("Anda dapat memilih lebih dari satu gejala.")
        for judul_kategori in KATEGORI_GEJALA:
            with st.expander(judul_kategori, expanded=True):
                kolom_gejala = st.columns(2)
                daftar_kode = KATEGORI_GEJALA[judul_kategori]
                for i in range(len(daftar_kode)):
                    with kolom_gejala[i % 2]:
                        st.checkbox(GEJALA[daftar_kode[i]], key="g_" + daftar_kode[i])

        with st.expander("🚨 Tanda Bahaya (centang jika Anda mengalaminya)", expanded=True):
            kolom_bahaya = st.columns(2)
            for i in range(len(KATEGORI_BAHAYA)):
                with kolom_bahaya[i % 2]:
                    st.checkbox(GEJALA[KATEGORI_BAHAYA[i]], key="g_" + KATEGORI_BAHAYA[i])

        tombol_analisis = st.form_submit_button("🚀 Mulai Analisis Gejala", type="primary")

    if tombol_analisis:
        proses_analisis()

    if st.session_state["hasil"] is not None:
        tampilkan_hasil(st.session_state["hasil"])

#==========================================
# HALAMAN 3: INFORMASI KESEHATAN
#==========================================
elif menu_terpilih == MENU_INFO:
    st.image(buat_banner("Informasi Kesehatan", "Kenali 9 gangguan pencernaan yang umum terjadi"))
    st.image(buat_peta_pencernaan())
    st.caption("Ilustrasi sederhana alur saluran pencernaan dan bagian yang sering terkena gangguan.")

    pilihan_filter = st.selectbox("Pilih penyakit:", ["Tampilkan semua"] + list(PENYAKIT.keys()))

    for nama_penyakit in PENYAKIT:
        if pilihan_filter != "Tampilkan semua" and pilihan_filter != nama_penyakit:
            continue
        data = PENYAKIT[nama_penyakit]
        with st.expander("{} {}".format(data["ikon"], nama_penyakit), expanded=(pilihan_filter != "Tampilkan semua")):
            if data["darurat"]:
                st.error("🚨 Kondisi ini dapat berbahaya. Segera cari pertolongan medis jika dicurigai.")
            st.markdown("**📖 Pengertian**")
            st.write(data["pengertian"])
            kol_kiri, kol_kanan = st.columns(2)
            with kol_kiri:
                st.markdown("**🔎 Penyebab / Faktor Risiko**")
                tampilkan_daftar(data["penyebab"])
                st.markdown("**🤒 Gejala Umum**")
                tampilkan_daftar(data["gejala"])
                st.markdown("**🛡️ Cara Pencegahan**")
                tampilkan_daftar(data["pencegahan"])
            with kol_kanan:
                st.success("**🩹 Pertolongan Pertama / Langkah Awal yang Aman**")
                tampilkan_daftar(data["pertolongan"])
                st.warning("**🏥 Kapan Harus ke Dokter**")
                tampilkan_daftar(data["dokter"])

    st.write("---")
    st.markdown("### 📋 Cakupan Gejala pada Sistem Deteksi")
    st.write("Sistem DigestCare dapat membaca **{} gejala**, di antaranya: {}.".format(
        len(DAFTAR_GEJALA), ", ".join(DAFTAR_GEJALA[:8]).lower()))
    st.info(DISCLAIMER)

#==========================================
# HALAMAN 4: TENTANG KAMI
#==========================================
elif menu_terpilih == MENU_TENTANG:
    st.image(buat_banner("Tentang Kami", "Kenali tim di balik DigestCare"))

    kol_proyek, kol_tujuan = st.columns(2)
    with kol_proyek:
        with st.container(border=True):
            st.markdown("### 🌿 Tentang DigestCare")
            st.write("DigestCare adalah website edukasi kesehatan yang dibuat dengan **Python** dan "
                     "**Streamlit**. Website ini membantu pengguna mengenali gejala awal gangguan "
                     "pencernaan dan memperoleh informasi pertolongan pertama yang aman.")
            st.caption("Dikembangkan dari proyek awal HealthWeb.")
    with kol_tujuan:
        with st.container(border=True):
            st.markdown("### 🎯 Tujuan Pembuatan")
            tampilkan_daftar([
                "Memberikan edukasi mengenai kesehatan pencernaan",
                "Membantu mengenali kemungkinan gangguan pencernaan dari kombinasi gejala",
                "Memberikan informasi pertolongan pertama yang aman",
                "Memberikan informasi berbagai gangguan pencernaan",
                "Mengajak pengguna hidup sehat: minum air putih dan makan bergizi",
            ])

    kol_tim, kol_akademik = st.columns(2)
    with kol_tim:
        with st.container(border=True):
            st.markdown("### 👥 Anggota Kelompok")
            for nomor in range(len(NAMA_ANGGOTA)):
                st.write("{}. {}".format(nomor + 1, NAMA_ANGGOTA[nomor]))
    with kol_akademik:
        with st.container(border=True):
            st.markdown("### 🎓 Informasi Akademik")
            st.write("**Kampus:** {}".format(KAMPUS))
            st.write("**Program Studi:** {}".format(PROGRAM_STUDI))
            st.write("**Kelas:** {}".format(KELAS))
            st.write("**Mata Kuliah:** {}".format(MATA_KULIAH))
            st.write("**Dosen Pengampu:** {}".format(DOSEN))

    with st.container(border=True):
        st.markdown("### 🛠️ Teknologi yang Digunakan")
        st.write("Python • Streamlit • Pillow (untuk membuat ilustrasi)")

    st.info(DISCLAIMER)
