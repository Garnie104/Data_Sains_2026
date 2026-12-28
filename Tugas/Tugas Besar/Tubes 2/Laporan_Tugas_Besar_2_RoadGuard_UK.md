# TUGAS BESAR 2 DATA SAINS DAN ANALISIS
## PENGELOMPOKAN ZONA RAWAN, KLASIFIKASI KEPARAHAN, DAN DEPLOYMENT APLIKASI WEB ROADGUARD UK (DATASET UK ROAD SAFETY 2025)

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

## 1. Latar Belakang, Urgensi, dan Ruang Lingkup

Data resmi *UK Department for Transport* (DfT, 2025) — STATS19 — merekam **101.525 kecelakaan** berujung cedera fisik yang tersebar pada tiga berkas terpisah: `Collision` (101.525 baris), `Vehicle` (183.948 baris), dan `Casualty` (127.883 baris) dengan total gabungan **413.356 baris**. Dari seluruh kejadian tersebut, **26.644 kasus (26,24%)** termasuk kategori KSI (*Killed or Seriously Injured*: 25.191 *Serious* dan 1.453 *Fatal*), sedangkan sisanya 74.881 kasus (73,76%) berstatus *Slight*. Ketimpangan kelas mencapai rasio **51,5 : 1** antara kelas mayoritas (`Slight`) dan minoritas ekstrem (`Fatal`, 1,43%).

Tingkat keparahan cedera berbeda tajam menurut konteks lokasi, waktu, dan jenis kendaraan. Di pusat kota London (mobil, batas 20–30 mph, siang hari), proporsi historis KSI hanya **16,7%** dengan kematian **0,3%**. Sebaliknya, kecelakaan sepeda motor di jalan pedesaan berbatas kecepatan 60 mph mencatat KSI **58,6%** dan kematian **6,4%**. Data mentah yang terpecah lintas berkas menyulitkan pengguna jalan maupun dinas keselamatan membaca pola risiko tersebut secara cepat sebelum perjalanan dimulai.

Klasifikasi satu label kelas (`Fatal` / `Serious` / `Slight`) saja tidak memadai untuk penggunaan operasional. Dalam praktik tanggap darurat, ambulans tetap diberangkatkan untuk kecelakaan ringan maupun berat. Nilai guna yang nyata terletak pada pencegahan sebelum berangkat dan pemetaan prioritas infrastruktur. Oleh karena itu, **RoadGuard UK** dibangun dengan ruang lingkup dua tahap (*two-stage*):

1. **Pengelompokan (*Clustering*):** mengidentifikasi zona padat kecelakaan parah (KSI) di Britania Raya sebagai peta *blackspot* sekaligus menghasilkan fitur spasial bagi tahap prediksi.
2. **Klasifikasi, Kalibrasi, dan *Deployment*:** memprediksi kelas keparahan `collision_severity` beserta skor peluang KSI terkalibrasi, penjelasan kontribusi faktor (XAI lokal), dan simulasi perubahan kondisi (*What-If*) dalam aplikasi web interaktif.

Sistem ini melayani dua kelompok pengguna utama: (a) **pengendara dan operator armada** yang memeriksa risiko titik lokasi atau rute perjalanan sebelum berangkat (`Cek Lokasi` dan `Cek Rute`), serta (b) **dinas jalan raya dan perencana keselamatan** yang memetakan 68 zona *hotspot* KSI dan menguji dampak penurunan batas kecepatan (`Peta Zona Rawan` dan simulasi *What-If*).

**Batasan *Conditional Severity*:** STATS19 hanya mendata kecelakaan yang menimbulkan cedera fisik dan dilaporkan ke polisi; perjalanan yang berlangsung selamat tidak tercatat. Oleh sebab itu, skor pada sistem ini menyatakan **tingkat keparahan *jika* insiden terjadi**, bukan peluang terjadinya kecelakaan.

---

## 2. Jembatan Tubes 1 ke Tubes 2, Pembersihan Fitur Baru, dan Skema Anti-Leakage

### 2.1 Perbedaan Basis Data dan Alur *Pre-processing* (Tubes 1 vs. Tubes 2)

Tugas Besar 1 menghasilkan berkas bersih berukuran `101.525 × 39` untuk tujuan *Exploratory Data Analysis* (EDA) dan pembersihan awal. Berkas tersebut belum dapat dipakai langsung sebagai masukan pemodelan *deployment* Tubes 2 karena dua alasan teknis:

1. **Kekurangan atribut spasial dan konteks jalan/kendaraan:** Tubes 1 belum mengekstrak koordinat geografis (`latitude`, `longitude`), jenis kendaraan (`vehicle_type`, `escooter_flag`), jenis kelamin pengemudi (`sex_of_driver`), maupun atribut infrastruktur (`first_road_class`, `junction_detail`, `pedestrian_crossing`). Tanpa koordinat, tahap *clustering* zona rawan dan pemindaian rute di peta tidak dapat dijalankan.
2. **Risiko kebocoran data (*data leakage*):** Tubes 1 menjalankan imputasi nilai kosong dan *One-Hot Encoding* (OHE) secara global sebelum pembagian data latih-uji, serta menyimpan `number_of_casualties` dan `number_of_vehicles` yang baru diketahui sesudah kecelakaan terjadi.

Oleh karena itu, *notebook* Tubes 2 membaca ulang tiga berkas CSV mentah asli (`Collision` 101.525 × 44, `Vehicle` 183.948 × 32, `Casualty` 127.883 × 23; total **99 kolom mentah**) dan membangun ulang *pipeline* bersih pasca-pembagian data. Tabel 1 merinci perbedaan eksplisit antara Tubes 1 dan Tubes 2.

*Tabel 1. Perbandingan Eksplisit Pipeline Data Tubes 1 vs. Tubes 2*

| Aspek | Tubes 1 (EDA & Pembersihan Awal) | Tubes 2 (Pemodelan ML & *Deployment*) | Justifikasi Perubahan |
| :--- | :--- | :--- | :--- |
| **Sumber & Dimensi** | Gabungan 3 CSV → `101.525 × 39` | Pembacaan ulang 3 CSV mentah (99 kolom) → **`101.523 × 27`** fitur pra-kejadian | 2 baris tanpa `latitude`/`longitude` dihapus agar pemetaan spasial akurat; kolom tambahan diambil langsung dari sumber resmi. |
| **Fitur Dipertahankan** | 15 parameter dasar + `month` | **11 fitur inti:** `day_of_week`, `hour`, `month`, `speed_limit`, `avg_driver_age`, `avg_engine_cc`, `road_type`, `weather_conditions`, `light_conditions`, `road_surface_conditions`, `urban_or_rural_area` | Informasi waktu, batas kecepatan, profil pengemudi/mesin, dan cuaca tersedia sebelum perjalanan dimulai. |
| **Fitur Tubes 1 Dilepas dari *Deploy*** | Menyertakan `number_of_casualties` dan `number_of_vehicles` | Dipindahkan khusus ke pembanding TKP pada *Ablation Study 1* | Jumlah korban dan jumlah kendaraan yang terlibat baru diketahui **setelah** tabrakan (*temporal leakage*). |
| **Fitur Baru Ditambahkan** | Belum tersedia | **12 fitur Grup A** (jalan, kendaraan, pengemudi) + **4 fitur spasial/hotspot** | EDA membuktikan jenis kendaraan, infrastruktur jalan, dan kepadatan lokasi membedakan risiko KSI secara kuat. |
| **Urutan *Pre-processing*** | Imputasi dan OHE global sebelum *split* | *Stratified Split* **80:20** (`81.218 / 20.305`, `random_state=42`) lebih dulu; seluruh imputasi, `StandardScaler`, OHE, `BallTree`, `DBSCAN`, `SMOTE`, dan kalibrasi di-*fit* ketat di *train fold* | Menjamin **0% *data leakage*** antara *Train Set* dan *Hold-Out Test Set* sesuai kaidah evaluasi ilmiah. |

