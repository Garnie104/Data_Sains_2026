# Rancangan Target Tugas Besar 2 (UAS Data Sains) — Pilihan 1
## *RoadGuard UK*: Platform Prediksi Risiko Keparahan Kecelakaan, Peta & Cuaca *Real-Time*, serta Simulator *What-If*

| Atribut | Keterangan |
| :--- | :--- |
| **Mata Kuliah** | Data Sains dan Analisis (Semester 7 — Pengganti UAS) |
| **Dosen Pengampu** | Dr. Surya Michrandi Nasution, S.T., M.T. |
| **Program Studi** | S1 Teknik Komputer, Fakultas Teknik Elektro, Telkom University |
| **Anggota Kelompok** | Maheswara Ariq Athallah (`101032300050`)<br>Muhammad Al Qarnie (`101032330043`)<br>Daffa Hermansyah (`101032330090`) |
| **Dataset Utama** | *UK Road Safety Statistics (STATS19) 2025* — `101.525` kejadian, `183.948` kendaraan, `127.883` korban (`99` kolom mentah) |
| **Basis Tubes 1 (Terkunci)** | [Tugas_Besar_Data_Sains.ipynb](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Tugas/Tugas%20Besar/Hasil%20jadi/Tugas_Besar_Data_Sains.ipynb) & [Laporan_Ringkas_Tugas_Besar_Data_Sains.md](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Tugas/Tugas%20Besar/Hasil%20jadi/Laporan_Ringkas_Tugas_Besar_Data_Sains.md) (`101.525 × 39` kolom) |
| **Acuan Materi Dosen** | [Kuliah Klasifikasi ML](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/no%20sensor-transkrip_kuliah_machine_learning_klasifikasi.md), [Kuliah 3 Desember](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/no_sensor_analisis_dan_transkrip_data_sains_3_desember.md), [Transkrip Pertemuan 14](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/transkrip_pertemuan_terakhir.md), & [PPT `Week 11 - SMC` (48 slide)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/Week%2011%20-%20SMC%20(PPT%20Pertemuan%2014%20-%20Evaluasi%20Model).pdf) |
| **Status Dokumen** | **Disetujui (Tahap Eksekusi Notebook & Web App)** — Dilengkapi modul *Two-Stage Clustering Hotspot + Klasifikasi* sesuai rubrik CLO2 |

---

## 1. Latar Belakang & Rumusan Masalah

### 1.1 Fakta Data Hasil Tubes 1
Dataset resmi *UK Department for Transport (DfT)* tahun 2025 (**STATS19**) berisi **101.525 kejadian kecelakaan** yang menyebabkan cedera fisik yang dilaporkan ke polisi, terhubung sempurna (`100%`) melalui kunci `collision_index` ke tabel `Vehicle` (`183.948` baris) dan `Casualty` (`127.883` baris).

Distribusi variabel target **`collision_severity`** menunjukkan **ketimpangan kelas ekstrem (*class imbalance*)**:
- **`3` = *Slight* (Ringan):** `74.881` kasus (**`73,76%`**)
- **`2` = *Serious* (Serius):** `25.191` kasus (**`24,81%`**)
- **`1` = *Fatal* (Meninggal):** `1.453` kasus (**`1,43%`**) — rasio mayoritas vs. minoritas **~51,5 : 1**.

Dalam standar keselamatan jalan UK DfT, gabungan kelas *Fatal* + *Serious* disebut **KSI (*Killed or Seriously Injured*)**, yang mencakup **`26,24%`** (`26.644` kasus) dari seluruh kecelakaan tahun 2025.

### 1.2 Rumusan Masalah
1. **Ketiadaan alat bantu risiko pra-berkendara yang kontekstual & *real-time*:** Pengendara maupun perencana perjalanan sulit menerjemahkan data historis kecelakaan yang sangat besar menjadi gambaran risiko nyata yang memadukan **lokasi/rute jalan**, **cuaca & pencahayaan terkini**, serta **profil kendaraan/pengemudi**.
2. **Jebakan *class imbalance* pada pemodelan klasik:** Model standar tanpa penyesuaian bobot atau resampling cenderung selalu memprediksi kelas mayoritas (*Slight*) untuk mengejar akurasi semu **`73,76%`**, padahal **`Recall` kelas *Fatal* = `0%`** — sangat berbahaya untuk aplikasi keselamatan jiwa.
3. **Potensi besar kolom yang belum dimanfaatkan di Tubes 1:** Pada Tubes 1 (terkunci di `101.525 × 39` kolom), banyak kolom bernilai tinggi dari total 99 kolom mentah belum digunakan, seperti `vehicle_type`, `escooter_flag`, `sex_of_driver`, `first_road_class`, `junction_detail`, `pedestrian_crossing`, serta koordinat geografis `latitude` dan `longitude`.
4. **Keterbatasan aplikasi prediksi satu label (*black box*):** Aplikasi yang hanya menampilkan satu form dropdown statis lalu mengeluarkan satu kata (*Fatal / Serious / Slight*) kurang informatif dan tidak menjelaskan *mengapa* risiko tinggi maupun *perubahan apa* yang dapat menurunkannya.

---

## 2. Tujuan Proyek

### 2.1 Tujuan Pengguna (*Business Understanding*)
Membangun **aplikasi web interaktif berbasis peta dan cuaca *real-time*** (*RoadGuard UK*) untuk membantu pengguna mengevaluasi **tingkat keparahan bersyarat (*Slight / Serious / Fatal*) dan skor risiko KSI (*Killed or Seriously Injured*)** *apabila terjadi insiden* pada suatu titik jalan atau rute perjalanan di Inggris — lengkap dengan **indeks zona rawan historis (*blackspot*)**, **penjelasan faktor penyebab risiko**, dan **simulasi *What-If*** untuk menentukan langkah mitigasi sebelum berangkat.

