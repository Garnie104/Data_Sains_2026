# Data Sains dan Analisis — UK Road Safety 2025 (RoadGuard UK)

Repositori tugas besar mata kuliah **Data Sains dan Analisis** (S1 Teknik Komputer, Fakultas Teknik Elektro, Telkom University).

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Garnie104/Data_Sains_2026/blob/main/Tugas/Tugas%20Besar/Tubes%202/Tugas_Besar_2_Modeling_ML.ipynb)

**Dosen Pengampu:** Dr. Surya Michrandi Nasution, S.T., M.T.

**Anggota Kelompok:**
- Maheswara Ariq Athallah (`101032300050`)
- Muhammad Al Qarnie (`101032330043`)
- Daffa Hermansyah (`101032330090`)

**Dataset:** Official *UK Department for Transport (DfT) Road Safety Open Dataset (STATS19) 2025* (`101.525` kejadian kecelakaan, `183.948` kendaraan, `127.883` korban; `99` kolom mentah).

---

## Ringkasan Proyek

### 1. Tugas Besar 1 (Terkunci — `Tugas/Tugas Besar/Hasil jadi/`)
Tahap eksplorasi data (EDA), validasi, pembersihan, imputasi Median/Modus, analisis korelasi, justifikasi penanganan outlier, dan *One-Hot Encoding* yang menghasilkan dataset bersih **`101.525 × 39` kolom**.

### 2. Tugas Besar 2 — *RoadGuard UK* (`Tugas/Tugas Besar/Tubes 2/`)
Platform analisis risiko keparahan kecelakaan jalan raya Inggris dua tahap (*two-stage*) yang menggabungkan pengelompokan zona rawan, klasifikasi multi-kelas terkalibrasi, integrasi cuaca & rute *real-time*, *explainability* lokal, dan simulator *What-If*.

- **Tahap 1 — Spatial Hotspot Clustering (`21.314` titik KSI pada Train Set):**
  - `K-Means` (pembanding makro): optimal `K = 4`, `Silhouette = 0.5258`.
  - `DBSCAN` (*Haversine*, terpilih): `eps = 2.5 km`, `min_samples = 25` -> **`68` zona hotspot**, `noise = 61.6%`, **`Silhouette (non-noise) = 0.5735`**.
- **Tahap 2 — Multi-Class Severity Classification (`collision_severity`: `Fatal` / `Serious` / `Slight` + `KSI`):**
  - Perbandingan **8 kandidat model** lintas 6 paradigma (`Dummy`, `KNN`, `Decision Tree`, `Random Forest`, `Gaussian Naive Bayes`, `Calibrated LinearSVC`, `HistGradientBoosting`, dan `Soft-Voting Ensemble`) pada **`Stratified 5-Fold CV`**.
  - **Skema *split* (`101.523` baris valid spasial dari `101.525` kejadian setelah menghapus 2 baris tanpa koordinat):** `Stratified 80:20` -> **`81.218` baris Train Set** & **`20.305` baris Hold-Out Test Set**.
  - **Fitur bebas *train-serving skew* (`27` kolom pra-kejadian):** termasuk flag biner jenis kendaraan (`ada_motor`, `ada_truk_bus`, `ada_sepeda`, `ada_escooter`, `ada_van`, `ada_mobil`), flag biner pengemudi (`ada_supir_*`), koordinat geografis, kepadatan insiden 1 km (`BallTree`), dan status `is_hotspot_dbscan` yang dihitung ketat per *train fold*.
  - **Kalibrasi probabilitas Out-of-Fold (`LogisticRegression` pada log-proba):** memperbaiki `Brier Score (KSI)` dari `0.2411` -> **`0.1777`** dan mengembalikan rata-rata `P(Fatal)` dari `16.65%` -> **`1.47%`** (aktual UK 2025: `1.43%`) serta `P(KSI)` dari `50.93%` -> **`26.17%`** (aktual UK 2025: `26.24%`).
  - **Optimasi *threshold* tanpa *test-set peeking*:** multiplier `[15.0, 2.2, 1.0]` dipilih 100% dari *Out-of-Fold CV*.
  - **Model terbaik (`Soft-Voting Ensemble: HistGradientBoosting + Random Forest + LinearSVC`) pada Hold-Out Test Set (`20.305` baris):**
    - **`Macro F2-Score`:** `0.4384` (vs. `HistGB Default` `0.3575`)
    - **`ROC-AUC OvR`:** **`0.7186`** (`Fatal AUC = 0.816`, `Serious AUC = 0.664`, `Slight AUC = 0.676`)
    - **`PR-AUC KSI`:** `0.4346`
    - **`Recall Fatal`:** **`28.2%`** (`82/291` vs. `HistGB Default` `2.1%` / `6/291`)
    - **`MCC`:** `0.1894`
    - **Stabilitas 5-Seed (`42–46`, model terbaik identik):** `Macro F2 = 0.4417 ± 0.0024`, `AUC OvR = 0.7183 ± 0.0005`, `Recall Fatal = 0.2935 ± 0.0093`.