### 2.2 Audit *Missing Values* dan Pembersihan Khusus Fitur Tambahan Tubes 2

Seluruh aturan validasi dasar Tubes 1 tetap diterapkan pada pembacaan ulang CSV: pemeriksaan duplikasi (`0` duplikat pada `collision_index`), konversi kode sentinel `-1` menjadi `NaN`, serta validasi rentang nilai (`speed_limit` 1–70 mph, `urban_or_rural_area` kode 1 atau 2, `age_of_driver` 10–105 tahun, dan `engine_capacity_cc > 0`).

Untuk delapan kolom baru yang diambil dari berkas `Collision` dan `Vehicle`, dilakukan audit nilai kosong (`-1`/`NaN`) dan penentuan strategi pembersihan khusus agar tidak membuang data berharga maupun menimbulkan *train–serving skew* (Tabel 2).

*Tabel 2. Audit Nilai Kosong (`-1`/`NaN`) dan Pembersihan 8 Kolom Baru Tubes 2*

| Nama Kolom Baru | Tabel Asal | Jumlah `-1`/`NaN` (%) | Perlakuan Pembersihan & Alasan Teknis |
| :--- | :--- | :---: | :--- |
| `latitude`, `longitude` | `Collision` | 2 (0,00%) | **2 baris dihapus** (tersisa 101.523 baris valid spasial); koordinat bumi tidak boleh diimputasi rata-rata karena memindahkan lokasi kejadian. |
| `first_road_class` | `Collision` | 6 (0,01%) | Imputasi **Modus** di dalam *train fold* dilanjutkan *One-Hot Encoding*. |
| `junction_detail` | `Collision` | 6.701 (6,60%) | Imputasi **Modus** di dalam *train fold* dilanjutkan *One-Hot Encoding*. |
| `pedestrian_crossing` | `Collision` | 6.527 (6,43%) | Imputasi **Modus** di dalam *train fold* dilanjutkan *One-Hot Encoding*. |
| `vehicle_type` | `Vehicle` | 1.478 (0,80% dari 183.948) | Dipetakan ke indikator biner level kejadian (`ada_motor`, `ada_truk_bus`, `ada_sepeda`, `ada_van`, `ada_mobil`); kode `-1` otomatis bernilai `0` tanpa membuang kejadian. |
| `escooter_flag` | `Vehicle` | 0 (0,00%) | Lengkap 100%; langsung diagregasi menjadi indikator biner `ada_escooter` (`0/1`). |
| `sex_of_driver` | `Vehicle` | `-1`: 4.307 (2,34%); kode `3`: 20.183 (10,97%) | Gabungan memengaruhi **22.011 kejadian (21,68%)**. Dipertahankan sebagai flag biner `ada_supir_tidak_diketahui` (`0/1`) bersama `ada_supir_pria` dan `ada_supir_wanita`. |

Strategi biner pada `sex_of_driver` didasarkan pada dua justifikasi penting:

1. **Menjaga sinyal domain tanpa kehilangan 21,68% data:** kode *Not known* umumnya muncul pada insiden tabrak lari atau kendaraan terparkir yang melibatkan risiko cedera berbeda. Menghapus 22.011 kejadian akan memicu bias sampel.
2. **Menghilangkan *train–serving skew*:** versi awal sempat menggunakan fitur hitungan (`jml_supir_pria`, `jml_supir_wanita`, `jml_supir_tidak_diketahui`). Jumlah tersebut secara tidak langsung membocorkan `number_of_vehicles` dan tidak selaras saat pengguna aplikasi web hanya memasukkan 1 profil pengemudi. Konversi ke indikator biner `0/1` (`ada_supir_*`) menghilangkan kebocoran tersebut.

Pembagian data pasca-pembersihan menggunakan **`Stratified Train/Test Split 80:20`** (`random_state=42`): **81.218 baris *Train Set*** dan **20.305 baris *Hold-Out Test Set***. Proporsi kelas identik pada kedua himpunan (`Fatal` 1,43%, `Serious` 24,81%, `Slight` 73,76%; total KSI 26,24%).

### 2.3 Seleksi 27 Fitur Pra-Kejadian, Pembuangan Kolom, dan Bukti EDA

Dari 99 kolom mentah, dipilih tepat **27 fitur pra-kejadian** yang realistis tersedia sebelum seseorang melakukan perjalanan (Tabel 3). Enam fitur TKP/pasca-tabrakan disimpan terpisah khusus untuk mengukur batas atas informasi pada *Ablation Study 1* dan tidak disertakan pada model *deployment*.

*Tabel 3. Kelompok 27 Fitur Model Deployment dan 6 Fitur Pembanding TKP*

| Kelompok Fitur | Jumlah | Nama Kolom | Tipe & Perlakuan |
| :--- | :---: | :--- | :--- |
| **Basis Tubes 1** | 11 | `day_of_week`, `hour`, `month`, `speed_limit`, `avg_driver_age`, `avg_engine_cc`, `road_type`, `weather_conditions`, `light_conditions`, `road_surface_conditions`, `urban_or_rural_area` | 6 numerik (Median + `StandardScaler` untuk KNN/SVM) + 5 kategorikal (Modus + OHE). |
| **Grup A (Jalan & Kendaraan)** | 12 | `first_road_class`, `junction_detail`, `pedestrian_crossing`, `ada_truk_bus`, `ada_motor`, `ada_sepeda`, `ada_escooter`, `ada_van`, `ada_mobil`, `ada_supir_pria`, `ada_supir_wanita`, `ada_supir_tidak_diketahui` | 3 kategorikal (Modus + OHE) + 9 biner (`0/1`). |
| **Spasial & Hotspot** | 4 | `latitude`, `longitude`, `local_crash_density_1km`, `is_hotspot_dbscan` | Dihitung ketat per *train fold* via `BallTree` (*Haversine*) dan klaster DBSCAN. |
| **Pembanding TKP** *(non-deploy)* | 6 | `number_of_vehicles`, `ada_pejalan_kaki`, `ada_keluar_jalur`, `ada_tabrak_objek_luar`, `ada_selip_terbalik`, `number_of_casualties` | Hanya dipakai pada *Ablation Study 1* sebagai tolok ukur batas prediksi pra-kejadian. |

Sekitar 72 kolom mentah lainnya dibuang berdasarkan tiga kriteria objektif:
- **Kebocoran target (*target leakage*):** `enhanced_severity_collision`, `collision_injury_based`, `collision_adjusted_severity_*`, `did_police_officer_attend_scene_of_accident`, dan `casualty_severity` karena baru tercatat dari hasil investigasi pasca-insiden.
- **Nilai kosong masif:** `local_authority_district` (100% kosong), `age_of_vehicle` (100%), kolom berakhiran `*_historic` (86,5–87,8%), `special_conditions_at_site` (86,5%), dan `junction_control` (43,8%).
- **Identitas & kardinalitas ekstrem:** `lsoa_*`, `road_number`, dan `generic_make_model` yang berisiko memicu *overfitting* serta tidak dapat digeneralisasi ke titik peta bebas.

![Gambar 1. Perbandingan Risiko KSI per Jenis Kendaraan dan Persentase Fatal per Fitur Infrastruktur Jalan (UK 2025)](output_grafik/10_eda_fitur_tambahan_tubes2.png)