> **Penting (Batasan Framing Ilmiah):** Karena dataset STATS19 hanya mencatat perjalanan yang *berakhir kecelakaan* (tidak mencatat jutaan perjalanan yang selamat), model **tidak** mengklaim *"peluang kamu mengalami kecelakaan X%"*, melainkan memprediksi **tingkat keparahan *jika* insiden terjadi** (`P(Fatal)`, `P(Serious)`, `P(Slight)`, dan `P(KSI)`), dilengkapi konteks **kepadatan insiden historis 1 km** di sekitar lokasi.

### 2.2 Tujuan Teknis Data Sains (Selaras Arahan Pak Surya)
1. Melakukan *feature engineering* bertahap yang bebas *data leakage* dan tetap mempertahankan struktur `1 baris = 1 kejadian` (`101.525` baris).
2. Membandingkan **multi-keluarga algoritma klasifikasi** (mencakup seluruh 5 algoritma inti kuliah + model *gradient boosting* modern + *soft-voting ensemble*) menggunakan **`Stratified 5-Fold Cross-Validation`** yang adil, serta membangun modul **Pengelompokan (*Clustering Hotspot*)** menggunakan **`K-Means` (Elbow Method)** dan **`DBSCAN` (*haversine*)** yang dievaluasi terpisah dengan **`Silhouette Coefficient`** (**Slide 40–45 `Week 11 - SMC`**) sesuai arsitektur *two-stage* pada literatur keselamatan jalan UK dan rubrik CLO2 (*klasifikasi, prediksi, dan pengelompokan*).
3. Menangani *class imbalance* secara terukur dan memilih **metrik evaluasi yang sah** sesuai *business understanding* (**Slide 25 `Week 11 - SMC`**): **`Macro F2-Score`**, **`Recall Fatal & Serious`**, dan **`PR-AUC`** (di samping `Macro F1`, `ROC-AUC OvR`, `MCC`, `Accuracy`, dan `Confusion Matrix 3×3`).
4. Melakukan **Ablation Study** menyeluruh (**Slide 48 `Week 11 - SMC`**) untuk membuktikan secara kuantitatif dampak penambahan fitur, seleksi Top-$K$ fitur, penanganan *imbalance*, kombinasi *ensemble*, serta perbandingan fitur pra-berkendara vs. pasca-kejadian.
5. Men-**deploy tepat 1 pipeline model terbaik** (`.joblib`) ke dalam Web App interaktif **Streamlit** yang cepat (`< 30 ms` inferensi), kreatif, dan memiliki **mode cadangan *offline*** agar aman saat demo presentasi.

---

## 3. Solusi yang Diusulkan & Rincian Sistem (*RoadGuard UK*)

### 3.1 Arsitektur *End-to-End*

```mermaid
flowchart LR
    A["3 CSV STATS19 2025\n(Collision, Vehicle, Casualty)"] --> B["Reproduksi Cleaning Tubes 1\n+ Feature Engineering Grup A & Spasial"]
    B --> C["Stratified Split 80:20\n+ Pipeline (Anti-Leakage)"]
    C --> D["Komparasi 8 Kandidat Model\n(5-Fold CV + Tuning + Imbalance)"]
    D --> E["Ablation Study (Slide 48)\nFitur, Top-K, Imbalance, Ensemble"]
    E --> F["1 Model Terbaik Terpilih\n(.joblib Pipeline)"]
    F --> G["Web App Streamlit: RoadGuard UK"]
    H["Open-Meteo API\n(Cuaca & Cahaya UK Live)"] --> G
    I["OSRM API\n(Rute A → B + Fallback Preset)"] --> G
    J["BallTree Spasial\n(Jalan Terdekat & Kepadatan 1 km)"] --> G
```

### 3.2 Empat Output Utama per Prediksi (Bukan Sekadar 1 Label)
1. **Prediksi Kelas Keparahan:** `Slight` / `Serious` / `Fatal`.
2. **Probabilitas 3 Kelas & *Gauge* Risiko KSI:** Rincian `P(Fatal)`, `P(Serious)`, `P(Slight)`, ditambah skor gabungan **`KSI = P(Fatal) + P(Serious)` (`0–100%`)** dalam indikator visual risiko (*Rendah / Sedang / Tinggi / Sangat Tinggi*).
3. **Explainable AI (XAI — Kontribusi Faktor Lokal):** Grafik batang yang menunjukkan faktor input mana yang **mendorong risiko naik** (mis. `speed_limit = 60 mph`, `gelap tanpa lampu`, `kendaraan motor`) vs. **menahan risiko turun** (mis. `jalan kering`, `fasilitas penyeberangan berlampu`, `perkotaan 20 mph`).
4. **Simulator *What-If* (*Sebelum vs. Sesudah*):** Slider interaktif untuk mengubah parameter yang dapat dikendalikan pengguna (mis. menurunkan kecepatan `60 → 40 mph`, mengganti jam berangkat dari malam ke pagi, atau mengganti moda kendaraan) dan langsung melihat **selisih penurunan risiko KSI (`-X%`)**.

