# TUGAS BESAR DATA SAINS
## STRUKTUR DATA, EXPLORATORY DATA ANALYSIS, DAN DATA PRE-PROCESSING DATASET UK ROAD SAFETY 2025

Disusun oleh:
- Maheswara Ariq Athallah (101032300050)
- Muhammad Al Qarnie (101032330043)
- Daffa Hermansyah (101032330090)

**Program Studi S1 Teknik Komputer**  
**Fakultas Teknik Elektro**  
**Telkom University**  
**Bandung**  
**2026**

---

## 1. Struktur Data
Dataset *UK Road Safety Statistics* tahun 2025 (Department for Transport, UK) terdiri dari tiga tabel relasional berformat CSV dan satu kamus kode resmi (*Data Guide* `.xlsx`). Seluruh **101.525 kejadian** pada tabel *Collision* terhubung tepat ke tabel *Vehicle* dan *Casualty* melalui kunci penghubung `collision_index` (verifikasi himpunan menunjukkan kecocokan 100%). Pada seluruh tabel, kode angka **`-1`** menandakan data kosong (*missing or out of range*).

Karena dataset berbentuk **tabel (tabular)**, teknik pengolahan citra seperti *Image Segmentation* tidak diterapkan. Dataset ini siap untuk pendekatan ***Supervised Learning*** (klasifikasi tingkat keparahan `collision_severity`: 1 = Fatal, 2 = Serious, 3 = Slight), serta tetap fleksibel untuk *Unsupervised Learning* (*clustering*) jika label target dilepaskan.

| Tabel | Baris | Kolom | Kunci Relasi | Cakupan Informasi Utama |
| :--- | :---: | :---: | :--- | :--- |
| **Collision** | 101.525 | 44 | `collision_index` | Waktu, lokasi, batas kecepatan, cuaca, pencahayaan, tingkat keparahan. |
| **Vehicle** | 183.948 | 32 | `collision_index, vehicle_reference` | Jenis kendaraan, kapasitas mesin (cc), usia pengemudi, usia kendaraan. |
| **Casualty** | 127.883 | 23 | `collision_index, vehicle_reference, casualty_reference` | Usia, jenis kelamin, peran korban, tingkat keparahan luka tiap individu. |

### 1.1 Pemilihan Parameter dari Total 99 Kolom Asli dan Justifikasi Per Tabel
Dari total **99 kolom asli** (`44 + 32 + 23`), hanya dipilih **15 parameter utama asli** (13 kolom *Collision* + 2 kolom agregasi *Vehicle*), yang pada tahap *Pre-processing* selanjutnya ditambah 1 kolom turunan `month` dari `date` sehingga membentuk **16 kolom** sebelum *One-Hot Encoding*.

![Gambar 1](output_grafik/0_struktur_seleksi_fitur.png)

| Sumber Tabel | Parameter Terpilih | Justifikasi Pemilihan & Peran Analisis |
| :--- | :--- | :--- |
| **Collision** (1) | `collision_index` | Kunci penghubung unik (1 baris = 1 kejadian) pencegah duplikasi. |
| **Collision** (3) | `date`, `day_of_week`, `hour` (dari `time`) | Menangkap pola musiman (`month`), hari sibuk, dan jam puncak kejadian. |
| **Collision** (1) | `collision_severity` | Variabel target ordinal (`1 = Fatal`, `2 = Serious`, `3 = Slight`). |
| **Collision** (2) | `number_of_vehicles`, `number_of_casualties` | Mengukur skala keparahan tabrakan dan total kendaraan/korban. |
| **Collision** (3) | `road_type`, `speed_limit`, `urban_or_rural_area` | Karakter fisik jalan, batas kecepatan resmi (mph), dan lokasi kota/desa. |
| **Collision** (3) | `light_conditions`, `weather_conditions`, `road_surface_conditions` | Faktor lingkungan eksternal (cahaya, cuaca, dan kondisi permukaan jalan). |
| **Vehicle** (2) | `avg_driver_age`, `avg_engine_cc` | Rata-rata usia pengemudi dan kapasitas mesin per kejadian lewat `groupby`. |