Gambar 1 merangkum dasar empiris penambahan Grup A dari data mentah 2025:
- **Jenis kendaraan (% KSI / % Fatal):** `Sepeda Motor` (`n = 16.244`) menempati KSI tertinggi **38,4% / 2,43%**; disusul `E-Scooter` (`n = 1.377`) **34,6% / 0,65%**, `Sepeda` (`n = 16.606`) **27,3% / 0,52%**, `Truk/Bus` (`n = 6.565`) **26,9% / 3,34%** (persentase kematian tertinggi akibat massa kendaraan), `Mobil/Taksi` (`n = 86.551`) **24,4% / 1,24%**, dan `Van` (`n = 11.859`) **24,2% / 1,59%**.
- **Infrastruktur jalan (% Fatal):** jalan bebas hambatan `Motorway (M)` (`n = 3.054`) mencatat **2,39%**, ruas `Non-Simpang` (`n = 45.333`) **2,09%**, dan lokasi `Tanpa Zebra Cross` (`n = 74.538`) **1,72%**. Sebaliknya, `Persimpangan T/Cross` (`n = 37.654`) turun ke **0,93%**, `Zebra/Non-Lampu` (`n = 573`) **0,70%**, dan penyeberangan `Berlampu Pelican/Puffin` (`n = 3.757`) hanya **0,21%** — sekitar **8× lebih rendah** daripada ruas tanpa fasilitas penyeberangan.

---

## 3. Pengelompokan Zona Rawan (*Clustering Hotspot* KSI)

### 3.1 Justifikasi Subset Data, Metrik Jarak *Haversine*, dan *Silhouette Coefficient*

Tahap *clustering* diterapkan khusus pada **21.314 titik kejadian KSI** (`Fatal + Serious`) di dalam *Train Set*. Pendekatan pemetaan *spatial hotspot* yang dipadukan dengan prediksi keparahan kecelakaan ini sejalan dengan praktik riset keselamatan jalan berbasis *machine learning* (Gupta et al., 2022; Jain & Bhat, 2022). Pembatasan pada KSI bertujuan mengisolasi pusat kecelakaan parah/kematian — bukan sekadar kemacetan berujung goresan ringan — sekaligus memastikan koordinat *Test Set* tidak pernah membocorkan lokasi *hotspot*.

Karena Britania Raya terletak pada lintang tinggi (~50°–59° LU), jarak 1° bujur lebih pendek secara fisik daripada 1° lintang. Oleh sebab itu, perhitungan jarak antar koordinat menggunakan metrik permukaan bola ***Haversine* (dalam kilometer)**, bukan jarak *Euclidean* bidang datar. Evaluasi kualitas klaster tanpa label menggunakan **`Silhouette Coefficient`**, yaitu `s(i) = (b(i) − a(i)) / max(a(i), b(i))`, dengan `a(i)` adalah jarak rata-rata ke anggota klaster sendiri dan `b(i)` ke klaster terdekat lainnya. Nilai mendekati `+1` menandakan klaster kompak dan terpisah jelas.

### 3.2 Perbandingan `K-Means` vs. Grid 9 Konfigurasi `DBSCAN`

Dua algoritma kontras dibandingkan:
- **`K-Means` (*Elbow Method*, K = 2...12):** skor *Silhouette* berturut-turut menunjukkan `K = 2` (`0,4548`), `K = 3` (`0,4731`), **`K = 4` (`0,5258`, `WCSS = 18.476,81`)**, `K = 5` (`0,4520`), hingga `K = 12` (`0,4586`). Meskipun `K = 4` optimal secara matematis, algoritma ini membagi Britania Raya menjadi empat wilayah makro (Skotlandia, Utara, Barat Daya, serta London dan Tenggara) dan memaksa insiden pedesaan terpencil tetap masuk ke klaster sehingga tidak efektif menunjuk *blackspot* kota.
- **`DBSCAN` (*Haversine*):** diuji 9 kombinasi `(eps_km, min_samples)` untuk mencari titik keseimbangan antara kepadatan lokal, pemisahan *noise*, dan cakupan kota (Tabel 4).

*Tabel 4. Hasil Evaluasi Grid 9 Konfigurasi Parameter DBSCAN (Haversine, 21.314 Titik KSI Train)*

| Konfigurasi (`eps` km, `min_samples`) | Jumlah Klaster | Rasio *Noise* (%) | *Silhouette* (Non-*Noise*) | Keputusan & Alasan |
| :---: | :---: | :---: | :---: | :--- |
| `(0,5 km; 15)` | 16 | 98,14% | 0,5472 | Terlalu sempit; nyaris seluruh titik dianggap *noise*. |
| `(0,5 km; 25)` | 1 | 99,86% | – | Hanya menangkap 1 pusat kota; tidak representatif. |
| `(1,0 km; 15)` | 45 | 86,94% | 0,3478 | Kekompakan rendah dan masih terlalu banyak *noise*. |
| `(1,0 km; 25)` | 14 | 93,80% | 0,2057 | *Silhouette* terendah; klaster saling berdekatan. |
| `(1,0 km; 40)` | 2 | 97,91% | 0,6343 | Hanya 2 klaster; gagal menangkap kota di luar London. |
| `(1,5 km; 20)` | 53 | 79,11% | 0,3072 | Cakupan cukup baik tetapi pemisahan klaster lemah. |
| `(1,5 km; 30)` | 22 | 87,25% | 0,4335 | Kehilangan sebagian besar kota menengah Inggris. |
| **`(2,5 km; 25)`** | **68** | **61,59%** | **0,5735** | **TERPILIH:** seimbang antara kekompakan, pemisahan *noise*, dan cakupan 68 kota. |
| `(2,5 km; 40)` | 24 | 75,86% | 0,8283 | Ditolak: *Silhouette* tinggi tetapi membuang 75,9% data dan kota menengah. |

Konfigurasi **`(2,5 km; 25)`** dipilih karena mengelompokkan **38,41%** titik KSI padat ke dalam **68 zona hotspot** yang mencakup kota besar maupun kota menengah di Inggris, Skotlandia, dan Wales sambil menyisihkan **61,59%** insiden tersebar sebagai *noise*. Keanggotaan titik terhadap 68 *core point* ini selanjutnya diteruskan menjadi fitur biner `is_hotspot_dbscan` pada tahap klasifikasi.

![Gambar 2. Kurva Elbow Method, Silhouette Coefficient K-Means, dan Perbandingan Konfigurasi DBSCAN](output_grafik/01_clustering_elbow_silhouette.png)

![Gambar 3. Perbandingan Pemetaan Klaster K-Means (K = 4) vs. 68 Zona Hotspot KSI DBSCAN (eps = 2,5 km)](output_grafik/02_clustering_uk_hotspot_map.png)

### 3.3 Profil Sepuluh Zona Hotspot KSI Terpadat UK 2025

*Tabel 5. Sepuluh Zona Hotspot KSI Terpadat UK 2025 (DBSCAN eps = 2,5 km, min_samples = 25 pada Train Set)*

| Peringkat | Klaster | Jumlah KSI | Jumlah Fatal | Fatal (%) | Pusat (Lat, Lon) & Kota | Kecepatan Dominan |
| :---: | :---: | :---: | :---: | :---: | :--- | :---: |
| 1 | #0 | 2.963 | 68 | 2,29% | 51,5045, −0,1266 (London Pusat) | 20 mph |
| 2 | #8 | 433 | 19 | 4,39% | 52,4831, −1,9097 (Birmingham) | 30 mph |
| 3 | #9 | 344 | 13 | 3,78% | 53,4687, −2,2344 (Manchester) | 30 mph |
| 4 | #14 | 238 | 3 | 1,26% | 53,8045, −1,5502 (Leeds) | 30 mph |
| 5 | #13 | 214 | 6 | 2,80% | 53,4205, −2,9673 (Liverpool) | 30 mph |
| 6 | #1 | 193 | 2 | 1,04% | 51,4683, −2,5734 (Bristol) | 20 mph |
| 7 | #11 | 180 | 5 | 2,78% | 55,8547, −4,2546 (Glasgow) | 30 mph |
| 8 | #2 | 167 | 2 | 1,20% | 53,3857, −1,4640 (Sheffield) | 30 mph |
| 9 | #7 | 163 | 9 | 5,52% | 52,9666, −1,1629 (Nottingham) | 30 mph |
| 10 | #20 | 162 | 3 | 1,85% | 53,7955, −1,7586 (Bradford) | 30 mph |