### 3.3 Rancangan 3 Tab Aplikasi Web Streamlit
1. **Tab 1 — Peta Risiko & Cuaca *Real-Time* + *Route Risk Scanner* + *What-If***
   - **Mode Titik Lokasi:** Klik sembarang titik di peta UK $\to$ `BallTree` mencari karakteristik jalan terdekat dari dataset 2025 $\to$ **Open-Meteo API** (gratis, tanpa API key) menarik cuaca, curah hujan, angin, dan kondisi siang/malam Inggris *real-time* detik itu juga $\to$ user memilih kendaraan, usia, dan kapasitas mesin $\to$ muncul 4 output prediksi + *What-If*.
   - **Mode Rute (Kota A → Kota B):** User memilih 2 kota di UK $\to$ **OSRM API** (gratis) menghasilkan jalur rute, memecahnya ke beberapa segmen, memberi warna **Hijau / Kuning / Merah** sesuai skor risiko KSI, lalu menyorot segmen paling rawan di sepanjang perjalanan.
   - **Cadangan Offline Otomatis:** Tombol saklar *Live API vs. Mode Offline* berisi cache cuaca & **5 rute populer UK siap pakai** agar demo presentasi tetap berjalan mulus walaupun koneksi internet terputus.
2. **Tab 2 — *UK 2025 Blackspot Explorer* (Modul *Clustering Hotspot*):**
   - Peta interaktif zona rawan (*hotspot*) kecelakaan *Fatal* & *Serious* (KSI) tahun 2025 hasil **DBSCAN (*haversine*) & K-Means (Elbow Method)** beserta nilai **`Silhouette Coefficient`**, tabel Top 10 zona *hotspot* terpadat, dan filter hari, jam sibuk, cuaca, serta jenis kendaraan. Hasil klaster *hotspot* ini juga terhubung langsung ke Tab 1 untuk menandai apakah titik/rute yang dipilih berada di dalam zona rawan.
3. **Tab 3 — *Batch Prediction & Live Model Audit***
   - Fitur unggah file CSV untuk memprediksi banyak skenario perjalanan sekaligus (**atau** putar simulasi aliran sampel dari *test set* 2025 yang belum pernah dilihat model) + ringkasan metrik performa model (*Confusion Matrix, PR-AUC, ROC-AUC, $F_2$-Score*).

---

## 4. Rencana Pemilihan & Rekayasa Fitur (Audit 99 Kolom)

Seluruh fitur dari tabel `Vehicle` dan `Casualty` diagregasi per `collision_index` agar struktur **`101.525` baris (`1 baris = 1 kejadian`)** tetap utuh tanpa duplikasi. Eksperimen dirancang bertahap untuk diuji dalam **Ablation Study**:

### 4.1 Tahapan Eksperimen Fitur

| Tahap | Sumber & Kolom yang Dipakai | Alasan / Bukti Awal Sinyal (Baseline 2025: Fatal `1,43%`, F+S `26,24%`) | Status *Deployment* Pilihan 1 |
| :--- | :--- | :--- | :---: |
| **Tahap 1 — *Baseline* Tubes 1 (Pra-Kejadian)** | `day_of_week`, `hour`, `month`, `road_type`, `speed_limit`, `light_conditions`, `weather_conditions`, `road_surface_conditions`, `urban_or_rural_area`, `avg_driver_age`, `avg_engine_cc` *(membuang `collision_index`, `date`, `number_of_casualties`, `number_of_vehicles`)* | Jembatan langsung dari dataset bersih Tubes 1. Pada uji probe awal: **`AUC_OvR = 0,6264`**, **`Macro F2 = 0,353`**. | Pembanding *Baseline* |
| **Tahap 2 — + Fitur Pra-Kejadian (Grup A)** | **`Collision`:** `first_road_class` (`0,0%` kosong), `junction_detail` (`6,6%` kosong), `pedestrian_crossing` (`6,4%` kosong)<br>**`Vehicle` (agregasi biner/hitung):** `ada_truk_bus`, `ada_motor`, `ada_sepeda`, `ada_escooter`, `ada_van`, `ada_mobil`, `ada_supir_pria`, `ada_supir_wanita`, `ada_supir_tidak_diketahui` | **Truk/Bus:** Fatal **`3,34%`** (2,6×). **Motor:** F+S **`38,41%`**. **E-scooter:** F+S **`34,57%`**. **Motorway (`1`):** Fatal **`2,39%`**. **Non-simpang (`0`):** Fatal **`2,09%`**. **Tanpa penyeberangan:** Fatal **`1,72%`** vs. berlampu **`0,21%`** (8×!). Menjaga **`22.011` baris** supir `-1`/`3`. Uji probe awal: **`AUC_OvR = 0,6713`** (`+0,045`), **`Macro F2 = 0,381`**. | **Dipakai** |
| **Tahap 3 — + Fitur Spasial Peta** | `latitude`, `longitude`, dan **`local_crash_density_1km`** (`log1p` jumlah kejadian lain dalam radius 1 km, **dihitung ketat hanya pada *train fold*** memakai `BallTree` metrik *haversine*) | Mengaitkan lokasi peta langsung ke otak ML untuk menangkap perbedaan wilayah kota padat vs. pedesaan terpencil secara bebas *leakage*. Uji probe awal: **`AUC_OvR = 0,6826`** (`+0,056` dari baseline), **`AUC_KSI = 0,6668`**, **`Macro F2 = 0,394`**, **`Recall Fatal = 56,4%`**. | **Dipakai (Target Utama)** |
| **Pembanding Ilmiah — Fitur Pasca-Kejadian / TKP** | `number_of_vehicles`, `ada_pejalan_kaki` (dari `Casualty`), `ada_keluar_jalur`, `ada_tabrak_objek_luar`, `ada_selip_terbalik` *(dan uji terpisah `number_of_casualties`)* | Fakta TKP menaikkan sinyal (*keluar jalur* Fatal `3,42%`, *tabrak objek* `3,58%`, *selip/terbalik* `2,43%`, *pejalan kaki* F+S `32,02%`). Uji probe awal: **`AUC_OvR = 0,7133`**. Dipakai **hanya untuk perbandingan *Ablation Study*** agar *trade-off* pra-berkendara vs. pasca-kejadian terbukti transparan. | **Tidak di-*deploy*** (khusus *Ablation Study*) |

