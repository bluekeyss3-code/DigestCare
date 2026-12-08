"""DigestCare | UAS Dasar Pemrograman | Python + Streamlit saja (tanpa HTML/CSS/JS), dikembangkan dari App_Kesehatan.py"""

#Poin/Syarat G: Modul/Import - (Minggu 7 & 10)
import datetime
import streamlit as st
from PIL import Image, ImageDraw, ImageFont   # menggambar ilustrasi dengan Python
#Poin/Syarat A: Tipe Data dan Variabel (String & Integer)
judul_aplikasi = "DigestCare - Edukasi & Deteksi Awal Pencernaan"
ikon_aplikasi = "🌿"
batas_usia_minimal = 0        # usia harus LEBIH dari nilai ini
batas_usia_maksimal = 120
batas_kecocokan = 35          # ambang skor kecocokan aturan (persen)
st.set_page_config(page_title=judul_aplikasi, page_icon=ikon_aplikasi, layout="wide")

# ===== DATA KELOMPOK (silakan ubah) =====
NAMA_ANGGOTA = ["Nama Anggota 1", "Nama Anggota 2", "Nama Anggota 3", "Nama Anggota 4"]
KELAS, PROGRAM_STUDI = "Isi kelas di sini", "Isi program studi di sini"
KAMPUS, MATA_KULIAH, DOSEN = "Universitas Bina Sarana Informatika", "Dasar Pemrograman", "Isi nama dosen di sini"

#Poin/Syarat B: String (.format()) & Operator (Minggu 3)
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
    "apabila keluhan semakin parah, muncul tanda bahaya, atau kondisi kesehatan tidak membaik.")

#Poin/Syarat C: Percabangan if, elif, else (Minggu 4)
jam_sekarang = datetime.datetime.now().hour
if jam_sekarang < 11:
    sapaan_waktu = "Selamat Pagi"
elif jam_sekarang < 15:
    sapaan_waktu = "Selamat Siang"
elif jam_sekarang < 18:
    sapaan_waktu = "Selamat Sore"
else:
    sapaan_waktu = "Selamat Malam"

#Poin/Syarat E: Tuple & List (Minggu 6)
MENU_BERANDA, MENU_DETEKSI = "🏠 Beranda", "🩺 Deteksi Penyakit"
MENU_INFO, MENU_TENTANG = "📚 Informasi Kesehatan", "👥 Tentang Kami"
PILIHAN_MENU = (MENU_BERANDA, MENU_DETEKSI, MENU_INFO, MENU_TENTANG)   # tuple
PILIHAN_AIR = (150, 200, 250, 500)                                      # tuple (ml)
EDUKASI = [   # (ikon, judul, isi)
    ("🧼", "Cuci Tangan Benar", "Cuci tangan pakai sabun dengan air mengalir 20–30 detik: sebelum makan, sebelum memasak, dan setelah dari toilet."),
    ("🍽️", "Gizi Seimbang", "Ikuti Isi Piringku: makanan pokok, lauk-pauk, sayur, dan buah dalam porsi seimbang di setiap waktu makan."),
    ("🥦", "Sayur & Buah", "Serat dari sayur dan buah membantu BAB lancar. Biasakan ada sayur dan buah setiap kali makan."),
    ("💧", "Cukupi Cairan", "Minum air putih teratur sepanjang hari. Kebutuhan tiap orang berbeda tergantung usia, aktivitas, dan cuaca."),
    ("🧺", "Makanan Bersih", "Cuci bahan makanan, masak hingga matang, simpan di wadah tertutup, dan jangan makan makanan basi."),
    ("⏰", "Makan Teratur", "Makan pada jam teratur, kunyah perlahan, jangan menunda BAB, dan hindari mengejan terlalu keras.")]
LANGKAH_CUCI_TANGAN = ["Basahi tangan, beri sabun, gosok **telapak tangan**.", "Gosok **punggung tangan** kanan dan kiri.",
                       "Gosok **sela-sela jari**.", "Gosok **punggung jari** (jari saling mengunci).",
                       "Putar **ibu jari** bergantian.", "Gosok **ujung jari dan kuku**, bilas, lalu keringkan dengan lap bersih."]

# Dictionary gejala: kode -> teks yang ditampilkan
GEJALA = {
    "mual": "Mual", "muntah": "Muntah", "pusing": "Pusing", "sakit_kepala": "Sakit kepala",
    "diare": "Diare atau BAB cair", "sembelit": "Sembelit atau sulit BAB", "nyeri_perut": "Nyeri perut",
    "kembung": "Perut kembung", "cepat_kenyang": "Cepat kenyang / perut terasa penuh",
    "nyeri_ulu_hati": "Nyeri ulu hati", "panas_dada": "Sensasi panas di dada",
    "rasa_asam": "Rasa asam atau pahit naik ke mulut", "nafsu_turun": "Nafsu makan menurun",
    "demam": "Demam", "demam_bertahap": "Demam naik bertahap (sore/malam hari)", "lemas": "Lemas",
    "bb_turun": "Penurunan berat badan tanpa sebab yang jelas", "bab_darah": "BAB berdarah (darah merah segar)",
    "bab_lendir": "BAB berlendir", "nyeri_bab": "Nyeri atau harus mengejan keras saat BAB",
    "benjolan_anus": "Benjolan atau rasa tidak nyaman di anus", "nyeri_kanan_bawah": "Nyeri pada bagian kanan bawah perut",
    "nyeri_pusar": "Nyeri awalnya di sekitar pusar, lalu berpindah ke kanan bawah",
    "nyeri_gerak": "Nyeri perut bertambah saat bergerak, batuk, atau berjalan",
    # --- tanda bahaya ---
    "nyeri_berat": "Nyeri perut sangat berat atau semakin memburuk", "bab_hitam": "BAB berwarna hitam (seperti aspal)",
    "muntah_terus": "Muntah terus-menerus sehingga tidak dapat minum",
    "dehidrasi": "Tanda dehidrasi (mulut sangat kering, jarang BAK, mata cekung)",
    "demam_lemas": "Demam tinggi disertai tubuh sangat lemah",
    "kanan_bawah_memburuk": "Nyeri perut kanan bawah yang semakin memburuk", "pingsan": "Pingsan atau penurunan kesadaran"}