Seluruh sepuluh *hotspot* terpadat berada pada koridor perkotaan dengan batas kecepatan dominan **20–30 mph** akibat tingginya interaksi kendaraan bermotor dengan pejalan kaki, pesepeda, dan pengendara sepeda motor. Meski volume tertinggi berada di London Pusat (2.963 KSI), proporsi kematian di dalam zona tertinggi muncul di **Nottingham (5,52%)** dan **Birmingham (4,39%)**, mengindikasikan perlunya audit persimpangan spesifik di kedua kota tersebut.

---

## 4. Pemodelan Klasifikasi Multi-Kelas, Justifikasi Metodologi, Tuning, dan *Ablation Study*

### 4.1 Justifikasi Pemilihan Metrik Evaluasi

Pada ketimpangan kelas **51,5 : 1**, metrik **`Accuracy`** tidak sah dijadikan acuan tunggal karena model naif yang selalu menebak `Slight` langsung meraih akurasi **73,76%** sembari melewatkan 100% kasus kematian. Evaluasi Tubes 2 karenanya bertumpu pada empat metrik komplementer:

1. **`Macro F2-Score` (metrik penentu utama):** dirumuskan `F₂ = (1 + β²) × (Precision × Recall) / (β² × Precision + Recall)` dengan `β = 2`. Nilai `β = 2` memberi bobot **`Recall` dua kali lebih besar** dibanding `Precision`, selaras dengan prinsip keselamatan jalan bahwa melewatkan kecelakaan fatal berbiaya jauh lebih tinggi daripada peringatan dini berlebih. Perataan *macro* memastikan kelas `Fatal` (1,43%) berbobot setara dengan `Slight` (73,76%).
2. **`PR-AUC KSI`:** luas di bawah kurva *Precision–Recall* untuk kategori gabungan `Fatal + Serious`, terbukti lebih informatif dibanding ROC pada data tidak seimbang (Saito & Rehmsmeier, 2015).
3. **`ROC-AUC OvR` (*One-vs-Rest*):** menilai ketajaman pemeringkatan probabilitas lintas ketiga kelas terlepas dari pilihan ambang keputusan.
4. **`MCC` (*Matthews Correlation Coefficient*):** korelasi ringkas yang hanya bernilai tinggi apabila seluruh sel *confusion matrix* terprediksi baik.

### 4.2 Justifikasi Pemilihan 8 Kandidat Model dan Alasan Tanpa *Deep Learning*

Mengacu pada *No Free Lunch Theorem*, tidak ada satu algoritma yang otomatis unggul di semua distribusi data. Karena itu dibandingkan **8 kandidat lintas 6 paradigma** yang mencakup *baseline* naif, lima algoritma klasifikasi klasik (`KNN`, `Decision Tree`, `Random Forest`, `Naive Bayes`, dan `SVM`), model *boosting* tabular modern, dan *ensemble* (Tabel 6).

*Tabel 6. Matriks Justifikasi 8 Kandidat Model Lintas 6 Paradigma*

| Kandidat Model | Paradigma | Alasan Pemilihan & Kesesuaian Dataset | *Scaling* & Penanganan *Imbalance* |
| :--- | :--- | :--- | :--- |
| 1. `DummyClassifier` | *Baseline* naif | Menguji batas bawah tebakan mayoritas & membuktikan jebakan `Accuracy`. | Tidak perlu; strategi `most_frequent`. |
| 2. `KNN (K = 21)` | Berbasis jarak (*lazy*) | Memanfaatkan kemiripan kondisi lokal jalan & cuaca antar kejadian. | Wajib `StandardScaler`; bobot jarak `distance`. |
| 3. `Decision Tree` | Pohon tunggal | Menangkap interaksi non-linier dan mudah diinterpretasi sebagai pembanding *ensemble*. | Tidak perlu *scaling*; `class_weight="balanced"`. |
| 4. `Random Forest` | *Bagging* pohon | Menurunkan variansi pohon tunggal dan stabil pada campuran fitur numerik–OHE. | Tidak perlu *scaling*; `class_weight="balanced_subsample"`. |
| 5. `GaussianNB` | Probabilistik | Pembanding cepat berbasis teorema Bayes untuk menguji efek korelasi antar fitur. | Tidak wajib; *prior* empiris standar. |
| 6. `SVM LinearSVC` | Margin linier | Mencari *hyperplane* berdaya generalisasi tinggi pada ruang fitur OHE berdimensi sedang. | Wajib `StandardScaler`; `balanced` + kalibrasi *Platt*. |
| 7. `HistGradientBoosting` | *Gradient Boosting* | Cepat pada >80 ribu baris tabular heterogen, tahan *missing value*, presisi tinggi. | Tidak perlu *scaling*; `class_weight="balanced"`. |
| 8. `Soft-Voting Ensemble` | Gabungan (`HGB+RF+SVM`, `2:2:1`) | Memadukan kekuatan *boosting*, *bagging*, dan batas linier terkalibrasi agar stabil. | Mengikuti tiap *sub-pipeline*; *soft probability averaging*. |

Rancangan perbandingan ini merujuk pada literatur pemodelan tabular dan keselamatan jalan: `Random Forest` (Breiman, 2001), *histogram-based gradient boosting* (Ke et al., 2017; Dong et al., 2022), penanganan ketidakseimbangan kelas dengan pendekatan *ensemble* (Fiorentini & Losa, 2020), serta komparasi multi-algoritma untuk prediksi keparahan kecelakaan (Passarella et al., 2026). Khusus pada keluarga SVM, digunakan `LinearSVC` (kompleksitas `O(n)`) yang dibungkus `CalibratedClassifierCV` (*Platt scaling*) karena `SVC(kernel='rbf')` ber-kompleksitas `O(n²–n³)` terlalu lambat dijalankan pada 81.218 baris latih dengan *Stratified 5-Fold CV*, sekaligus memastikan keluaran tetap berupa probabilitas 3 kelas.

Model *Deep Learning* (MLP, CNN, atau RNN) sengaja tidak dipilih. Kajian empiris Grinsztajn et al. (NeurIPS 2022) menunjukkan bahwa algoritma berbasis pohon (*Gradient Boosting* dan *Random Forest*) secara konsisten mengungguli jaringan saraf pada data tabular heterogen berukuran ~100 ribu baris, lebih tahan terhadap fitur biner/kategorikal tak mulus, memiliki latensi inferensi CPU yang rendah tanpa GPU, dan lebih mudah dijelaskan secara lokal (XAI).

### 4.3 Hasil Komparasi 8 Model (`Stratified 5-Fold CV`)

*Tabel 7. Hasil Komparasi 8 Kandidat Model pada Stratified 5-Fold CV (27 Fitur Pra-Kejadian)*

| Model | Acc | Macro F1 | Macro F2 | Rec Fatal | PR-AUC KSI | ROC-AUC OvR | MCC | Latensi (ms/1k) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1. Dummy (Majority) | 0,7376 | 0,2830 | 0,3112 | 0,0000 | 0,2624 | 0,5000 | 0,0000 | 0,67 |
| 2. KNN (`K = 21`) | 0,7367 | 0,3401 | 0,3464 | 0,0000 | 0,3829 | 0,6249 | 0,1316 | 12,36 |
| 3. Decision Tree (`d = 14`) | 0,4994 | 0,3462 | 0,3545 | 0,3916 | 0,3486 | 0,5904 | 0,1001 | 0,84 |
| 4. Random Forest | 0,5852 | 0,3915 | 0,4094 | 0,5052 | 0,4014 | 0,6707 | 0,1589 | 4,13 |
| 5. Gaussian Naive Bayes | 0,0969 | 0,0966 | 0,0842 | 0,9725 | 0,2850 | 0,5643 | 0,0403 | 2,04 |
| 6. SVM `LinearSVC` (`C = 10,0`) | 0,7403 | 0,3205 | 0,3336 | 0,0000 | 0,4091 | 0,6988 | 0,1160 | 1,31 |
| 7. `HistGradientBoosting` | 0,5644 | 0,3852 | 0,4025 | 0,5284 | 0,4138 | 0,6835 | 0,1566 | 1,64 |
| **8. Soft-Voting Ensemble** | **0,6676** | **0,4094** | **0,4275** | **0,3941** | **0,4176** | **0,6928** | **0,1765** | **7,23** |