*(Catatan: `min_driver_age` & `max_driver_age` dan fitur interaksi domain seperti `is_night_unlit_highspeed` opsional diuji tambahan saat tahap eksperimen notebook).*

### 4.2 Kolom yang Tetap Wajib Dibuang (3 Kategori)
1. ***Target Leakage* (bocor jawaban — dilarang keras masuk fitur `X`):** `enhanced_severity_collision`, `collision_injury_based`, `collision_adjusted_severity_serious`, `collision_adjusted_severity_slight`, `did_police_officer_attend_scene_of_accident`, `casualty_severity`, `enhanced_casualty_severity`, `casualty_adjusted_severity_*`.
2. **Kosong masif (`43%–100%` bernilai `-1`):** `local_authority_district` (`100%`), `age_of_vehicle` (`100%`), seluruh kolom `*_historic` (`86,5%–87,8%`), `special_conditions_at_site` (`86,5%`), `junction_control` (`43,8%`).
3. **ID unik, konstan, redundan, atau kardinalitas ekstrem (tidak realistis diinput user):** `collision_year` (konstan `2025`), `collision_index`, `collision_ref_no`, `lsoa_*` (`27.178–33.457` kategori), `first_road_number` / `second_road_number` (`2.486–3.109`), `generic_make_model` (`776`), `local_authority_*` (`207–351`), `police_force` (`44`), dan `age_band_*` (redundan dengan usia).

---

## 5. Kelebihan, Kekurangan / Celah Sistem, & Strategi Mitigasi

### 5.1 Kelebihan Utama Rancangan
1. **Benar-benar *Real-Time* & Kontekstual:** Memanfaatkan cuaca serta kondisi siang/malam Inggris *live* melalui Open-Meteo API, ditambah kalkulasi rute A → B via OSRM dan inferensi instan (`< 30 ms`).
2. **Lokasi Peta Terintegrasi ke Otak ML:** `latitude`, `longitude`, dan `local_crash_density_1km` tidak hanya dipakai sebagai gambar peta, melainkan terbukti menaikkan performa model pada pengujian awal.
3. **Transparan & Dapat Dipercaya (XAI + *What-If*):** Pengguna melihat penyebab spesifik skor risiko serta dapat mensimulasikan dampak langsung perubahan kecepatan/jam/kendaraan.
4. **Bebas *Data Leakage*:** Seluruh fitur TKP pasca-tabrakan dipisahkan dari model *deployment*, dan perhitungan kepadatan spasial/imputasi/scaling/SMOTE di-*fit* ketat hanya pada data latih.
5. **Selaras 100% dengan Arahan Pak Surya:** Membandingkan multi-model (`5-Fold CV`), memakai metrik tepat untuk *imbalanced class* (**Slide 25**: $F_2$-Score, PR-AUC, Recall), memuat **Ablation Study** (**Slide 48**), dan hanya men-*deploy* **1 model terbaik**.
6. **Aman Saat Demo Presentasi:** Tersedia mode cadangan *offline* untuk cuaca dan 5 rute populer UK jika internet kampus lambat atau terputus.

### 5.2 Kekurangan / Celah Jujur & Strategi Mitigasi

| No | Celah / Kekurangan | Dampak & Risiko Saat Sidang | Strategi Mitigasi |
| :-: | :--- | :--- | :--- |
| **1** | **Bias *Conditional Severity* pada STATS19** *(hanya mencatat kejadian cedera yang dilaporkan polisi; tidak ada data perjalanan selamat maupun kerusakan materi tanpa luka)* | Klaim *"peluang kecelakaan 40%"* akan dipatahkan dosen karena tidak ada data eksposur perjalanan aman. | Gunakan *framing* yang tepat di UI & laporan: model memprediksi **tingkat keparahan *jika* insiden terjadi** (`P(KSI)`), didampingi indeks **kepadatan insiden historis 1 km** sebagai indikator paparan lokal. |
| **2** | **Batas langit-langit performa *Pre-Trip* (`AUC ~0,68–0,70`)** | Skor terlihat tidak setinggi `90%+`, karena faktor fisika aktual saat benturan (kecepatan riil, kantuk/alkohol, sudut tabrakan) belum diketahui sebelum berangkat. | Justru menjadi bukti kejujuran ilmiah (selaras literatur STATS19). Di **Ablation Study**, sajikan progres jujur `Baseline (0,626) → +Grup A (0,671) → +Spasial (0,683)` dan bandingkan dengan model TKP (`0,713`) untuk menjelaskan *trade-off* tersebut. |
| **3** | ***Trade-off High Recall vs. Low Precision* pada kelas *Fatal* (`1,43%`)** | Ketika sensitivitas (`Recall Fatal`) dinaikkan ke `~55–65%` agar kasus fatal tidak terlewat, banyak kasus *Slight/Serious* ikut diberi peringatan (*False Positive* tinggi). | Merujuk langsung ke **Slide 11 & Slide 25** Pak Surya (*High Recall, Low Precision* + **$F_2$-Score**): untuk peringatan keselamatan jiwa, *false alarm* jauh lebih aman daripada meremehkan risiko fatal. |
| **4** | **Ketergantungan API eksternal (Open-Meteo & OSRM)** | Demo berisiko gagal/lambat jika jaringan kampus mati atau server API mengalami *rate limit*. | Implementasikan *timeout* singkat, *caching* lokal, dan **mode cadangan *offline*** otomatis dengan 5 preset rute populer UK (mis. London–Brighton, Manchester–Leeds, dll.). |
| **5** | **Klik titik di luar jaringan jalan raya (laut/hutan/lapangan)** | Titik sembarang tidak memiliki informasi tipe jalan maupun batas kecepatan asli. | Gunakan pencarian titik jalan terdekat (`BallTree`) dari 101.525 titik kejadian 2025 untuk mengisi atribut jalan otomatis, plus beri peringatan visual jika jarak ke titik jalan terdekat terlalu jauh (`> 2 km`). |