DAFTAR_GEJALA = list(GEJALA.values())
TANDA_BAHAYA = ("nyeri_berat", "bab_hitam", "muntah_terus", "dehidrasi", "demam_lemas", "kanan_bawah_memburuk", "pingsan")
KATEGORI_GEJALA = {
    "🍽️ Lambung & Kerongkongan": ["mual", "muntah", "nyeri_ulu_hati", "panas_dada", "rasa_asam", "kembung", "cepat_kenyang", "nafsu_turun"],
    "🚽 Buang Air Besar": ["diare", "sembelit", "bab_darah", "bab_lendir", "nyeri_bab", "benjolan_anus"],
    "🤕 Nyeri Perut": ["nyeri_perut", "nyeri_kanan_bawah", "nyeri_pusar", "nyeri_gerak"],
    "🌡️ Keluhan Umum": ["demam", "demam_bertahap", "sakit_kepala", "pusing", "lemas", "bb_turun"],
    "🚨 Tanda Bahaya (centang jika Anda mengalaminya)": list(TANDA_BAHAYA)}
TANDA_WASPADA = ("bab_darah",)

# Dictionary penyakit. bobot = nilai tiap gejala; kunci_semua = harus ada semua (AND); kunci_salah_satu = minimal satu (OR)
PENYAKIT = {
    "Maag (Gastritis)": dict(ikon="🔥", darurat=False, kunci_semua=[], kunci_salah_satu=["nyeri_ulu_hati"],
        bobot={"nyeri_ulu_hati": 3, "mual": 2, "kembung": 2, "cepat_kenyang": 1, "nafsu_turun": 1, "muntah": 1, "nyeri_perut": 1, "bab_hitam": 1},
        pengertian="Maag (gastritis) adalah peradangan atau iritasi pada dinding lambung, biasanya terasa perih di ulu hati.",
        penyebab=["Pola makan tidak teratur", "Makanan pedas, asam, atau berlemak", "Kopi, alkohol, merokok, dan stres", "Infeksi bakteri H. pylori"], gejala=["Perih di ulu hati", "Mual", "Perut kembung", "Cepat kenyang", "Nafsu makan menurun"],
        pencegahan=["Makan teratur, porsi kecil tapi sering", "Kurangi makanan pemicu", "Kelola stres", "Hindari rokok dan alkohol"], pertolongan=["Makan teratur dengan porsi kecil", "Hindari makanan pedas, asam, berlemak, dan kopi", "Jangan langsung berbaring setelah makan", "Istirahat cukup"],
        dokter=["Keluhan berulang atau lebih dari 2 minggu", "Muntah darah atau BAB hitam", "Berat badan turun tanpa sebab", "Nyeri perut hebat"]),
    "GERD (Gastroesophageal Reflux Disease)": dict(ikon="♨️", darurat=False, kunci_semua=[], kunci_salah_satu=["panas_dada", "rasa_asam"],
        bobot={"panas_dada": 3, "rasa_asam": 3, "nyeri_ulu_hati": 1, "kembung": 1, "mual": 1},
        pengertian="GERD terjadi ketika asam lambung naik kembali ke kerongkongan sehingga dada terasa panas dan mulut terasa asam.",
        penyebab=["Katup kerongkongan-lambung melemah", "Makan terlalu banyak atau dekat waktu tidur", "Berat badan berlebih dan kehamilan", "Makanan pemicu dan merokok"], gejala=["Sensasi panas di dada", "Rasa asam naik ke mulut", "Nyeri ulu hati", "Kembung dan mual"],
        pencegahan=["Makan porsi lebih kecil", "Jangan berbaring 2–3 jam setelah makan", "Jaga berat badan ideal", "Hindari pemicu dan rokok"], pertolongan=["Duduk tegak dan longgarkan pakaian ketat", "Makan porsi kecil", "Posisikan kepala lebih tinggi saat tidur", "Hindari makanan pemicu"],
        dokter=["Keluhan sering berulang", "Sulit atau nyeri saat menelan", "Berat badan turun atau muntah berulang", "Nyeri dada hebat (segera ke IGD)"]),
    "Diare": dict(ikon="💦", darurat=False, kunci_semua=["diare"], kunci_salah_satu=[],
        bobot={"diare": 4, "nyeri_perut": 1, "lemas": 1, "mual": 1, "demam": 1, "kembung": 1, "nafsu_turun": 1, "dehidrasi": 2},
        pengertian="Diare adalah BAB cair, biasanya lebih dari 3 kali sehari. Bahaya utamanya adalah kehilangan cairan (dehidrasi).",
        penyebab=["Infeksi virus, bakteri, atau parasit", "Makanan atau air tidak bersih", "Intoleransi makanan", "Efek samping obat tertentu"], gejala=["BAB cair dan sering", "Mulas atau nyeri perut", "Mual", "Lemas, kadang demam"],
        pencegahan=["Cuci tangan pakai sabun", "Makan makanan matang dan bersih", "Minum air yang dimasak", "Jaga kebersihan alat makan"], pertolongan=["Minum air putih sedikit demi sedikit tapi sering", "Gunakan oralit sesuai petunjuk kemasan", "Makan makanan lunak porsi kecil", "Istirahat cukup"],
        dokter=["BAB berdarah atau hitam", "Tidak bisa minum atau ada tanda dehidrasi", "Demam tinggi atau nyeri perut hebat", "Lebih dari 2 hari (bayi, anak, lansia lebih cepat)"]),
    "Sembelit (Konstipasi)": dict(ikon="🧱", darurat=False, kunci_semua=[], kunci_salah_satu=["sembelit"],
        bobot={"sembelit": 4, "nyeri_bab": 2, "kembung": 2, "nyeri_perut": 1, "nafsu_turun": 1},
        pengertian="Sembelit adalah BAB jarang (kurang dari 3 kali seminggu) dengan tinja keras dan sulit keluar.",
        penyebab=["Kurang serat dan kurang minum", "Jarang bergerak", "Sering menunda BAB", "Stres atau efek obat tertentu"], gejala=["BAB jarang dan sulit", "Tinja keras", "Harus mengejan", "Perut kembung"],
        pencegahan=["Makan sayur dan buah setiap hari", "Cukupi cairan", "Rutin bergerak", "Jangan menunda BAB"], pertolongan=["Cukupi cairan tubuh", "Perbanyak makanan berserat", "Aktivitas fisik ringan seperti jalan kaki", "BAB pada waktu teratur"],
        dokter=["Lebih dari 2–3 minggu", "BAB berdarah atau nyeri perut hebat", "Berat badan turun tanpa sebab", "Perut sangat kembung dan tidak bisa buang angin"]),
    "Ambeien (Wasir)": dict(ikon="🔴", darurat=False, kunci_semua=[], kunci_salah_satu=["benjolan_anus", "bab_darah"],
        bobot={"bab_darah": 3, "benjolan_anus": 3, "nyeri_bab": 2, "sembelit": 1},
        pengertian="Ambeien (wasir) adalah pembengkakan pembuluh darah di sekitar anus yang bisa menimbulkan benjolan dan darah merah segar saat BAB.",
        penyebab=["Sering mengejan keras", "Sembelit atau diare lama", "Terlalu lama duduk di toilet", "Kehamilan dan berat badan berlebih"], gejala=["Darah merah segar saat BAB", "Benjolan di sekitar anus", "Nyeri, gatal, atau tidak nyaman di anus"],
        pencegahan=["Makan tinggi serat", "Cukupi cairan", "Hindari mengejan keras", "Jangan duduk lama di toilet"], pertolongan=["Perbanyak serat dan air putih agar tinja lunak", "Hindari mengejan dan duduk lama di toilet", "Rendam area anus dengan air hangat", "Jaga kebersihan area anus"],
        dokter=["Perdarahan banyak atau berulang", "BAB hitam atau pusing hebat", "Benjolan sangat nyeri atau tidak membaik dalam 1 minggu", "Baru pertama kali BAB berdarah di atas usia 40 tahun"]),
    "Radang Usus (Inflammatory Bowel Disease/IBD)": dict(ikon="🧬", darurat=False, kunci_semua=[], kunci_salah_satu=["bab_lendir", "bb_turun"],
        bobot={"bab_lendir": 3, "bb_turun": 3, "diare": 2, "bab_darah": 2, "nyeri_perut": 2, "lemas": 1, "demam": 1, "nafsu_turun": 1},
        pengertian="IBD adalah peradangan jangka panjang pada saluran pencernaan. Gejalanya hilang-timbul dan perlu penanganan tenaga kesehatan.",
        penyebab=["Penyebab pasti belum diketahui", "Gangguan sistem kekebalan tubuh", "Faktor keturunan dan lingkungan"], gejala=["Diare berulang atau lama", "BAB berlendir atau berdarah", "Nyeri perut", "Berat badan turun, lemas"],
        pencegahan=["Belum ada pencegahan pasti", "Hindari merokok", "Kelola stres", "Periksa sejak gejala awal"], pertolongan=["Segera lakukan pemeriksaan medis", "Catat frekuensi BAB dan keluhan", "Jaga asupan cairan", "Ikuti penanganan tenaga kesehatan"],
        dokter=["Diare atau nyeri perut berminggu-minggu", "Ada darah pada BAB", "Berat badan turun tanpa sebab", "Demam atau lemas berkepanjangan"]),
    "Usus Buntu (Apendisitis)": dict(ikon="🚨", darurat=True, kunci_semua=[], kunci_salah_satu=["nyeri_kanan_bawah", "kanan_bawah_memburuk"],
        bobot={"nyeri_kanan_bawah": 5, "kanan_bawah_memburuk": 3, "nyeri_pusar": 2, "nyeri_gerak": 2, "nafsu_turun": 2, "mual": 1, "muntah": 1, "demam": 1},
        pengertian="Usus buntu (apendisitis) adalah peradangan pada usus buntu di perut kanan bawah. Dapat berbahaya jika terlambat ditangani.",
        penyebab=["Penyumbatan usus buntu (misalnya tinja mengeras)", "Pembengkakan jaringan sekitarnya", "Infeksi"], gejala=["Nyeri dari sekitar pusar pindah ke kanan bawah", "Nyeri bertambah saat bergerak atau batuk", "Mual, muntah, dan demam", "Nafsu makan hilang"],
        pencegahan=["Tidak ada pencegahan pasti", "Pola makan tinggi serat membantu pencernaan tetap sehat"], pertolongan=["Segera dapatkan pemeriksaan medis, jangan menunda", "Jangan mengonsumsi obat pencahar", "Jangan mengompres hangat perut", "Hindari makan dan minum dulu sampai diperiksa"],
        dokter=["SEGERA ke IGD jika dicurigai usus buntu", "Nyeri kanan bawah makin berat", "Perut keras, demam tinggi, atau muntah terus-menerus"]),
    "Muntaber (Gastroenteritis)": dict(ikon="🤢", darurat=False, kunci_semua=["muntah", "diare"], kunci_salah_satu=[],
        bobot={"muntah": 3, "diare": 3, "mual": 2, "dehidrasi": 2, "muntah_terus": 2, "nyeri_perut": 1, "lemas": 1, "demam": 1},
        pengertian="Muntaber (gastroenteritis) adalah radang lambung dan usus yang menyebabkan muntah dan diare bersamaan.",
        penyebab=["Infeksi virus (rotavirus, norovirus) atau bakteri", "Makanan atau minuman terkontaminasi", "Kebersihan tangan kurang"], gejala=["Muntah", "BAB cair", "Mual dan nyeri perut", "Demam dan lemas"],
        pencegahan=["Cuci tangan pakai sabun", "Makan makanan matang dan bersih", "Minum air yang dimasak", "Vaksin rotavirus bayi sesuai anjuran dokter"], pertolongan=["Minum sedikit demi sedikit tapi sering", "Gunakan oralit sesuai petunjuk kemasan", "Istirahat cukup", "Hindari makanan padat berat sampai muntah mereda"],
        dokter=["Tidak bisa minum atau muntah terus-menerus", "Tanda dehidrasi", "Muntah atau BAB berdarah", "Lebih dari 2 hari, atau pada bayi, anak, dan lansia"]),
    "Tifus (Demam Tifoid)": dict(ikon="🌡️", darurat=False, kunci_semua=[], kunci_salah_satu=["demam", "demam_bertahap"],
        bobot={"demam": 3, "demam_bertahap": 2, "sakit_kepala": 2, "lemas": 2, "demam_lemas": 2, "nafsu_turun": 1, "mual": 1, "nyeri_perut": 1, "diare": 1, "sembelit": 1},
        pengertian="Tifus (demam tifoid) adalah infeksi bakteri Salmonella typhi yang menular lewat makanan atau minuman tercemar.",
        penyebab=["Makanan atau minuman terkontaminasi", "Kebersihan tangan dan makanan kurang", "Kontak dengan penderita atau pembawa kuman"], gejala=["Demam naik bertahap (sore/malam)", "Sakit kepala", "Lemas dan nafsu makan turun", "Nyeri perut, diare atau sembelit"],
        pencegahan=["Cuci tangan pakai sabun", "Konsumsi makanan dan minuman matang", "Gunakan air bersih", "Tanyakan dokter tentang vaksin tifoid"], pertolongan=["Segera periksa ke tenaga medis (biasanya perlu tes darah)", "Istirahat cukup", "Perbanyak minum", "Makan makanan lunak"],
        dokter=["Demam lebih dari 3 hari", "Sakit kepala hebat atau sangat lemah", "Nyeri perut hebat atau BAB hitam", "Kesadaran menurun (segera ke IGD)"]),
}
KATEGORI_GIZI = {   # kode -> (ikon, nama, contoh)
    "pokok": ("🍚", "Makanan pokok", "nasi, jagung, kentang, ubi"), "lauk": ("🍗", "Lauk-pauk / protein", "ikan, telur, ayam, tempe"),
    "sayur": ("🥬", "Sayur-sayuran", "bayam, wortel, brokoli"), "buah": ("🍌", "Buah-buahan", "pisang, pepaya, jeruk"),
    "kalsium": ("🥛", "Sumber kalsium", "susu, yogurt, keju, ikan teri")}