> **Batasan Ilmiah (*Conditional Severity*):** Dataset STATS19 hanya mencatat kecelakaan yang mengakibatkan cedera yang dilaporkan polisi (tidak merekam perjalanan selamat). Skor KSI pada aplikasi menunjukkan **perkiraan tingkat keparahan *jika* terjadi insiden**, bukan peluang terjadinya kecelakaan.

---

## Struktur Repositori

```text
.
├── .streamlit/config.toml                  # Tema Light Mode (gaya Google Maps)
├── dataset kecelakan UK/                   # 3 CSV resmi STATS19 2025 + Data Guide XLSX
├── Materi dari pak Surya/                  # PDF slide kuliah, SRT, & transkrip tersinkronisasi
├── Materi di lms/                          # Materi perkuliahan LMS
└── Tugas/Tugas Besar/
    ├── Hasil jadi/                         # Final Tubes 1 (terkunci, 101.525 x 39 kolom)
    └── Tubes 2/
        ├── .streamlit/config.toml          # Tema Light Mode untuk Streamlit Cloud
        ├── Tugas_Besar_2_Modeling_ML.ipynb # Notebook utama (Colab-ready, ter-eksekusi)
        ├── app_roadguard_uk.py             # Web App Streamlit (4 halaman bersih)
        ├── requirements.txt                # Dependensi aplikasi web
        ├── Rancangan_Target_Pilihan_1.md   # Dokumen rancangan & daftar 11 referensi ilmiah
        ├── Laporan_Tugas_Besar_2_RoadGuard_UK.md   # Sumber Markdown laporan final Tubes 2
        ├── Laporan_Tugas_Besar_2_RoadGuard_UK.docx # Laporan final DOCX (gaya polos Tubes 1)
        ├── Laporan_Tugas_Besar_2_RoadGuard_UK.pdf  # Laporan final PDF (21 halaman, 13 tabel, 14 gambar)
        ├── model_terbaik/                  # roadguard_best_model.joblib (7.24 MB), spatial_index.joblib (1.25 MB), test_sample_2025.csv
        └── output_grafik/                  # 10 grafik evaluasi/EDA (300 DPI) + 4 screenshot aplikasi web
```

---

## Cara Menjalankan

### A. Aplikasi Web *RoadGuard UK* (Lokal)

1. Pasang dependensi (gunakan virtual environment lokal):
   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r "Tugas/Tugas Besar/Tubes 2/requirements.txt"
   ```
   *(Di Linux/macOS: `source .venv/bin/activate` lalu `pip install -r "Tugas/Tugas Besar/Tubes 2/requirements.txt"`.)*

2. Jalankan Streamlit:
   ```powershell
   streamlit run "Tugas/Tugas Besar/Tubes 2/app_roadguard_uk.py"
   ```

Aplikasi memiliki 4 halaman navigasi di sidebar:
- **Cek Lokasi:** Klik titik di peta UK (terkunci di batas daratan GB dengan blokir luar UK >10 km), *snap* nama jalan asli via *OSRM nearest*, cuaca live via *Open-Meteo API*, kartu risiko KSI terkalibrasi, tab *Faktor Penyebab* (XAI lokal *grouped perturbation*), dan tab *Simulasi Ubah Kondisi (What-If)*.
- **Cek Rute:** Pemindaian 5 rute preset populer maupun mode *pilih 2 titik bebas di peta UK* via *OSRM API* (hingga 10 marker segmen bernomor, profil pengemudi tersinkron, serta *Detail Segmen Terpilih* dengan Risk Card & XAI).
- **Peta Zona Rawan:** Eksplorasi `68` zona hotspot KSI hasil `DBSCAN` dan pembanding `K-Means` beserta filter keparahan & jenis kendaraan.
- **Data & Audit Model:** Prediksi *batch* CSV, inspeksi kasus *test set* satu per satu, tabel komparasi 8 model, dan 6 grafik evaluasi/*ablation study*.

### B. Notebook Pemodelan (Google Colab)
Klik badge **Open In Colab** di bagian atas README ini. Notebook otomatis mendeteksi lingkungan Colab, mengkloning dataset dari GitHub, dan memasang `imbalanced-learn` jika belum tersedia.

### C. Deployment ke Streamlit Community Cloud
- **Repository:** `Garnie104/Data_Sains_2026`
- **Branch:** `main`
- **Main file path:** `Tugas/Tugas Besar/Tubes 2/app_roadguard_uk.py`
- Dependensi otomatis dibaca dari `Tugas/Tugas Besar/Tubes 2/requirements.txt`.