---

## 6. Pemilihan Multi-Model Machine Learning & Justifikasi Ilmiah

### 6.1 Mengapa Wajib Membandingkan Banyak Keluarga Algoritma?
Berdasarkan ***No Free Lunch Theorem*** (Wolpert & Macready, 1997), tidak ada satu pun algoritma yang unggul di semua jenis dataset. Arahan Pak Surya (**Slide 46–47 `Week 11 - SMC`**) juga mewajibkan komparasi beberapa model secara adil pada *split* dan skema *cross-validation* yang sama sebelum memilih 1 model terbaik.

Oleh karena itu, dipilih **8 kandidat lintas 6 paradigma berbeda** — mencakup **seluruh 5 algoritma inti yang diajarkan Pak Surya di kelas**, ditambah **1 *baseline* naif**, **1 algoritma *state-of-the-art* untuk data tabular besar**, dan **1 *multi-model soft-voting ensemble*** sesuai **Slide 48 (*Ablation Study*)**.

### 6.2 Ringkasan Matriks 8 Kandidat Model

| No | Model | Paradigma / Keluarga | Sumber Acuan | Peran Eksperimen | Perlu *Scaling*? | Dukungan `class_weight` / *Imbalance* |
| :-: | :--- | :--- | :--- | :--- | :---: | :--- |
| 1 | **`DummyClassifier`** *(most_frequent)* | Baseline Naif | Standar ML / *Slide 6* | Membuktikan jebakan akurasi `73,76%` (`Recall Fatal = 0%`) | Tidak | — |
| 2 | **K-Nearest Neighbors (KNN)** | *Instance-Based / Lazy Learner* | Kuliah Pak Surya; Passarella et al. (2026); Fiorentini & Losa (2020) | Model inti kuliah; uji kurva **$K$ ganjil** ala *Elbow* | **Ya (Wajib)** | `weights='distance'` / SMOTE |
| 3 | **Decision Tree (CART / Gini)** | *Single Rule-Based Tree* | Kuliah Pak Surya; Passarella et al. (2026) | Model inti kuliah; kontras *overfitting* vs. *pruned* | Tidak | `class_weight='balanced'` |
| 4 | **Random Forest** | *Bagging Tree Ensemble* | Kuliah Pak Surya; Breiman (2001); Grinsztajn et al. (2022); Passarella et al. (2026) | Model inti kuliah; kandidat kuat tabular campuran | Tidak | `class_weight='balanced'` |
| 5 | **Gaussian Naive Bayes** | *Probabilistic (Bayes MAP)* | Kuliah Pak Surya; Passarella et al. (2026) | Model inti kuliah; uji dampak korelasi fitur (`+0,67`, `+0,43`) | Disarankan | `priors` / SMOTE |
| 6 | **SVM (`LinearSVC` + `CalibratedClassifierCV`)** | *Maximum-Margin Hyperplane* | Kuliah Pak Surya; Passarella et al. (2026) | Model inti kuliah; pemisah linier terkalibrasi cepat | **Ya (Wajib)** | `class_weight='balanced'` |
| 7 | **`HistGradientBoostingClassifier`** | *Histogram Gradient Boosting (setara LightGBM)* | Ke et al. (2017); Grinsztajn et al. (2022); Dong et al. (2022) | Kandidat utama *state-of-the-art* tabular `100k+` baris | Tidak | `class_weight='balanced'` |
| 8 | **`VotingClassifier` (*Soft-Voting*)** | *Heterogeneous Multi-Model Ensemble* | **Slide 48 Pak Surya**; Dong et al. (2022); Passarella et al. (2026) | Uji *ablation* apakah gabungan model terbaik melampaui model tunggal | Mengikuti sub-model | Mengikuti sub-model |

### 6.3 Justifikasi Detail Setiap Model (Teori, Bentuk Dataset, Tujuan, & Literatur)

#### 1. `DummyClassifier` (Strategi: `most_frequent`)
- **Alasan Pemilihan:** Tolok ukur batas bawah wajib dalam eksperimen klasifikasi *imbalanced*. Pada dataset 2025, menebak `Slight` terus-menerus menghasilkan `Accuracy = 73,76%`, tetapi **`Recall Fatal = 0%`** dan **`Recall Serious = 0%`**. Ini menjadi pembuktian paling kuat di laporan mengapa **Akurasi tidak boleh menjadi metrik tunggal** (**Slide 6 & Slide 25**).