# ===== ILUSTRASI (digambar dengan Python + Pillow) =====
def ambil_font(ukuran):
    for nama in ("DejaVuSans-Bold.ttf", "arialbd.ttf", "Arial Bold.ttf", "arial.ttf"):
        try:
            return ImageFont.truetype(nama, ukuran)
        except OSError:
            continue
    try:
        return ImageFont.load_default(size=ukuran)
    except TypeError:
        return ImageFont.load_default()

def teks_tengah(pena, x, y, teks, ukuran, warna):
    font = ambil_font(ukuran)
    kotak = pena.textbbox((0, 0), teks, font=font)
    pena.text((x - (kotak[2] - kotak[0]) / 2, y), teks, font=font, fill=warna)

@st.cache_data
def buat_banner(judul, subjudul):
    gambar = Image.new("RGB", (1200, 300))
    pena = ImageDraw.Draw(gambar)
    for x in range(1200):   # gradasi mint -> biru muda
        pena.line([(x, 0), (x, 300)], fill=(int(190 + 5 * x / 1200), int(236 - 14 * x / 1200), int(218 + 30 * x / 1200)))
    pena.ellipse((60, 80, 200, 220), fill="white")                                  # logo
    pena.rounded_rectangle((110, 100, 150, 200), radius=8, fill=(46, 158, 131))
    pena.rounded_rectangle((80, 130, 180, 170), radius=8, fill=(46, 158, 131))
    pena.text((240, 85), judul, font=ambil_font(76), fill=(22, 90, 80))
    pena.text((244, 190), subjudul, font=ambil_font(30), fill=(40, 110, 110))
    pena.ellipse((988, 118, 1072, 202), fill=(120, 190, 235))                       # tetes air
    pena.polygon([(1030, 68), (991, 150), (1069, 150)], fill=(120, 190, 235))
    pena.ellipse((1085, 150, 1165, 230), fill=(240, 130, 120))                      # apel
    pena.ellipse((1112, 112, 1152, 142), fill=(110, 190, 120))
    return gambar