Analisis perbandingan per paradigma pada Tabel 7 dan Gambar 4 menunjukkan:
- **`DummyClassifier`** membuktikan bias metrik akurasi (`73,76%`), tetapi `Recall Fatal = 0%` dan `MCC = 0`.
- **`KNN`** mencatat latensi paling lambat (`12,36 ms/1k` baris) dan terbebani *curse of dimensionality* pasca-OHE sehingga `Recall Fatal` tetap `0%`.
- **`GaussianNB`** gagal terkalibrasi (`Acc 9,69%`, memprediksi hampir semua kasus sebagai `Fatal` dengan `RecF 97,25%`) karena melanggar asumsi independensi fitur — korelasi kuat ditemukan antara `speed_limit` vs `urban_or_rural_area` (`+0,67`) dan cuaca vs permukaan jalan (`+0,43`).
- **`Decision Tree` tunggal** rentan bervariansi tinggi (`ROC-AUC 0,5904`) dan kalah tajam dibanding `Random Forest` (`0,6707`) maupun `HistGradientBoosting` (`0,6835`).
- **`Calibrated LinearSVC`** unggul pada pemeringkatan linier (`ROC-AUC 0,6988`), namun keputusan `argmax` standarnya mengembalikan `Recall Fatal = 0%` karena kalibrasi *Platt* menekan probabilitas ke prevalensi asli 1,43%.
- **`Soft-Voting Ensemble (HGB + RF + SVM)`** meraih posisi pertama pada empat metrik inti sekaligus: **`Macro F2 = 0,4275`**, **`Macro F1 = 0,4094`**, **`PR-AUC KSI = 0,4176`**, dan **`MCC = 0,1765`**, dengan kesenjangan *Train* vs. *Validation* yang terkendali (Gambar 4 kanan).

![Gambar 4. Perbandingan Performa 8 Kandidat Model dan Pemeriksaan Overfitting (Train vs. Validation Macro F2)](output_grafik/03_komparasi_8_model_cv.png)

### 4.4 Validasi Hyperparameter Berbasis Kurva

Parameter kunci keempat model diuji secara sistematis pada *fold* validasi sebelum dimasukkan ke perbandingan akhir (Gambar 5):
- **`KNN`:** rentang nilai ganjil `K = 3` hingga `21` menghasilkan peningkatan *ROC-AUC* yang stabil dan mencapai puncak di **`K = 21`**.
- **`Decision Tree`:** kedalaman bebas (`max_depth = None`) memicu *overfitting* parah (*Train Macro F2* mencapai `1,00` sementara validasi stagnan di `~0,36`). Pembatasan **`max_depth = 14`** memangkas variansi tanpa menurunkan kemampuan generalisasi.
- **`LinearSVC`:** pengujian `C` dari `0,001` hingga `10,0` menunjukkan **`C = 10,0`** memberi nilai *ROC-AUC* validasi tertinggi.
- **`HistGradientBoosting`:** *grid search* memilih **`max_depth = 8`** dan **`learning_rate = 0,1`** sebagai keseimbangan kapasitas interaksi fitur non-linier dan stabilitas pembaruan bobot.

![Gambar 5. Kurva Eksperimen Tuning Hyperparameter untuk KNN, Decision Tree, LinearSVC, dan HistGradientBoosting](output_grafik/04_hyperparameter_tuning.png)

### 4.5 *Ablation Study* (4 Uji Pengaruh Komponen)

Empat pengujian terisolasi dilakukan untuk memverifikasi kontribusi setiap keputusan rekayasa fitur, penanganan ketidakseimbangan kelas, dan ukuran *ensemble* (Tabel 8 dan Gambar 6).

*Tabel 8. Ringkasan Empat Uji Ablation Study pada Fold Validasi*

| Jenis Uji | Konfigurasi | Macro F2 | ROC-AUC OvR | PR-AUC KSI | Rec Fatal |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **1. Tahap Fitur** | Baseline Tubes 1 (11 fitur) | 0,3561 | 0,6250 | 0,3520 | 0,5086 |
| | + Grup A Jalan & Kendaraan (23 fitur) | 0,3913 | 0,6709 | 0,4029 | 0,5444 |
| | + Spasial `lat/lon` & Kepadatan 1 km (26 fitur) | 0,4069 | 0,6861 | 0,4210 | 0,5229 |
| | + Hotspot DBSCAN (27 fitur model *deploy*) | 0,4052 | 0,6847 | 0,4191 | 0,5229 |
| | Pembanding TKP (*non-deploy*, 32 fitur) | 0,4279 | 0,7156 | 0,4488 | 0,5444 |
| | Pembanding TKP + Korban (*leakage*, 33 fitur) | 0,4370 | 0,7282 | 0,4666 | 0,5230 |
| **2. Top-K Fitur** | Top 5 fitur | 0,3398 | 0,6266 | 0,3928 | – |
| | Top 8 fitur | 0,3755 | 0,6543 | 0,4012 | – |
| | Top 12 fitur | 0,3947 | 0,6716 | 0,4049 | – |
| | Top 16 fitur | 0,3968 | 0,6786 | 0,4112 | – |
| | Top 20 fitur | 0,4030 | 0,6836 | 0,4144 | – |
| | **Semua 27 fitur** | **0,4082** | **0,6868** | **0,4156** | – |
| **3. *Imbalance*** | Default (tanpa bobot) | 0,3507 | 0,7113 | 0,4289 | 0,0086 |
| | `SMOTE` 1:1:1 (*train fold* saja) | 0,3610 | 0,7045 | 0,4204 | 0,0172 |
| | `class_weight="balanced"` | 0,4082 | 0,6868 | 0,4156 | 0,5302 |
| | **Balanced + Threshold (0,7; 1,0)** | **0,4271** | **0,6792** | **0,4206** | **0,3820** |
| **4. *Ensemble*** | 1 model: `HGB` | 0,4082 | 0,6868 | 0,4156 | 0,5302 |
| | 2 model: `HGB + RF` | 0,4148 | 0,6857 | 0,4144 | 0,5302 |
| | **3 model: `HGB + RF + SVM`** | **0,4309** | **0,6960** | **0,4179** | **0,3966** |
| | 4 model: `HGB + RF + SVM + DT` | 0,4371 | 0,6902 | 0,4148 | 0,4138 |

Justifikasi dari keempat eksperimen tersebut:
1. **Tahap fitur:** penambahan Grup A dan koordinat/kepadatan menaikkan *ROC-AUC* dari `0,6250` menjadi `0,6861` (`+0,0611`) dan *PR-AUC KSI* dari `0,3520` menjadi `0,4210` (`+0,0690`). Penambahan `is_hotspot_dbscan` bernilai nyaris netral (`−0,0014` AUC) karena sebagian sinyalnya sudah tertangkap oleh `local_crash_density_1km`, namun dipertahankan untuk konsistensi arsitektur dua tahap (*clustering* → klasifikasi). Lompatan ke konfigurasi *non-deploy* 33 fitur (`AUC 0,7282`) memetakan secara jujur batas informasi pra-kejadian vs. pasca-kejadian.
2. **Seleksi Top-K:** performa meningkat monoton dari Top 5 (`AUC 0,6266`) hingga seluruh **27 fitur** (`0,6868`), menandakan tidak ada fitur mubazir dominan yang perlu dipangkas.
3. **Penanganan *imbalance*:** **`SMOTE` 1:1:1 gagal mengangkat deteksi `Fatal` (`Recall Fatal = 1,72%`)** karena interpolasi linier sintetis (Chawla et al., 2002) pada fitur biner dan OHE menciptakan nilai pecahan tak realistis antar kategori, sementara struktur pohon tetap didominasi kelas mayoritas. Pembobotan kerugian `class_weight="balanced"` ditambah penyesuaian *threshold* jauh lebih efektif (`Macro F2 0,4271`, `Rec Fatal 38,2%`) tanpa menghasilkan data fiktif.
4. **Ukuran *ensemble*:** tiga paradigma (`HGB + RF + SVM`) mencetak puncak **`ROC-AUC` (`0,6960`)** dan **`PR-AUC KSI` (`0,4179`)**. Penambahan model ke-4 (`Decision Tree`) sedikit menaikkan `Macro F2` (`0,4371`) namun menurunkan `ROC-AUC` (`0,6902`) dan `PR-AUC` (`0,4148`) akibat variansi pohon tunggal, sehingga tiga model dipilih sebagai titik optimal.