#### 2. K-Nearest Neighbors (KNN)
- **Dasar Teori:** *Lazy learner* non-parametrik yang mengklasifikasikan data baru berdasarkan *majority vote* dari $K$ tetangga terdekat menggunakan *Euclidean distance*.
- **Kesesuaian Dataset & Tujuan:** Karena dataset memiliki fitur spasial (`latitude`, `longitude`) dan profil kemiripan jalan, secara teori insiden serupa cenderung memiliki tingkat keparahan serupa. Diuji **nilai $K$ ganjil** (`3, 5, 7, 9, 11, 15, 21`) lengkap dengan grafik kurva ala *Elbow* sesuai arahan langsung Pak Surya di kuliah Klasifikasi.
- **Catatan & Risiko:** Wajib `StandardScaler` agar `avg_engine_cc` (`0–48.000`) tidak mendominasi fitur biner (`0/1`). Pada `81.218` baris latih dan ~35+ fitur, KNN rentan *curse of dimensionality* dan **waktu inferensi relatif lambat** dibanding pohon keputusan — diuji juga sebagai evaluasi kelayakan *real-time*.
- **Rujukan:** Materi Kuliah Pak Surya (Klasifikasi); Fiorentini & Losa (2020) [*Infrastructures*]; Passarella et al. (2026) [*Periodica Polytechnica Transportation Engineering*].

#### 3. Decision Tree (CART — *Gini Impurity*)
- **Dasar Teori:** Mempartisi ruang fitur secara rekursif berdasarkan pengurangan ketidkmurnian (*Gini Impurity* = $1 - \sum p_i^2$) menjadi aturan *if-then* yang sangat mudah diinterpretasi.
- **Kesesuaian Dataset & Tujuan:** Dataset UK Road Safety berisi banyak variabel ambang tegas (mis. `speed_limit >= 50`, `ada_motor == 1`, `light_conditions == 6`). Kita sengaja membandingkan pohon **tanpa batas (`max_depth=None`)** untuk memperlihatkan gejala ***overfitting*** (skor latih mendekati 100%, skor validasi jatuh) terhadap pohon **terpangkas (*pruned*: `max_depth`, `min_samples_leaf`)**.
- **Rujukan:** Materi Kuliah Pak Surya (Klasifikasi); Passarella et al. (2026).

#### 4. Random Forest (*Bagging Ensemble*)
- **Dasar Teori:** Membangun ratusan *Decision Tree* independen pada sampel *bootstrap* & subset fitur acak (*bagging*), lalu menggabungkan prediksinya lewat *majority/soft vote* (Breiman, 2001).
- **Kesesuaian Dataset & Tujuan:** Salah satu model terbaik menurut literatur untuk data tabular campuran (numerik miring ber-*outlier* seperti `avg_engine_cc` + biner hasil OHE + fitur spasial). Mampu meredam *overfitting* Decision Tree tunggal, menangani korelasi antar fitur (`speed_limit` vs `urban_or_rural_area` `+0,67`), menyediakan `feature_importances_` stabil untuk **Ablation Study**, dan tangguh terhadap *noise*.
- **Rujukan:** Materi Kuliah Pak Surya (Klasifikasi); Breiman (2001); Grinsztajn et al. (2022); Fiorentini & Losa (2020); Passarella et al. (2026).

#### 5. Gaussian Naive Bayes (*Probabilistic Classifier*)
- **Dasar Teori:** Menggunakan Teorema Bayes dengan asumsi independensi kondisional antar fitur dan memilih kelas dengan probabilitas *posterior* tertinggi (*Maximum A Posteriori / MAP*).
- **Kesesuaian Dataset & Tujuan:** Pelatihan dan inferensinya sangat cepat (`O(n·d)`). Namun yang paling penting secara akademis: **EDA Tubes 1 menemukan korelasi jelas antar fitur** (`speed_limit` vs `urban_or_rural_area` = `+0,67`; `weather_conditions` vs `road_surface_conditions` = `+0,43`). Menguji Naive Bayes memungkinkan tim membuktikan secara langsung di laporan bagaimana pelanggaran asumsi independensi (yang juga ditekankan Pak Surya di kelas) memengaruhi kualitas prediksi dan kalibrasi probabilitasnya.
- **Rujukan:** Materi Kuliah Pak Surya (Klasifikasi); Passarella et al. (2026).

#### 6. Support Vector Machine (`LinearSVC` + `CalibratedClassifierCV`)
- **Dasar Teori:** Mencari *hyperplane* pemisah optimal ($w \cdot x + b = 0$) dengan **margin maksimum** antar kelas, dikendalikan oleh parameter regularisasi **$C$**.
- **Kesesuaian Dataset & Tujuan:** Pada ukuran data latih **`81.218` baris**, `SVC(kernel='rbf')` memiliki kompleksitas komputasi $O(n^2 \text{ s.d. } n^3)$ yang sangat lambat dan tidak praktis di-tuning dengan `5-Fold CV`. Oleh karena itu dipilih **`LinearSVC`** ($O(n)$, wajib `StandardScaler`) yang dibungkus **`CalibratedClassifierCV`** (*Platt scaling / sigmoid*) agar tetap dapat menghasilkan **probabilitas 3 kelas** untuk perhitungan `PR-AUC`, `ROC-AUC`, dan *gauge* risiko KSI pada aplikasi. Tuning parameter $C \in \{0{,}01,\; 0{,}1,\; 1,\; 10\}$ dilakukan secara eksperimental.
- **Rujukan:** Materi Kuliah Pak Surya (Klasifikasi); Passarella et al. (2026).