@st.cache_data
def buat_piring_isi_piringku():
    gambar = Image.new("RGB", (900, 520), (244, 251, 248))
    pena = ImageDraw.Draw(gambar)
    pena.ellipse((30, 30, 490, 490), fill="white", outline=(190, 215, 210), width=6)
    irisan = [("Makanan pokok", 120, (245, 222, 150), "± 1/3 piring"), ("Sayur-sayuran", 120, (150, 208, 160), "± 1/3 piring"),
              ("Lauk-pauk", 60, (240, 178, 168), "± 1/6 piring"), ("Buah-buahan", 60, (250, 200, 130), "± 1/6 piring")]
    awal, y = -90, 110
    for nama, sudut, warna, ket in irisan:
        pena.pieslice((40, 40, 480, 480), awal, awal + sudut, fill=warna, outline="white", width=5)
        pena.rounded_rectangle((540, y, 580, y + 40), radius=8, fill=warna)
        pena.text((600, y - 6), nama, font=ambil_font(30), fill=(30, 80, 75))
        pena.text((600, y + 28), ket, font=ambil_font(22), fill=(80, 120, 115))
        awal, y = awal + sudut, y + 90
    return gambar

#Poin/Syarat F: Fungsi (Minggu 9)
def pindah_menu(tujuan):   # dipanggil tombol untuk berpindah halaman
    st.session_state["menu"] = tujuan