![Gambar 6. Visualisasi Empat Uji Ablation Study (Tahapan Fitur, Top-K, Imbalanced Class, dan Ukuran Ensemble)](output_grafik/05_ablation_study.png)

---

## 5. Evaluasi Akhir (*Hold-Out Test Set*), Kalibrasi Probabilitas, dan Validasi *Ground Truth*

### 5.1 Hasil *Hold-Out Test Set* (`20.305` Baris), *Classification Report*, dan Analisis *Confusion Matrix*

Arsitektur terpilih **`Soft-Voting Ensemble (HGB + RF + SVM, bobot 2 : 2 : 1)`** dilatih ulang pada seluruh **81.218 baris** *Train Set*. Kedua tahap pasca-pelatihan — kalibrasi probabilitas (`LogisticRegression` multinomial pada log-probabilitas) dan pencarian *threshold multiplier* **`[15,0; 2,2; 1,0]`** — ditetapkan **100% dari prediksi *Out-of-Fold* 5-Fold CV** tanpa menyentuh *Test Set*. Evaluasi akhir kemudian dijalankan satu kali pada **20.305 baris** *Hold-Out Test Set* (Tabel 9 dan Tabel 10).

*Tabel 9. Perbandingan Model Default vs. Model Terbaik Terpilih pada Hold-Out Test Set (20.305 Baris)*

| Skenario | Acc | Macro F1 | Macro F2 | Rec Fatal | Rec Serious | PR-AUC KSI | ROC-AUC OvR | MCC |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `HistGB` Default (tanpa bobot) | 0,7448 | 0,3557 | 0,3575 | 0,0206 (6/291) | 0,1064 | 0,4420 | 0,7192 | 0,1648 |
| Soft-Voting (Raw Balanced) | 0,6672 | 0,4079 | 0,4256 | 0,4055 | 0,2513 | 0,4225 | 0,6997 | 0,1766 |
| Soft-Voting (Kalibrasi, argmax) | 0,7439 | 0,3366 | 0,3447 | 0,0000 | 0,0933 | 0,4346 | 0,7186 | 0,1519 |
| **Soft-Voting (Kalibrasi + Threshold OOF)** | **0,6784** | **0,4237** | **0,4384** | **0,2818 (82/291)** | **0,3126** | **0,4346** | **0,7186** | **0,1894** |

*Tabel 10. Classification Report Per Kelas Model Terbaik pada Hold-Out Test Set (20.305 Baris)*

| Kelas | Precision | Recall | F1-Score | ROC-AUC OvR | PR-AUC | Support |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Fatal** | 0,0757 | 0,2818 | 0,1194 | 0,816 | 0,082 | 291 |
| **Serious** | 0,3988 | 0,3126 | 0,3505 | 0,664 | 0,394 | 5.038 |
| **Slight** | 0,7934 | 0,8092 | 0,8012 | 0,676 | 0,848 | 14.976 |
| **Macro Avg** | **0,4227** | **0,4679** | **0,4237** | **0,7186** | **0,4413** | **20.305** |

Sorotan utama dari *Confusion Matrix* 3×3 (Gambar 7):
- Dari **291 kecelakaan `Fatal` aktual**, model terpilih menandai **82 kasus (28,2%)** tepat sebagai `Fatal` dan **97 kasus (33,3%)** sebagai `Serious`. Secara total, **179 dari 291 kecelakaan fatal (61,5%)** berhasil tertangkap masuk zona peringatan KSI — hampir **3× lipat** lebih baik dibanding `HistGB Default` yang hanya menangkap **68/291 (23,4%; hanya 6 `Fatal` dan 62 `Serious`)**.
- Presisi kelas `Fatal` bernilai **`7,57%`** (~5,3× lebih tinggi dari prevalensi acak 1,43%). Nilai ini merupakan *trade-off* wajar pada sistem peringatan dini berbasis *Macro F2* yang sengaja menghindari *false negative* pada kasus kematian.
- **Uji stabilitas 5 *seed* (`42–46`, arsitektur `Soft-Voting` identik):** menghasilkan `Macro F2 = 0,4417 ± 0,0024`, `ROC-AUC OvR = 0,7183 ± 0,0005`, dan `Recall Fatal = 0,2935 ± 0,0093`, membuktikan kinerja bersifat stabil dan bukan kebetulan pembagian acak.

![Gambar 7. Confusion Matrix 3×3 pada Test Set: HistGB Default vs. Soft-Voting Ensemble Terkalibrasi + Threshold OOF](output_grafik/06_confusion_matrix_final.png)

![Gambar 8. Kurva ROC One-vs-Rest dan Precision-Recall 3 Kelas pada Hold-Out Test Set](output_grafik/07_roc_pr_curves_final.png)

Gambar 9 memperlihatkan **10 fitur paling berpengaruh** (*Permutation Feature Importance* berdasarkan penurunan `ROC-AUC OvR` di *Test Set*): `ada_motor` (`0,0295`), `ada_supir_tidak_diketahui` (`0,0165`), `latitude` (`0,0116`), `local_crash_density_1km` (`0,0101`), `ada_mobil` (`0,0090`), `ada_sepeda` (`0,0077`), `avg_driver_age` (`0,0075`), `ada_supir_wanita` (`0,0072`), `road_type` (`0,0053`), dan `hour` (`0,0050`). Urutan ini konsisten secara domain: jenis kendaraan rentan (motor/sepeda), indikasi tabrak lari/kendaraan parkir, lokasi/kepadatan historis, serta usia dan jenis jalan mendominasi penentuan keparahan.

![Gambar 9. Top 15 Permutation Feature Importance Model Terbaik pada Test Set 2025](output_grafik/08_feature_importance_final.png)

### 5.2 Kalibrasi Probabilitas OOF dan Validasi *Ground Truth*

Penggunaan `class_weight="balanced"` mendongkrak skala probabilitas mentah jauh di atas kenyataan: rata-rata `P(Fatal)` melambung menjadi **16,65%** (~12× prevalensi asli 1,43%) dan `P(KSI)` menjadi **50,93%** (~2× asli 26,24%). Jika langsung ditampilkan di aplikasi web, pengguna di pusat kota London siang hari akan menerima peringatan berlebihan.

Kalibrasi pasca-pelatihan menggunakan `LogisticRegression` multinomial atas `log(proba)` yang di-*fit* ketat pada prediksi *Out-of-Fold* 5-Fold CV memulihkan distribusi ke skala nyata: rata-rata **`P(Fatal) = 1,47%`** (aktual **1,43%**), **`P(KSI) = 26,17%`** (aktual **26,24%**), serta memangkas **`Brier Score (KSI)` sebesar 26%** dari `0,2411` menjadi **`0,1777`**. Pada aplikasi web, kedua keluaran dipisahkan perannya secara tegas: **probabilitas terkalibrasi** menyajikan estimasi peluang risiko riil, sedangkan ***threshold multiplier* `[15,0; 2,2; 1,0]`** hanya menjaga sensitivitas label peringatan kelas (`Macro F2`). Ambang 4 level risiko ditentukan di sekitar rata-rata KSI nasional UK (**26,24%**): `<22%` (`RENDAH`, di bawah rata-rata), `22–32%` (`SEDANG`, sekitar rata-rata), `32–45%` (`TINGGI`, di atas rata-rata), dan `≥45%` (`SANGAT TINGGI`, ekstrem), dilengkapi indikator **persentil risiko UK** (*"Lebih aman dari X% lokasi UK"*) pada kartu risiko.