#### 7. `HistGradientBoostingClassifier` (Histogram-Based GBDT, Setara LightGBM)
- **Dasar Teori:** *Ensemble boosting* sekuensial yang membangun pohon keputusan secara bertahap untuk memperbaiki gradien *error* residual dari pohon sebelumnya, dengan percepatan kuantisasi fitur berbasis histogram (mengadopsi konsep LightGBM; Ke et al., 2017) dan tersedia **bawaan di `scikit-learn`** tanpa ketergantungan library eksternal berat.
- **Kesesuaian Dataset & Tujuan:** **Kandidat kuat performa terbaik** untuk dataset tabular berskala besar (`101.525` baris) dengan interaksi non-linier kompleks (misalnya: *batas kecepatan `60 mph` + gelap tanpa lampu + melibatkan motor + area rural* secara bersamaan melonjakkan risiko *Fatal*, yang sulit ditangkap pemisah linier). Keunggulan lainnya: mendukung `class_weight='balanced'`, sangat tahan *outlier*, cepat dilatih pada `5-Fold CV`, dan **inferensi sangat ringan (`< 20 ms`)** untuk pengalaman *real-time* di Web App *RoadGuard UK*.
- **Rujukan:** Ke et al. (2017) [NeurIPS]; Grinsztajn et al. (2022) [NeurIPS]; Dong et al. (2022) [*IJERPH*]; Passarella et al. (2026).

#### 8. `VotingClassifier` (*Soft-Voting Multi-Model Ensemble*)
- **Dasar Teori:** Menggabungkan distribusi probabilitas terkalibrasi dari beberapa model berbeda (*mis. HistGradientBoosting + Random Forest + Calibrated LinearSVC*) sehingga kesalahan sistematis satu algoritma saling dikoreksi oleh paradigma algoritma lainnya.
- **Kesesuaian Dataset & Tujuan:** **Menjawab langsung materi Slide 48 Pak Surya (*Ablation Study* — penyesuaian jumlah model *ensemble*, terinspirasi riset *traffic prediction* beliau)**. Di notebook akan diuji kombinasi 2, 3, hingga 4 model terbaik untuk melihat apakah *soft-voting ensemble* benar-benar melampaui model tunggal terbaik pada metrik **`Macro F2-Score`** dan **`PR-AUC`**, sekaligus mempertimbangkan *trade-off* ukuran file model dan kecepatan inferensi sebelum *deployment*.
- **Rujukan:** **Slide 48 `Week 11 - SMC`** (Pak Surya); Dong et al. (2022); Passarella et al. (2026).