def tambah_air(jumlah):   # menambah jumlah air yang diminum
    st.session_state["air_ml"] += jumlah

def reset_air():   # mengatur ulang jumlah air menjadi 0
    st.session_state["air_ml"] = 0

def simpan_target():   # simpan target harian ke penyimpanan tetap
    st.session_state["target_air"] = st.session_state["input_target"]

def tampilkan_daftar(daftar):   # menampilkan list sebagai poin-poin
    for item in daftar:
        st.write("- " + item)

#Poin/Syarat G: Modul & Eksepsi try - except & raise (Minggu 7 & 10)
def validasi_biodata(nama_input, usia_input, tanggal, nama_bulan, tahun):
    """Memeriksa biodata. Jika salah -> raise ValueError. Jika benar -> (nama, usia, tanggal_lahir)."""
    nama = nama_input.strip().title()
    if nama == "":
        raise ValueError("Nama lengkap wajib diisi.")
    if not nama.replace(" ", "").replace(".", "").replace("'", "").isalpha():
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
    try:
        lahir = datetime.date(tahun, NAMA_BULAN.index(nama_bulan) + 1, tanggal)
    except ValueError:
        raise ValueError("Tanggal lahir tidak valid. Periksa kembali tanggal, bulan, dan tahun.")
    if lahir > hari_ini:
        raise ValueError("Tanggal lahir tidak boleh di masa depan.")
    usia_hitung = hari_ini.year - lahir.year - ((hari_ini.month, hari_ini.day) < (lahir.month, lahir.day))
    if usia_hitung != usia:
        raise ValueError("Usia ({} tahun) tidak sesuai dengan tanggal lahir (seharusnya {} tahun).".format(usia, usia_hitung))
    return nama, usia, lahir

