# DigestCare 🌿
Website edukasi dan deteksi awal gangguan pencernaan.
Tugas UAS Dasar Pemrograman - ditulis hanya dengan Python + Streamlit.

## Struktur proyek
```
digestcare/
├── app.py                  # kode utama website
├── requirements.txt        # library yang dibutuhkan
├── README.md               # petunjuk ini
└── .streamlit/config.toml  # tema warna bawaan Streamlit
```

## Cara menjalankan di Visual Studio Code
1. Instal Python 3.9+ (centang "Add Python to PATH").
2. Buka folder `digestcare` di VS Code (File > Open Folder).
3. Buka terminal (Terminal > New Terminal), lalu (opsional) buat virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS / Linux
   ```
4. Instal library:
   ```
   pip install -r requirements.txt
   ```
5. Jalankan website:
   ```
   streamlit run app.py
   ```
6. Browser akan terbuka otomatis. Jika tidak, buka http://localhost:8501

## Sebelum dikumpulkan
Ubah data kelompok di bagian `DATA KELOMPOK` pada `app.py`
(nama anggota, kelas, program studi, dosen).

## Disclaimer
Website ini hanya untuk edukasi dan deteksi awal, bukan diagnosis medis.