**Justifikasi pembuangan ~84 kolom lainnya:**
1. **Tabel *Collision* (31 kolom dibuang):** Dibuang karena kosong masif kode `-1` (`local_authority_district` 100,00%, `junction_detail_historic` 86,55%, `special_conditions_at_site` 86,54%, `junction_control` 43,82%), rawan *target leakage* (`enhanced_severity_collision` 13,47% kosong & mengulang target, `collision_adjusted_severity_*`), atau seragam/terlalu granular (`collision_year` 2025 semua, `collision_ref_no`, `lsoa`).
2. **Tabel *Vehicle* (30 kolom dibuang):** `age_of_vehicle` bernilai 100,00% `-1` pada 2025; `age_band_of_driver` redundan; `generic_make_model` memiliki 777 variasi merek. Karena **69,62% kecelakaan (70.684 kasus)** melibatkan $\ge 2$ kendaraan, kolom kategorikal kendaraan tidak dapat dirata-ratakan langsung.
3. **Tabel *Casualty* (23 kolom dipisahkan):** Tetap dipakai di tahap Struktur Data dan EDA Outlier (`age_of_casualty`), namun tidak digabung ke tabel akhir agar satu baris tetap mewakili satu kejadian kecelakaan tanpa duplikasi berulang kali.

---

## 2. Exploratory Data Analysis (EDA)

### 2.1 Distribusi Keparahan, Pola Waktu, Wilayah, dan Batas Kecepatan
Dari 101.525 kecelakaan, terlihat *class imbalance* pada target: **74.881 kasus ringan (73,76%)**, **25.191 serius (24,81%)**, dan **1.453 fatal (1,43%)**, dengan rata-rata **1,81 kendaraan** dan **1,26 korban** per kejadian. Frekuensi kejadian memuncak pada hari **Jumat (16.811 kasus)** dan paling rendah pada **Minggu (11.197 kasus)**. Berdasarkan jam, terdapat lonjakan pagi pukul **08:00 (6.716)**, puncak sore pukul **17:00 (8.877)**, dan titik terendah pukul **04:00 pagi (634)**. Sebanyak **66,14% (67.148)** kejadian berada di area perkotaan dan **48,93% (49.673)** pada batas kecepatan **30 mph** (~48 km/jam).

![Gambar 2](output_grafik/1_eda_distribusi_keparahan_hari.png)
![Gambar 3](output_grafik/2_eda_tren_jam.png)
![Gambar 4](output_grafik/2b_eda_wilayah_kecepatan.png)

### 2.2 Deteksi Outlier Multi-Metode (IQR, Z-Score, dan Persentil ke-99)
Sesuai masukan evaluasi, deteksi *outlier* tidak hanya mengandalkan Boxplot & IQR, tetapi dibandingkan dengan **Z-Score (`|z| > 3`)**, **Modified Z-Score (MAD > 3,5)**, dan **Persentil ke-99 (`> P99`)** setelah mengecualikan kode `-1`.

| Fitur Numerik | Q1 – Q3 | Batas IQR | IQR Outlier | Z-Score (`|z|>3`) | MAD (`>3,5`) | `> P99` | Maks |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `number_of_vehicles` | 1,0 – 2,0 | 3,5 | 1.939 (1,91%) | 1.939 (1,91%) | N/A (MAD=0) | 608 (0,60%) | 17 |
| `number_of_casualties` | 1,0 – 1,0 | 1,0 | 18.208 (17,93%) | 1.781 (1,75%) | N/A (MAD=0) | 603 (0,59%) | 142 |
| `speed_limit` | 30,0 – 40,0 | 55,0 | 18.309 (18,03%) | 0 (0,00%) | 0 (0,00%) | 0 (0,00%) | 70 |
| `age_of_driver` | 28,0 – 54,0 | 93,0 | 65 (0,04%) | 65 (0,04%) | 0 (0,00%) | 1.262 (0,81%) | 105 |
| `engine_capacity_cc` | 1.200 – 1.984 | 3.160 | 6.146 (4,42%) | 3.432 (2,47%) | 5.635 (4,05%) | 1.275 (0,92%) | 48.000 |
| `age_of_casualty` | 23,0 – 53,0 | 98,0 | 7 (0,01%) | 12 (0,01%) | 0 (0,00%) | 1.106 (0,88%) | 105 |

Seluruh *outlier* **tetap dipertahankan** karena merupakan kejadian nyata (tabrakan beruntun 17 kendaraan, bus 142 korban, truk 48.000 cc, jalan tol 70 mph). Pada `number_of_casualties`, 82,07% data bernilai 1 korban sehingga `Q1 = Q3 = 1` membuat IQR terlalu ketat (17,93%), sedangkan Z-Score lebih selektif (1,75%). Visualisasi divariasikan memakai grafik skala logaritmik dan *Violin + Boxplot*.

![Gambar 5](output_grafik/3_eda_outlier_multimetode.png)

### 2.3 Analisis Korelasi (Heatmap Tersorot) dan *Feature Importance*
Matriks korelasi Pearson menghitung **11 fitur numerik dan ordinal bermakna** (mengeluarkan ID, tanggal, konstan, dan `road_type` nominal). Empat hubungan utama yang disorot berbingkai tebal pada *heatmap*: (1) `speed_limit` vs `urban_or_rural_area` (**+0,67**), (2) `weather_conditions` vs `road_surface_conditions` (**+0,43**), (3) `light_conditions` vs `hour` (**+0,21**), dan korelasi negatif terbesar `light_conditions` vs `avg_driver_age` (**-0,15**).