def analisis_gejala(gejala_dipilih):
    """
    SISTEM ANALISIS GEJALA (berbasis aturan, bukan diagnosis). Untuk setiap penyakit:
    1. Jumlahkan bobot gejala yang cocok; skor = bobot cocok / total bobot x 100.
    2. Tampilkan jika: semua kunci_semua ada (AND), minimal satu kunci_salah_satu ada (OR),
       minimal 2 gejala cocok, dan skor >= batas_kecocokan.
    3. Urutkan dari skor tertinggi, ambil maksimal 3 kemungkinan.
    """
    hasil = []
    for nama in PENYAKIT:
        data = PENYAKIT[nama]
        total, skor, cocok = 0, 0, []
        for kode in data["bobot"]:
            total += data["bobot"][kode]
            if kode in gejala_dipilih:
                skor += data["bobot"][kode]
                cocok.append(kode)
        persen = round(skor / total * 100)
        semua_ada = all(k in gejala_dipilih for k in data["kunci_semua"])
        salah_satu = len(data["kunci_salah_satu"]) == 0 or any(k in gejala_dipilih for k in data["kunci_salah_satu"])
        if semua_ada and salah_satu and len(cocok) >= 2 and persen >= batas_kecocokan:
            hasil.append({"nama": nama, "persen": persen, "cocok": cocok})
    hasil.sort(key=lambda item: item["persen"], reverse=True)
    return hasil[:3]

def proses_analisis():
    s = st.session_state
    try:
        nama, usia, lahir = validasi_biodata(s["in_nama"], s["in_usia"], s["in_tgl"], s["in_bln"], s["in_thn"])
    except ValueError as ve:
        s["hasil"] = None
        st.error("❌ Peringatan Input Biodata: {}".format(ve))
        return
    dipilih = [kode for kode in GEJALA if s["g_" + kode]]
    if len(dipilih) == 0:
        s["hasil"] = None
        st.warning("⚠️ Silakan pilih minimal satu gejala sebelum menekan tombol analisis.")
        return
    s["hasil"] = {"nama": nama, "usia": usia, "gejala": dipilih,
                  "lahir": "{} {} {}".format(lahir.day, NAMA_BULAN[lahir.month - 1], lahir.year),
                  "bahaya": [k for k in dipilih if k in TANDA_BAHAYA], "waspada": [k for k in dipilih if k in TANDA_WASPADA],
                  "kemungkinan": analisis_gejala(dipilih)}

def tampilkan_hasil(h):
    st.write("---")
    st.subheader("🩺 Hasil Analisis Sementara untuk :green[{}]".format(h["nama"]))
    st.caption("Usia {} tahun • Lahir {}".format(h["usia"], h["lahir"]))
    ada_darurat = len(h["bahaya"]) > 0 or any(PENYAKIT[k["nama"]]["darurat"] for k in h["kemungkinan"])
    if ada_darurat:   # PRIORITAS: peringatan tanda bahaya
        with st.container(border=True):
            st.error("🚨 **PERINGATAN: TERDAPAT TANDA BAHAYA**")
            st.write("**Segera periksakan diri ke fasilitas kesehatan atau IGD rumah sakit terdekat.** "
                     "Jangan menunda dan jangan hanya mengandalkan hasil analisis di website ini.")
            tampilkan_daftar([GEJALA[k] for k in h["bahaya"]])
    elif len(h["waspada"]) > 0:
        st.warning("⚠️ **Perlu diwaspadai:** BAB berdarah sebaiknya diperiksakan ke tenaga medis, "
                   "terutama jika berulang, banyak, atau disertai pusing dan lemas.")
    with st.expander("📋 Gejala yang Anda pilih ({} gejala)".format(len(h["gejala"])), expanded=True):
        tampilkan_daftar([GEJALA[k] for k in h["gejala"]])
    if len(h["kemungkinan"]) == 0:
        st.info("ℹ️ Gejala yang Anda pilih **belum cukup spesifik** untuk menunjukkan kemungkinan gangguan pencernaan "
                "tertentu. Konsultasikan dengan tenaga medis jika keluhan berlanjut.")
    else:
        st.markdown("### 🔎 Kemungkinan Gangguan yang Sesuai")
        st.caption("Skor hanya menunjukkan **kecocokan gejala Anda dengan aturan di dalam program**. "
                   "Skor ini BUKAN persentase kemungkinan seseorang menderita suatu penyakit.")
        for item in h["kemungkinan"]:
            data = PENYAKIT[item["nama"]]
            with st.container(border=True):
                st.markdown("#### {} {}".format(data["ikon"], item["nama"]))
                st.progress(item["persen"] / 100, text="Kecocokan aturan: {}%".format(item["persen"]))
                st.write(data["pengertian"])
                st.write("**Gejala Anda yang sesuai:** " + ", ".join(GEJALA[k] for k in item["cocok"]))
                kiri, kanan = st.columns(2)
                with kiri:
                    st.success("**🩹 Pertolongan pertama yang aman**")
                    tampilkan_daftar(data["pertolongan"])
                with kanan:
                    st.warning("**🏥 Kapan perlu ke tenaga medis**")
                    tampilkan_daftar(data["dokter"])
    st.info(DISCLAIMER)

# ===== SESSION STATE (data yang harus bertahan saat pindah menu / berinteraksi) =====
nilai_awal = {"menu": MENU_BERANDA, "air_ml": 0, "target_air": 2000, "hasil": None, "in_nama": "", "in_usia": "",
              "in_tgl": 1, "in_bln": NAMA_BULAN[0], "in_thn": hari_ini.year - 20, "tanggal_air": hari_ini}
for kode in GEJALA:
    nilai_awal["g_" + kode] = False
for kode in KATEGORI_GIZI:
    nilai_awal["gizi_" + kode] = False
for kunci in nilai_awal:
    if kunci not in st.session_state:
        st.session_state[kunci] = nilai_awal[kunci]