*Tabel 11. Validasi Ground Truth: Prediksi Model vs. Kenyataan Aktual UK 2025 pada 4 Level Risiko (Test Set 20.305 Baris)*

| Level Risiko Aplikasi | Jumlah Kasus Uji | Prediksi KSI | Aktual KSI 2025 | Prediksi Fatal | Aktual Fatal 2025 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **1. RENDAH** (`<22%`, `Slight`) | 8.699 | 16,06% | **15,67%** | 0,41% | **0,36%** |
| **2. SEDANG** (`22–32%`) | 6.368 | 26,37% | **27,07%** | 1,13% | **1,15%** |
| **3. TINGGI** (`32–45%` / `Serious`) | 3.000 | 37,02% | **37,30%** | 1,93% | **1,87%** |
| **4. SANGAT TINGGI** (`≥45%` / `Fatal`) | 2.238 | 50,32% | **50,18%** | 5,95% | **5,85%** |

Selisih antara rata-rata prediksi dan kejadian aktual berada di bawah **0,7% poin** pada seluruh empat level risiko, dengan tingkat kematian aktual pada kategori `SANGAT TINGGI` (**5,85%**) **16× lebih tinggi** dibandingkan kategori `RENDAH` (**0,36%**).

![Gambar 10. Audit Kalibrasi Probabilitas Sebelum vs. Sesudah dan Validasi Ground Truth pada 4 Level Risiko UK 2025](output_grafik/09_kalibrasi_ground_truth.png)

---

## 6. *Deployment* Aplikasi Web *RoadGuard UK*, Validasi Skenario Nyata, dan Batasan Ilmiah

### 6.1 Arsitektur Artefak dan Integrasi Layanan *Real-Time*

Model terbaik beserta `calibrator` OOF dan indeks spasial diekspor ke tiga berkas portabel di dalam folder `model_terbaik/` (Tabel 12). Seluruh proses inferensi berjalan pada CPU tanpa ketergantungan GPU dengan latensi **~40–50 ms per klik**.

*Tabel 12. Spesifikasi Artefak Model dan Integrasi Layanan Aplikasi RoadGuard UK*

| Komponen | Spesifikasi / Ukuran | Fungsi & Mekanisme *Fallback* |
| :--- | :---: | :--- |
| `roadguard_best_model.joblib` | 7,24 MB | Satu *pipeline* `Soft-Voting` (`HGB + RF + SVM`) + `calibrator` OOF + metadata fitur (inferensi ~40–50 ms). |
| `spatial_index.joblib` | 1,25 MB | Indeks `BallTree` (*Haversine*) untuk kepadatan insiden 1 km, profil jalan terdekat (`k = 1`), dan jarak ke 68 *core hotspot* DBSCAN. |
| `test_sample_2025.csv` | 0,05 MB | 500 baris sampel *Test Set* untuk demonstrasi prediksi *batch* CSV dan inspeksi kasus tunggal. |
| **Open-Meteo API** | REST JSON *real-time* | Mengambil suhu, kecepatan angin, cuaca, dan status siang/gelap berdasarkan zona waktu `Europe/London`; otomatis *fallback* ke mode *offline* jika jaringan terputus. |
| **OSRM API** (`nearest` & `route`) | REST JSON (~0,3 dtk *nearest*) | *Snap* nama jalan asli pada `Cek Lokasi` dan pemindaian jalur jalan asli (`1–10` segmen bernomor) pada `Cek Rute`; otomatis *fallback* ke garis lurus saat *offline*. |
| **Pengaman Geografis Peta** | Batas daratan GB (`max_bounds=True`) | Peta terkunci pada Britania Raya (`min_zoom = 6`); klik di luar cakupan (>10 km dari daratan GB) menonaktifkan prediksi dan menyediakan tombol kembali ke jalan UK terdekat. |

### 6.2 Fungsionalitas 4 Halaman Aplikasi Web dan Hasil Pengujian

Antarmuka web dibangun menggunakan **Streamlit** bertema bersih (*Light Mode* bergaya Google Maps, tanpa elemen dekoratif berlebihan) dengan empat halaman pada panel samping:

1. **Cek Lokasi:** peta interaktif Britania Raya terkunci, pengaman klik luar UK (>10 km), *snap* nama jalan via OSRM, cuaca dan pencahayaan *real-time* via Open-Meteo, kartu risiko KSI beserta proporsi 3 kelas, tab *Faktor Penyebab* (XAI lokal), dan tab *Simulasi What-If* (pengaruh perubahan batas kecepatan, pencahayaan, dan kendaraan).
2. **Cek Rute:** pemindaian 5 rute populer dan mode **pilih 2 titik bebas di peta UK**, menampilkan jalur dengan marker bernomor `1–10` berwarna tingkat risiko, profil pengemudi tersinkron (usia, gender, kapasitas mesin `step = 50`), serta inspeksi *Risk Card* dan XAI pada setiap segmen.
3. **Peta Zona Rawan:** visualisasi 68 *hotspot* KSI `DBSCAN` dengan filter keparahan dan jenis kendaraan, tabel Top 10 zona terpadat, serta grafik evaluasi *clustering*.
4. **Data & Audit Model:** unggah/prediksi *batch* CSV (500 baris sampel uji), inspeksi kasus uji satu per satu, tabel komparasi 8 model, dan 6 grafik evaluasi pemodelan.

Penjelasan **XAI lokal (`Faktor Penyebab`)** pada `Cek Lokasi` dan `Cek Rute` menggunakan metode ***grouped feature perturbation*** (`explain_local_ksi`): nilai pada setiap **10 grup fitur domain** (batas kecepatan, pencahayaan, cuaca & permukaan, area, tipe & kelas jalan, simpang & penyeberangan, jenis kendaraan, profil pengemudi, lokasi & kepadatan, serta waktu) diganti sementara ke nilai *baseline* rata-rata/modus UK, lalu dihitung selisih probabilitas KSI terkalibrasinya (`ΔKSI` dalam `%` poin). Pendekatan ini dipilih agar penjelasan faktor risiko dapat disajikan secara *real-time* (`<50 ms`) pada aplikasi web tanpa beban komputasi SHAP berat.

Pengujian langsung pada peramban Google Chrome mengonfirmasi seluruh halaman berjalan bebas galat (**0 *JavaScript error***, **0 HTTP 4xx/5xx**). Tabel 13 membuktikan konsistensi keluaran aplikasi web terhadap rata-rata aktual CSV STATS19 2025 pada tiga skenario ekstrem yang berbeda.

*Tabel 13. Validasi Konsistensi Prediksi Aplikasi Web vs. Kenyataan CSV STATS19 2025*

| Skenario Uji Dunia Nyata | Sampel CSV 2025 | Kenyataan CSV (KSI / Fatal) | Prediksi Aplikasi Web (KSI / Fatal) | Label Risiko |
| :--- | :---: | :---: | :---: | :---: |
| London (<10 km), Mobil, 20–30 mph, Siang | 3.506 | 16,7% / 0,3% | **13,0% / 0,2%** | `RENDAH` |
| Pedesaan 60 mph, Malam Gelap, Mobil | 2.448 | 37,2% / 4,7% | **36,4% / 3,8%** | `TINGGI` |
| Pedesaan 60 mph, Sepeda Motor | 2.251 | 58,6% / 6,4% | **65,3% / 6,7%** | `SANGAT TINGGI` |