![Gambar 6](output_grafik/4_eda_heatmap_korelasi.png)

Karena korelasi linier tunggal ke target `collision_severity` kecil ($\le 0,09$) dan `road_type` tidak masuk *heatmap*, ditambahkan pemeringkatan ***Feature Importance*** dengan `ExtraTreesClassifier` pada `df_prep` (khusus mengukur peringkat relevansi fitur sesuai `Week 5` hal. 31; dijalankan pada `df_prep` sebelum *One-Hot Encoding* agar tiap fitur utuh seperti `road_type` dapat dibandingkan secara setara 1 fitur = 1 skor):

| Peringkat | Nama Fitur | Skor Importance | Kontribusi (%) |
| :---: | :--- | :---: | :---: |
| 1 | `road_type` | 0,1176 | 11,76% |
| 2 | `speed_limit` | 0,1129 | 11,29% |
| 3 | `number_of_vehicles` | 0,1023 | 10,23% |
| 4 | `number_of_casualties` | 0,0921 | 9,21% |
| 5 | `avg_driver_age` | 0,0858 | 8,58% |
| 6 – 13 | `urban_or_rural_area` (8,35%), `avg_engine_cc` (7,36%), `hour` (6,56%), `weather_conditions` (6,14%), `light_conditions` (5,60%), `road_surface_conditions` (5,24%), `day_of_week` (4,90%), `month` (4,76%) | 0,4892 | 48,92% |

![Gambar 7](output_grafik/5_eda_feature_importance.png)

---

## 3. Data Pre-processing

### 3.1 Seleksi dan Penggabungan Data
Tabel *Vehicle* diringkas per `collision_index` lewat `groupby` (mengecualikan `-1` dan mesin `<= 0`). Contoh pada baris `#0` (`202517H102225`, 3 kendaraan usia `[80, 75, -1]` dan cc `[1461, 1598, 1968]`): `-1` diabaikan sehingga diperoleh `avg_driver_age = 77,5` tahun dan `avg_engine_cc = 1.675,67` cc. Gabungan 13 kolom *Collision* + 2 kolom agregasi *Vehicle* menghasilkan 15 parameter utama; pada tahap validasi berikutnya kolom `avg_vehicle_age` (100% kosong) dihapus dan kolom turunan `month` ditambahkan dari `date`, sehingga dimensi `df_prep` menjadi tepat **101.525 baris × 16 kolom**.

### 3.2 Pemetaan Detail Data Kosong (`-1` / `NaN`), Pembersihan, dan Validasi
Sebanyak **64 dari 99 kolom mentah** mengandung kode `-1` (`Collision`: 24, `Vehicle`: 27, `Casualty`: 13):

| Tabel Asal | Nama Kolom | Jumlah Kosong | Persentase | Tindak Lanjut & Justifikasi |
| :--- | :--- | :---: | :---: | :--- |
| Collision | `local_authority_district` | 101.525 | 100,00% | Dibuang (seluruh data 2025 `-1`). |
| Vehicle | `age_of_vehicle` | 183.948 | 100,00% | Dihapus otomatis (100% kosong). |
| Vehicle | `vehicle_manoeuvre_historic`, `journey_purpose_historic` | 161.547 / 161.056 | 87,82% / 87,56% | Dibuang (kolom historis). |
| Collision | `junction_detail_historic`, `special_conditions_at_site` | 87.871 / 87.858 | 86,55% / 86,54% | Dibuang (>86% kosong). |
| Collision | `junction_control` | 44.487 | 43,82% | Dibuang. |
| Vehicle | `lsoa_of_driver` | 47.012 | 25,56% | Dibuang (kode wilayah ribuan kategori). |
| Vehicle | `engine_capacity_cc` | 44.869 | 24,39% | Agregasi -> `avg_engine_cc` (13,46%) -> Median. |
| Collision | `enhanced_severity_collision` | 13.679 | 13,47% | Dibuang (*target leakage*). |
| Vehicle | `age_of_driver` | 28.262 | 15,36% | Agregasi -> `avg_driver_age` (6,00%) -> Median. |

Tahap *Cleaning & Validation* memverifikasi **0 duplikat** `collision_index`, mengonversi `-1 → NaN`, memvalidasi rentang (`speed_limit` 1–70 mph, `avg_driver_age` 10–105 th, 4 baris `Unallocated` kode 3 diubah ke `NaN`), mengekstrak `month`, serta menghapus `avg_vehicle_age` (100% kosong).