if st.session_state["tanggal_air"] != hari_ini:   # ganti hari -> air direset
    reset_air()
    st.session_state["tanggal_air"] = hari_ini
for kunci in nilai_awal:   # trik agar isi widget tidak hilang saat widget tidak ditampilkan
    st.session_state[kunci] = st.session_state[kunci]

# ===== SIDEBAR =====
with st.sidebar:
    st.title("🌿 DigestCare")
    st.caption("Edukasi & deteksi awal gangguan pencernaan")
    st.write("---")
    menu_terpilih = st.radio("Silakan pilih halaman menu:", PILIHAN_MENU, key="menu")
    with st.container(border=True):
        st.markdown("### 📊 Status Sistem")
        st.info("🟢 Server: **Online**\n\n🩺 Fokus: **Kesehatan Pencernaan**")
    st.caption("DigestCare • {}".format(KAMPUS))

# ===== HALAMAN 1: BERANDA =====
if menu_terpilih == MENU_BERANDA:
    st.image(buat_banner("DigestCare", "Edukasi & Deteksi Awal Gangguan Pencernaan"))
    st.subheader("{}, Selamat Datang di :green[DigestCare] 👋".format(sapaan_waktu))
    st.write("DigestCare membantu Anda **mengenali gejala awal gangguan pencernaan**, mempelajari **pertolongan "
             "pertama yang aman**, dan menerapkan **pola hidup sehat** lewat kebiasaan minum air putih dan makan bergizi.")
    st.write(teks_status_aktif)
    st.button("🩺 Mulai Deteksi Gejala", on_click=pindah_menu, args=(MENU_DETEKSI,), type="primary")

    st.markdown("## 🌱 Edukasi Menjaga Kesehatan Pencernaan")
    #Poin/Syarat D: Perulangan for (Minggu 5)
    for baris in range(0, len(EDUKASI), 3):
        kolom = st.columns(3)
        for posisi in range(3):
            ikon, judul, isi = EDUKASI[baris + posisi]
            with kolom[posisi].container(border=True):
                st.markdown("### {} {}".format(ikon, judul))
                st.write(isi)
    kol_piring, kol_tangan = st.columns(2)
    with kol_piring:
        st.markdown("### 🍽️ Pedoman Gizi Seimbang: Isi Piringku")
        st.image(buat_piring_isi_piringku())
    with kol_tangan:
        st.markdown("### 🧼 Cara Mencuci Tangan yang Benar")
        for nomor in range(len(LANGKAH_CUCI_TANGAN)):
            st.write("**{}.** {}".format(nomor + 1, LANGKAH_CUCI_TANGAN[nomor]))
    st.markdown("## 🌟 Kebiasaan Sehat Harian")
    kol_air, kol_gizi = st.columns(2)
    with kol_air.container(border=True):   # ---- Hydration Tracker ----
        st.markdown("### 💧 Hydration Tracker")
        st.session_state["input_target"] = st.session_state["target_air"]
        st.number_input("Target minum harian (ml):", min_value=500, max_value=5000, step=100,
                        key="input_target", on_change=simpan_target)
        kolom_tombol = st.columns(len(PILIHAN_AIR))
        for i in range(len(PILIHAN_AIR)):
            kolom_tombol[i].button("+{} ml".format(PILIHAN_AIR[i]), key="air_{}".format(PILIHAN_AIR[i]),
                                   on_click=tambah_air, args=(PILIHAN_AIR[i],))
        air, target = st.session_state["air_ml"], st.session_state["target_air"]
        rasio = min(air / target, 1.0)
        m1, m2 = st.columns(2)
        m1.metric("Sudah diminum", "{} ml".format(air))
        m2.metric("Target harian", "{} ml".format(target))
        st.progress(rasio, text="Progres: {}%".format(int(rasio * 100)))
        if air >= target:
            st.success("🎉 Target tercapai! Terus pertahankan kebiasaan baik ini.")
        else:
            st.warning("Target belum tercapai. Masih kurang **{} ml** lagi.".format(target - air))
        st.button("🔄 Reset", on_click=reset_air)
    with kol_gizi.container(border=True):   # ---- Nutrition Checklist ----
        st.markdown("### 🥗 Nutrition Checklist")
        st.caption("Centang kategori makanan yang sudah Anda konsumsi hari ini")
        jumlah, belum = 0, []
        for kode in KATEGORI_GIZI:
            ikon, nama, contoh = KATEGORI_GIZI[kode]
            st.checkbox("{} {} ({})".format(ikon, nama, contoh), key="gizi_" + kode)
            if st.session_state["gizi_" + kode]:
                jumlah += 1
            else:
                belum.append(nama.lower())
        st.progress(jumlah / len(KATEGORI_GIZI), text="{} dari {} kategori terpenuhi".format(jumlah, len(KATEGORI_GIZI)))
        if jumlah == len(KATEGORI_GIZI):
            st.success("✅ Hebat! Makanan Anda hari ini sudah lengkap dan bergizi seimbang.")
        elif jumlah >= 3:
            st.info("👍 Sudah cukup baik. Coba lengkapi dengan: {}.".format(", ".join(belum)))
        elif jumlah > 0:
            st.warning("⚠️ Makanan Anda belum lengkap. Tambahkan: {}.".format(", ".join(belum)))