### 6.4 Mengapa *Tidak* Menggunakan *Deep Learning* (MLP / CNN / RNN)?
1. **Bukti Empiris Tabular (*Grinsztajn et al., NeurIPS 2022*):** Dalam benchmark pada 45 dataset tabular, model berbasis pohon (*Random Forest* & *Gradient Boosted Decision Trees*) secara konsisten mengungguli *deep learning* karena: (a) mampu belajar fungsi batas keputusan yang tajam/tidak halus (*piecewise-constant*), (b) lebih kebal terhadap fitur yang kurang informatif/*noise*, dan (c) menghormati orientasi sumbu fitur heterogen (`usia`, `kecepatan`, `kode biner OHE`).
2. **Bukan Data Citra / Sekuensial Panjang:** Dataset berbentuk tabel relasional murni (bukan gambar seperti CNN atau teks/video), sehingga *deep learning* tidak sepadan secara biaya komputasi, transparansi (*explainability*), maupun kesesuaian dengan materi inti perkuliahan.

---

## 7. Rencana Validasi, Penanganan *Imbalance*, Metrik Evaluasi, & *Ablation Study*

| Komponen | Rancangan Teknis | Alasan & Acuan |
| :--- | :--- | :--- |
| **Skema Split** | `Stratified Train/Test Split` **80% Latih (`81.218`) : 20% Uji (`20.305`)**, `random_state=42` *(dari `101.523` baris valid spasial pasca-penghapusan 2 baris tanpa koordinat)* | Menjaga proporsi `1,43% / 24,81% / 73,76%` tetap identik dan mengunci *test set* murni untuk evaluasi akhir. |
| **Cross-Validation** | **`Stratified 5-Fold CV`** pada data latih (`mean ± std`) + uji stabilitas multi-seed (`42–46`) | Sesuai **Slide 26** Pak Surya untuk mengurangi varians & mencegah *overfitting*; semua *imputer, scaler, encoder, BallTree,* dan *SMOTE* wajib di-*fit* hanya di *train fold*. |
| **Penanganan *Imbalance*** | Bandingkan: (1) *Default* (tanpa bobot), (2) `class_weight='balanced'`, (3) **SMOTE** (Chawla et al., 2002) *(hanya pada train fold)*, (4) *Threshold Tuning* probabilitas untuk mengoptimalkan $F_2$ | Mencegah model mengabaikan kelas minoritas *Fatal* (`1,43%`). |
| **Metrik Utama Penentu Model** | **`Macro F2-Score`**, **`Recall Fatal & Serious`**, dan **`PR-AUC (Average Precision)`** | Sesuai **Slide 25 (`Metric untuk Imbalanced Dataset`)** & Saito & Rehmsmeier (2015): *False Negative* pada risiko keselamatan jiwa jauh lebih mahal daripada *False Positive*. |
| **Metrik Pendukung Wajib** | `Macro F1-Score`, `Weighted F1`, `ROC-AUC (OvR Macro & KSI Binary)`, `MCC`, `Accuracy`, `Confusion Matrix 3×3` (jumlah & % normalisasi baris), serta **latensi inferensi (ms)** | Melengkapi gambaran keseluruhan performa dan kelayakan *real-time deployment*. |
| **Rencana *Ablation Study* (4 Uji)** | **Uji 1 (Tahap Fitur):** Baseline Tubes 1 $\to$ +Grup A $\to$ +Spasial $\to$ vs. +TKP/Casualties<br>**Uji 2 (Top-$K$ Fitur):** `5, 8, 12, 16, Semua` fitur berdasarkan *importance*<br>**Uji 3 (*Imbalance*):** Default vs. `class_weight='balanced'` vs. SMOTE<br>**Uji 4 (*Ensemble*):** Model tunggal terbaik vs. *Soft-Voting* (2, 3, 4 model) | Menjawab langsung penekanan baru Pak Surya pada **Slide 48** (*Ablation Study*). |

---

## 8. Daftar Referensi Ilmiah Terverifikasi

1. Breiman, L. (2001). Random forests. *Machine Learning*, 45(1), 5–32. https://doi.org/10.1023/A:1010933404324
2. Chawla, N. V., Bowyer, K. W., Hall, L. O., & Kegelmeyer, W. P. (2002). SMOTE: Synthetic minority over-sampling technique. *Journal of Artificial Intelligence Research*, 16, 321–357. https://doi.org/10.1613/jair.953
3. Department for Transport (DfT). (2025). *Road Safety Open Dataset (STATS19) 2025: Collision, Vehicle, Casualty, and Data Guide*. United Kingdom. https://www.gov.uk/government/collections/road-accidents-and-safety-statistics
4. Dong, S., Khattak, A., Ullah, I., Zhou, J., & Hussain, A. (2022). Predicting and analyzing road traffic injury severity using boosting-based ensemble learning models with SHAPley additive exPlanations. *International Journal of Environmental Research and Public Health*, 19(5), 2925. https://doi.org/10.3390/ijerph19052925
5. Fiorentini, N., & Losa, M. (2020). Handling imbalanced data in road crash severity prediction by machine learning algorithms. *Infrastructures*, 5(7), 61. https://doi.org/10.3390/infrastructures5070061
6. Grinsztajn, L., Oyallon, E., & Varoquaux, G. (2022). Why do tree-based models still outperform deep learning on typical tabular data? *Advances in Neural Information Processing Systems (NeurIPS 2022)*, 35, 507–520. https://doi.org/10.52202/068431-0037
7. Gupta, U., Varun, M. K., & Srinivasa, G. (2022). A comprehensive study of road traffic accidents: Hotspot analysis and severity prediction using machine learning. *2022 IEEE Bombay Section Signature Conference (IBSSC)*, 1–6. https://doi.org/10.1109/IBSSC56953.2022.10037449
8. Jain, R., & Bhat, A. (2022). Determining statistically significant road accident spatial hotspots using machine learning approaches. *2022 4th International Conference on Advances in Computing, Communication Control and Networking (ICAC3N)*. https://doi.org/10.1109/icac3n56670.2022.10074260
9. Ke, G., Meng, Q., Finley, T., Wang, T., Chen, W., Ma, W., Ye, Q., & Liu, T.-Y. (2017). LightGBM: A highly efficient gradient boosting decision tree. *Advances in Neural Information Processing Systems (NeurIPS 2017)*, 30, 3146–3154.
10. Nasution, S. M. (2026). *Materi Kuliah Data Sains dan Analisis: Klasifikasi, Clustering, dan Week 11 - SMC (Evaluasi Performa Model & Ablation Study)*. Telkom University.
11. Passarella, R., Isbatudinia, I., Marieska, M. D., Kurniawan, D., Rahmat, R. F., & Veny, H. (2026). Evaluation and comparison of classification models for predicting crash severity. *Periodica Polytechnica Transportation Engineering*. https://doi.org/10.3311/PPtr.41673
12. Saito, T., & Rehmsmeier, M. (2015). The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets. *PLOS ONE*, 10(3), e0118432. https://doi.org/10.1371/journal.pone.0118432

---

## 9. Status Tahapan Eksekusi

> **Catatan Status:** **Tahap 1** (Notebook ML), **Tahap 2** (Web App Streamlit *RoadGuard UK*), dan **Tahap 3** (Laporan Tubes 2 polos `.md`/`.docx`/`.pdf`) sudah selesai dan terverifikasi; **Tahap 4** (PPT & naskah tanya-jawab) menunggu pengerjaan berikutnya.

1. **Tahap 1 — Selesai (`Tugas_Besar_2_Modeling_ML.ipynb`):** Reproduksi data + *Feature Engineering* Grup A (`ada_supir_*` biner) & Spasial + Clustering (`K-Means` & `DBSCAN`) + komparasi 8 model (`5-Fold CV`) + kalibrasi probabilitas Out-of-Fold + 4 uji *Ablation Study* + seluruh grafik evaluasi `300 DPI` + ekspor 1 pipeline terbaik (`.joblib`).
2. **Tahap 2 — Selesai (`app_roadguard_uk.py`):** Web App gaya Google Maps Light Mode dengan 4 halaman (`Cek Lokasi`, `Cek Rute` preset & 2 titik bebas, `Peta Zona Rawan`, `Data & Audit Model`), kunci peta Great Britain, blokir luar UK, *snap* nama jalan OSRM, dan mode *offline* cadangan.
3. **Tahap 3 — Selesai (`Laporan_Tugas_Besar_2_RoadGuard_UK.md`, `.docx`, `.pdf`):** **21 halaman**, **13 tabel**, **14 gambar** (10 grafik evaluasi/EDA + 4 screenshot Chrome *live*), format hitam-putih Times New Roman polos sesuai template Tubes 1.
4. **Tahap 4 — Belum dibuat — Bahan Presentasi PPT & Naskah Tanya-Jawab Pak Surya.**