### 3.3 Imputasi *Missing Values* dan Perbandingan Sebelum vs Sesudah

| Fitur pada `df_prep` | Tipe | Kosong Sebelum | Kosong Sesudah | Metode & Nilai Pengisi | Justifikasi |
| :--- | :---: | :---: | :---: | :--- | :--- |
| `avg_engine_cc` | Numerik | 13.670 (13,46%) | 0 (0,00%) | Median = `1.560,0 cc` | Tahan outlier truk 48.000 cc. |
| `avg_driver_age` | Numerik | 6.087 (6,00%) | 0 (0,00%) | Median = `40,0 tahun` | Tahan sebaran miring. |
| `road_surface_conditions` | Kategori | 634 (0,62%) | 0 (0,00%) | Modus = Kode `1` (`Dry`) | Mayoritas jalan kering. |
| `light_conditions` | Kategori | 16 (0,02%) | 0 (0,00%) | Modus = Kode `1` (`Daylight`) | Mayoritas kondisi terang. |
| `urban_or_rural_area` | Kategori | 4 (< 0,01%) | 0 (0,00%) | Modus = Kode `1` (`Urban`) | Mengisi 4 baris *Unallocated*. |

![Gambar 8](output_grafik/6_prep_missing_values_detail.png)

### 3.4 *One-Hot Encoding* dan Visualisasi Perubahan Dataset
Sebelum *One-Hot Encoding*, `df_prep` memiliki **16 kolom** yang terdiri dari **11 kolom tetap (tidak di-OHE)** (`collision_index`, fitur waktu berurutan/siklikal `date`, `month`, `day_of_week`, `hour`, target ordinal `collision_severity`, serta 5 fitur numerik `number_of_vehicles`, `number_of_casualties`, `speed_limit`, `avg_driver_age`, `avg_engine_cc`) dan **5 fitur nominal yang di-OHE** (`road_type`, `weather_conditions`, `light_conditions`, `road_surface_conditions`, `urban_or_rural_area`). Kelima fitur nominal tersebut dipecah dengan `OneHotEncoder` menjadi **28 kolom biner (0 / 1)**, sehingga dimensi akhir menjadi **101.525 baris × 39 kolom** (**11 tetap + 28 biner = 39**, atau `16 − 5 + 28 = 39`, dengan `0` duplikat dan `0` *missing*).

| Fitur Awal (Nominal) | Kategori | Kolom Biner Baru | Contoh Nama Kolom Biner (`0 / 1`) |
| :--- | :---: | :---: | :--- |
| `road_type` | 6 | 6 | `road_type_DualCarriageway`, `road_type_SingleCarriageway`, dll. |
| `weather_conditions` | 9 | 9 | `weather_conditions_Fine_NoHighWinds`, `weather_conditions_Raining_HighWinds`, dll. |
| `light_conditions` | 5 | 5 | `light_conditions_Light_1`, `Light_4`, `Light_5`, `Light_6`, `Light_7` |
| `road_surface_conditions` | 6 | 6 | `road_surface_conditions_Dry`, `road_surface_conditions_WetOrDamp`, dll. |
| `urban_or_rural_area` | 2 | 2 | `urban_or_rural_area_Urban`, `urban_or_rural_area_Rural` |
| **Total Perubahan** | **5 Fitur** | **28 Kolom Biner** | **Dimensi akhir: 101.525 × 39 kolom** |

![Gambar 9](output_grafik/7_prep_onehot_encoding_visual.png)

---

## 4. Kesimpulan
Dari total **99 kolom asli** Dataset *UK Road Safety 2025* (101.525 kejadian), dipilih **15 parameter utama** (plus `month`) yang teruji melalui EDA mendalam, deteksi *outlier* multi-metode, *heatmap* korelasi tersorot (`+0,67`, `+0,43`, `+0,21`, `-0,15`), dan *Feature Importance* (`road_type` 11,76%, `speed_limit` 11,29%). Tahap *pre-processing* memetakan 64 kolom berkode `-1`, menghapus `avg_vehicle_age`, memvalidasi 4 baris *Unallocated*, mengimputasi Median/Modus hingga **0 *missing values***, serta menerapkan *One-Hot Encoding* menghasilkan dataset final **101.525 baris × 39 kolom** yang bersih dan siap untuk pemodelan UAS.

## Referensi
1. Department for Transport (DfT). (2025). *Road Safety Open Dataset 2025: Collision, Vehicle, Casualty, and Data Guide*. United Kingdom.
2. Nasution, S. M. & Tim Pengajar Data Sains. (2026). *Materi Kuliah Data Sains dan Analisis: Week 3–6 (SMC) & Modul LMS Pertemuan 01, 04–07, 09*. Telkom University.