# ===== HALAMAN 2: DETEKSI PENYAKIT =====
elif menu_terpilih == MENU_DETEKSI:
    st.image(buat_banner("Deteksi Penyakit", "Isi biodata dan pilih gejala yang Anda rasakan"))
    st.info(DISCLAIMER)
    st.caption("Sistem membaca {} gejala dan {} gangguan pencernaan.".format(len(DAFTAR_GEJALA), len(PENYAKIT)))
    with st.form("form_deteksi"):
        st.markdown("### 👤 1. Biodata Pengguna")
        kol_nama, kol_usia = st.columns(2)
        kol_nama.text_input("Nama lengkap:", placeholder="Contoh: Budi Santoso", key="in_nama")
        kol_usia.text_input("Usia (tahun):", placeholder="Contoh: 20", key="in_usia")
        st.write("Tanggal lahir:")
        kol_tgl, kol_bln, kol_thn = st.columns(3)
        kol_tgl.selectbox("Tanggal", list(range(1, 32)), key="in_tgl")
        kol_bln.selectbox("Bulan", NAMA_BULAN, key="in_bln")
        kol_thn.number_input("Tahun", min_value=1900, max_value=hari_ini.year, step=1, key="in_thn")
        st.markdown("### 🤒 2. Pilih Gejala yang Dialami")
        for judul_kategori in KATEGORI_GEJALA:
            with st.expander(judul_kategori, expanded=True):
                kolom_gejala = st.columns(2)
                for i in range(len(KATEGORI_GEJALA[judul_kategori])):
                    kode = KATEGORI_GEJALA[judul_kategori][i]
                    kolom_gejala[i % 2].checkbox(GEJALA[kode], key="g_" + kode)
        tombol_analisis = st.form_submit_button("🚀 Mulai Analisis Gejala", type="primary")
    if tombol_analisis:
        proses_analisis()
    if st.session_state["hasil"] is not None:
        tampilkan_hasil(st.session_state["hasil"])

# ===== HALAMAN 3: INFORMASI KESEHATAN =====
elif menu_terpilih == MENU_INFO:
    st.image(buat_banner("Informasi Kesehatan", "Kenali 9 gangguan pencernaan yang umum terjadi"))
    pilihan = st.selectbox("Pilih penyakit:", ["Tampilkan semua"] + list(PENYAKIT.keys()))
    for nama in PENYAKIT:
        if pilihan != "Tampilkan semua" and pilihan != nama:
            continue
        data = PENYAKIT[nama]
        with st.expander("{} {}".format(data["ikon"], nama), expanded=(pilihan != "Tampilkan semua")):
            if data["darurat"]:
                st.error("🚨 Kondisi ini dapat berbahaya. Segera cari pertolongan medis jika dicurigai.")
            st.markdown("**📖 Pengertian**")
            st.write(data["pengertian"])
            kiri, kanan = st.columns(2)
            with kiri:
                for judul, kunci in (("🔎 Penyebab / Faktor Risiko", "penyebab"), ("🤒 Gejala Umum", "gejala"), ("🛡️ Cara Pencegahan", "pencegahan")):
                    st.markdown("**{}**".format(judul))
                    tampilkan_daftar(data[kunci])
            with kanan:
                st.success("**🩹 Pertolongan Pertama / Langkah Awal yang Aman**")
                tampilkan_daftar(data["pertolongan"])
                st.warning("**🏥 Kapan Harus ke Dokter**")
                tampilkan_daftar(data["dokter"])
    st.info(DISCLAIMER)

# ===== HALAMAN 4: TENTANG KAMI =====
elif menu_terpilih == MENU_TENTANG:
    st.image(buat_banner("Tentang Kami", "Kenali tim di balik DigestCare"))
    kol1, kol2 = st.columns(2)
    with kol1.container(border=True):
        st.markdown("### 🌿 Tentang DigestCare")
        st.write("DigestCare adalah website edukasi kesehatan berbasis **Python** dan **Streamlit** untuk membantu "
                 "pengguna mengenali gejala awal gangguan pencernaan dan memperoleh informasi pertolongan pertama yang aman.")
        st.caption("Dikembangkan dari proyek awal HealthWeb.")
    with kol2.container(border=True):
        st.markdown("### 🎯 Tujuan Pembuatan")
        tampilkan_daftar(["Edukasi kesehatan pencernaan", "Mengenali kemungkinan gangguan dari kombinasi gejala",
                          "Informasi pertolongan pertama yang aman", "Informasi berbagai gangguan pencernaan",
                          "Mengajak hidup sehat: minum air putih dan makan bergizi"])
    kol3, kol4 = st.columns(2)
    with kol3.container(border=True):
        st.markdown("### 👥 Anggota Kelompok")
        for nomor in range(len(NAMA_ANGGOTA)):
            st.write("{}. {}".format(nomor + 1, NAMA_ANGGOTA[nomor]))
    with kol4.container(border=True):
        st.markdown("### 🎓 Informasi Akademik")
        for label, nilai in (("Kampus", KAMPUS), ("Program Studi", PROGRAM_STUDI), ("Kelas", KELAS),
                             ("Mata Kuliah", MATA_KULIAH), ("Dosen Pengampu", DOSEN)):
            st.write("**{}:** {}".format(label, nilai))
    st.info(DISCLAIMER)