Kode sumber dan *notebook* Google Colab dapat diakses melalui:
- **GitHub:** https://github.com/Garnie104/Data_Sains_2026
- **Google Colab:** https://colab.research.google.com/github/Garnie104/Data_Sains_2026/blob/main/Tugas/Tugas%20Besar/Tubes%202/Tugas_Besar_2_Modeling_ML.ipynb

![Gambar 11. Tampilan Halaman Cek Lokasi (London — Trafalgar Square / Charing Cross)](output_grafik/ss_app_01_cek_lokasi.png)

![Gambar 12. Tampilan Halaman Cek Rute (London menuju Brighton dengan 10 Marker Segmen Bernomor)](output_grafik/ss_app_02_cek_rute.png)

![Gambar 13. Tampilan Halaman Peta Zona Rawan (68 Klaster Hotspot KSI DBSCAN)](output_grafik/ss_app_03_zona_rawan.png)

![Gambar 14. Tampilan Halaman Data & Audit Model beserta Hasil Prediksi Batch 500 Baris](output_grafik/ss_app_04_audit_model.png)

### 6.3 Batasan Ilmiah

1. ***Conditional Severity*:** dataset STATS19 hanya mencakup insiden berujung cedera, sehingga skor menggambarkan keparahan bersyarat *jika* kecelakaan terjadi, bukan frekuensi absolut terjadinya tabrakan per kilometer tempuh.
2. **Estimasi profil jalan otomatis (`BallTree k = 1`):** sangat konsisten di kawasan perkotaan padat, namun pada pertemuan jalan tol dan jalan desa berpenghalang dapat mengambil batas kecepatan lajur di sebelahnya. Aplikasi menyediakan kontrol ubah manual agar pengguna dapat menyesuaikan kondisi aktual.
3. **Batas informasi pra-berkendara (`ROC-AUC = 0,7186`):** model akurat memeringkat dan mengkalibrasi risiko kelompok, namun tidak dapat mengamati faktor sesaat sebelum benturan (pemakaian sabuk pengaman/helm, kecepatan aktual kendaraan, atau sudut tumbukan) yang menentukan hasil individu.

---

## 7. Kesimpulan

1. **Jembatan Tubes 1 ke Tubes 2 dan Pembersihan Bebas *Leakage*:** pembacaan ulang 3 CSV mentah menambahkan 12 fitur Grup A (kendaraan, pengemudi, infrastruktur) dan 4 fitur spasial/hotspot pada `101.523` baris valid spasial (`2` baris tanpa koordinat dihapus; `22.011` kejadian `sex_of_driver` `-1`/kode `3` dipertahankan via flag biner `ada_supir_tidak_diketahui` untuk mencegah *train–serving skew*). Seluruh *pre-processing* dijalankan ketat di dalam *train fold* pasca-split `80:20` (`81.218 / 20.305`).
2. **Pengelompokan Zona Rawan (`DBSCAN` vs. `K-Means`):** `DBSCAN` (*Haversine*, `eps = 2,5 km`, `min_samples = 25`) mengungguli `K-Means` (`K = 4`, *Silhouette* `0,5258`) dengan memetakan **68 zona hotspot KSI** (`noise 61,59%`, *Silhouette non-noise* **`0,5735`**) yang dipimpin London Pusat (2.963 KSI), Birmingham (433), dan Manchester (344).
3. **Pemodelan, Tuning, dan *Ablation Study*:** penambahan fitur baru menaikkan `ROC-AUC OvR` validasi dari `0,6250` menjadi `0,6861` (`+0,061`). Dari 8 kandidat di `Stratified 5-Fold CV`, **`Soft-Voting Ensemble (HGB + RF + SVM, 2 : 2 : 1)`** unggul pada `Macro F2` (`0,4275`), `Macro F1` (`0,4094`), `PR-AUC KSI` (`0,4176`), dan `MCC` (`0,1765`). Pembobotan `balanced` + *threshold* OOF terbukti jauh lebih efektif dibanding `SMOTE 1:1:1` pada ruang fitur biner/OHE.
4. **Evaluasi Akhir, Kalibrasi, dan *Deployment*:** pada *Hold-Out Test Set* (`20.305` baris), model terkalibrasi + *threshold* OOF `[15,0; 2,2; 1,0]` mencapai **`Macro F2 = 0,4384`**, **`ROC-AUC OvR = 0,7186`** (`Fatal AUC = 0,816`), dan **`179/291` (61,5%)** kasus `Fatal` tertangkap masuk zona peringatan KSI (`82` tepat `Fatal` + `97` `Serious`), stabil pada 5 *seed* (`0,4417 ± 0,0024`). Kalibrasi memangkas `Brier Score` KSI sebesar **26%** (`0,2411 → 0,1777`) dengan selisih prediksi vs. kenyataan `< 0,7%` poin di semua 4 level risiko. Satu *pipeline* (`7,24 MB`) telah di-*deploy* pada aplikasi web **RoadGuard UK** (4 halaman, live Open-Meteo & OSRM, mode *offline*, dan pengaman batas UK) dengan hasil uji Chrome bebas galat.

---

## Referensi

1. Breiman, L. (2001). Random forests. *Machine Learning*, 45(1), 5–32. https://doi.org/10.1023/A:1010933404324
2. Chawla, N. V., Bowyer, K. W., Hall, L. O., & Kegelmeyer, W. P. (2002). SMOTE: Synthetic minority over-sampling technique. *Journal of Artificial Intelligence Research*, 16, 321–357. https://doi.org/10.1613/jair.953
3. Department for Transport (DfT). (2025). *Road Safety Open Dataset (STATS19) 2025: Collision, Vehicle, Casualty, and Data Guide*. United Kingdom. https://www.gov.uk/government/collections/road-accidents-and-safety-statistics
4. Dong, S., Khattak, A., Ullah, I., Zhou, J., & Hussain, A. (2022). Predicting and analyzing road traffic injury severity using boosting-based ensemble learning models with SHAPley additive exPlanations. *International Journal of Environmental Research and Public Health*, 19(5), 2925. https://doi.org/10.3390/ijerph19052925
5. Fiorentini, N., & Losa, M. (2020). Handling imbalanced data in road crash severity prediction by machine learning algorithms. *Infrastructures*, 5(7), 61. https://doi.org/10.3390/infrastructures5070061
6. Grinsztajn, L., Oyallon, E., & Varoquaux, G. (2022). Why do tree-based models still outperform deep learning on typical tabular data? *Advances in Neural Information Processing Systems (NeurIPS 2022)*, 35, 507–520. https://doi.org/10.52202/068431-0037
7. Gupta, U., Varun, M. K., & Srinivasa, G. (2022). A comprehensive study of road traffic accidents: Hotspot analysis and severity prediction using machine learning. *2022 IEEE Bombay Section Signature Conference (IBSSC)*, 1–6. https://doi.org/10.1109/IBSSC56953.2022.10037449
8. Jain, R., & Bhat, A. (2022). Determining statistically significant road accident spatial hotspots using machine learning approaches. *2022 4th International Conference on Advances in Computing, Communication Control and Networking (ICAC3N)*. https://doi.org/10.1109/icac3n56670.2022.10074260
9. Ke, G., Meng, Q., Finley, T., Wang, T., Chen, W., Ma, W., Ye, Q., & Liu, T.-Y. (2017). LightGBM: A highly efficient gradient boosting decision tree. *Advances in Neural Information Processing Systems (NeurIPS 2017)*, 30, 3146–3154.
10. Passarella, R., Isbatudinia, I., Marieska, M. D., Kurniawan, D., Rahmat, R. F., & Veny, H. (2026). Evaluation and comparison of classification models for predicting crash severity. *Periodica Polytechnica Transportation Engineering*. https://doi.org/10.3311/PPtr.41673
11. Saito, T., & Rehmsmeier, M. (2015). The precision-recall plot is more informative than the ROC plot when evaluating binary classifiers on imbalanced datasets. *PLOS ONE*, 10(3), e0118432. https://doi.org/10.1371/journal.pone.0118432
