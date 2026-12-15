# Transkrip Presentasi Tugas Besar Data Sains (Tubes 1)
**Judul:** Analisis Data Kecelakaan Lalu Lintas UK 2025 *(Struktur Data, EDA, dan Data Pre-processing)*  
**Acuan PPT:** 22 Slide Canva ([Link PPT](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Tugas/Tugas%20Besar/Hasil%20jadi/Link%20PPT.md)) & [Laporan Ringkas](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Tugas/Tugas%20Besar/Hasil%20jadi/Laporan_Ringkas_Tugas_Besar_Data_Sains.md)  
**Estimasi Total Durasi:** ~12–15 menit *(sebelum sesi tanya-jawab)*

---

## 1. Pembagian Pembicara & Alur Presentasi

> Pembagian nama di bawah adalah rekomendasi yang seimbang (~4–5 menit per orang), dan boleh ditukar sesuai kesepakatan tim.

| Sesi | Pembicara (Rekomendasi) | Cakupan Slide | Fokus Materi | Estimasi Waktu |
| :---: | :--- | :--- | :--- | :---: |
| **Sesi 1** | **Maheswara Ariq Athallah** (`101032300050`) | **Slide 1 – 7** | Pembukaan, Dataset & Struktur Data, Seleksi Fitur 3 Tabel, Hasil Merge `101.525 × 16`, & Kode Tahap Awal | ~4–5 menit |
| **Sesi 2** | **Muhammad Al Qarnie** (`101032330043`) | **Slide 8 – 15** | EDA Keparahan & Hari, Tren Jam & Area, Deteksi Outlier IQR, Korelasi 11 Fitur, & Kode EDA | ~4–5 menit |
| **Sesi 3** | **Daffa Hermansyah** (`101032330090`) | **Slide 16 – 22** | Cleaning, Validasi, Imputasi Median/Modus, One-Hot Encoding `16 → 39`, Kode Pre-processing, Kesimpulan & Penutup | ~4–5 menit |

### Tips Penting Saat Membawakan Slide "Implementasi Kode"
1. **Jangan membacakan sintaks kode huruf per huruf** (misal jangan mengeja `pd dot read underscore csv kurung buka...`).
2. Gunakan pola 3 langkah singkat:
   - **Tujuannya apa** *(contoh: "Di Cell 16 ini kami merata-ratakan tabel Vehicle per kejadian...")*
   - **Fungsi utamanya apa** *(contoh: "...memakai `groupby` dan `left join`...")*
   - **Tunjuk bukti output di layar** *(contoh: "...dan ini hasilnya terbukti `101.525 × 16` kolom dengan `0` duplikat.")*

---

## 2. Naskah Lengkap Per Slide (Slide 1 – Slide 22)

---

### SESI 1: Pembukaan, Struktur Data, Seleksi Fitur, & Penggabungan (Slide 1–7)

---

### Slide 1 — Cover: Analisis Data Kecelakaan Lalu Lintas UK 2025
**Pembicara:** Maheswara | **Durasi:** ~25 detik | **Fokus:** Salam pembuka, perkenalan tim, dan ruang lingkup Tubes 1

> "Selamat pagi/siang Pak Surya dan teman-teman semua. Kami dari kelompok dengan anggota **Maheswara Ariq Athallah**, **Muhammad Al Qarnie**, dan **Daffa Hermansyah** dari **S1 Teknik Komputer, Fakultas Teknik Elektro, Telkom University**.  
> Pada kesempatan ini, kami akan mempresentasikan Tugas Besar Data Sains tahap pertama dengan topik **Analisis Data Kecelakaan Lalu Lintas UK tahun 2025**. Sesuai arahan ruang lingkup Tubes 1, pembahasan kami berfokus penuh pada tiga hal: **Struktur Data**, **Exploratory Data Analysis (EDA)**, dan **Data Pre-processing** hingga dataset siap digunakan untuk pemodelan Machine Learning pada UAS nanti."

- **Yang ditunjuk di layar:** Judul besar *UK 2025*, daftar tiga nama dan NIM di kiri bawah.
- **Transisi:** "Kita langsung masuk ke pengenalan dataset yang kami gunakan."

---

### Slide 2 — Dataset UK Road Safety 2025 (Struktur & Relasi Tabel)
**Pembicara:** Maheswara | **Durasi:** ~60 detik | **Fokus:** Sumber dataset, relasi 3 tabel via `collision_index`, contoh 1 kasus nyata, dan sifat data

> "Dataset yang kami gunakan adalah **UK Road Safety Statistics (STATS19) tahun 2025** yang bersumber resmi dari **UK Department for Transport** (`gov.uk`). Dataset ini memiliki **3 tabel utama** yang saling terhubung melalui satu kunci penghubung yang sama, yaitu **`collision_index`**, ditambah satu file kamus kode resmi **`Data Guide .xlsx`**.  
>
> Ketiga tabel tersebut adalah:
> 1. **`Collision`** (**101.525 baris × 44 kolom**), di mana 1 baris mewakili 1 kejadian kecelakaan.
> 2. **`Vehicle`** (**183.948 baris × 32 kolom**), berisi profil kendaraan dan pengemudi yang terlibat.
> 3. **`Casualty`** (**127.883 baris × 23 kolom**), berisi rincian setiap individu korban.
>
> Di slide ini kami tampilkan satu contoh kasus nyata dari baris awal dataset, yaitu kejadian **`202517H102225`** tanggal **5 Maret 2025** pukul **12:50**. Di tabel *Collision*, kasus ini tercatat sebagai **1 baris** kecelakaan tingkat *Serious* (`kode 2`) dengan **3 kendaraan** dan **3 korban** pada batas kecepatan `40 mph`. Saat dilihat di tabel *Vehicle*, ID yang sama pecah menjadi **3 baris kendaraan**, lengkap dengan usia pengemudi `80`, `75`, dan **`-1`** pada kendaraan ketiga—nah, nilai **`-1`** inilah kode standar dataset untuk data yang kosong atau tidak tercatat. Di tabel *Casualty*, kejadian ini juga tercatat sebagai **3 baris korban**.  
>
> Dari sisi tipe datanya, dataset ini berbentuk **tabel (tabular)** sehingga teknik pengolahan citra seperti *Image Segmentation* tidak diterapkan. Selain itu, dataset ini termasuk kategori ***Supervised*** karena sudah memiliki variabel label target **`collision_severity`** yang terbagi menjadi tiga kelas: *Fatal*, *Serious*, dan *Slight*."

- **Yang ditunjuk di layar:** Tiga kartu tabel (*Collision*, *Vehicle*, *Casualty*) beserta panah relasi ID `202517H102225`, sorotan merah `-1` di tabel *Vehicle*, dan kotak catatan biru di bagian bawah.
- **Transisi:** "Untuk membuktikan isi mentahnya, berikut kami tampilkan cuplikan baris asli dari ketiga file CSV tersebut."

---

### Slide 3 — Dataset UK Road Safety 2025 (Cuplikan Baris 1–3 CSV Asli)
**Pembicara:** Maheswara | **Durasi:** ~35 detik | **Fokus:** Bukti tampilan baris mentah CSV 1–3, kode angka mentah, dan contoh `-1`

> "Ini adalah cuplikan langsung **baris data ke-1 sampai ke-3** (baris ke-2 sampai ke-4 pada file CSV asli) dari ketiga file tahun 2025:
> - Pada tabel **Collision** atas, seluruh kategori seperti keparahan, tipe jalan, dan cuaca masih disimpan dalam bentuk **kode angka mentah** sesuai *Data Guide*.
> - Pada tabel **Vehicle** tengah, terlihat di kolom paling kanan **`age_of_vehicle`** ketiganya bernilai **`-1`** yang menandakan data kosong—dan nanti terbukti kolom ini memang `100%` kosong di data 2025.
> - Pada tabel **Casualty** bawah, tersimpan rincian peran dan usia masing-masing individu korban."

- **Yang ditunjuk di layar:** Header merah/biru ketiga tabel dan sorotan merah muda bernilai `-1` di kolom `age_of_vehicle`.
- **Transisi:** "Bagaimana kami memuat dan memverifikasi integritas ketiga tabel ini di Google Colab? Berikut implementasi kodenya."

---

### Slide 4 — Implementasi Kode: Struktur Data (Cell 4 & Cell 6)
**Pembicara:** Maheswara | **Durasi:** ~40 detik | **Fokus:** Bukti pemuatan CSV penuh dan validasi irisan 101.525 kunci

> "Di **Cell 4** notebook `Tugas_Besar_Data_Sains.ipynb`, kami memuat ketiga file CSV dengan parameter `low_memory=False` agar pembacaan tipe data oleh pandas tidak terpotong. Hasil output-nya langsung mengonfirmasi ukuran asli masing-masing tabel: `101.525 × 44`, `183.948 × 32`, dan `127.883 × 23`.  
>
> Lalu di **Cell 6**, kami memeriksa komposisi tipe data (`.dtypes`) sekaligus menguji **irisan `set` pada kunci `collision_index`** antar ketiga tabel. Bisa dilihat pada output konsol di bawahnya, kecocokannya adalah **`101.525` dari `101.525` kejadian (`100%` cocok sempurna)** antara *Collision vs Vehicle* maupun *Collision vs Casualty*. Jadi integritas relasinya valid tanpa ada ID yang yatim."

- **Yang ditunjuk di layar:** Tabel output Cell 4 (`101525, 183948, 127883`) dan 2 baris output terakhir Cell 6 (`101,525 dari 101,525 kejadian`).
- **Transisi:** "Setelah struktur ketiga tabel terbukti valid, total ada **99 kolom** jika ketiganya dijumlahkan. Berikut cara kami menyaring fitur dari masing-masing dataset secara terpisah."

---

### Slide 5 — Seleksi Fitur di Masing-Masing Dataset
**Pembicara:** Maheswara | **Durasi:** ~75 detik | **Fokus:** Tujuan seleksi (`1 baris = 1 kejadian`) dan alasan detail kolom dipilih vs dibuang per tabel

> "Tujuan utama tahap seleksi ini adalah **menyiapkan dataset bersih berlevel kejadian (`1 baris = 1 kecelakaan`)** untuk analisis faktor risiko dan klasifikasi **`collision_severity`**, yang bebas dari kode `-1` maupun *target leakage*. Mari kita lihat perlakuannya per tabel:
>
> 1. **Pertama, tabel `Collision` (`44` kolom):** Kami memilih **13 kolom inti** (plus kolom turunan `month` dari `date`) yang mencakup kunci & waktu (`collision_index`, `date`, `day_of_week`, `hour`), target & skala kejadian (`collision_severity`, `number_of_vehicles`, `number_of_casualties`), jalan & lokasi (`road_type`, `speed_limit`, `urban_or_rural_area`), serta lingkungan (`light_conditions`, `weather_conditions`, `road_surface_conditions`).  
>    Sementara **31 kolom lainnya dibuang** karena tiga alasan kuat: pertama, kosong parah bernilai `-1` seperti `local_authority_district` (**100%** `-1`), `special_conditions_at_site` (**86,54%** `-1`), dan kolom lama `*_historic`; kedua, **mencegah *target leakage* (bocoran jawaban)** seperti `enhanced_severity_collision` (**13,47%** `-1`) dan `collision_adjusted_severity_*`; ketiga, bernilai seragam/terlalu spesifik wilayah UK seperti `collision_year` (semua 2025), koordinat, dan ribuan kode wilayah `lsoa`.
>
> 2. **Kedua, tabel `Vehicle` (`32` kolom):** Kami hanya mengambil **2 fitur numerik murni**, yaitu `age_of_driver` dan `engine_capacity_cc`, yang nantinya dirata-ratakan per kejadian menjadi **`avg_driver_age`** dan **`avg_engine_cc`**.  
>    Sebanyak **30 kolom dibuang** karena `age_of_vehicle` **100%** bernilai `-1` di tahun 2025, `age_band_of_driver` redundan, `generic_make_model` punya **777 merek unik** (terlalu besar untuk One-Hot Encoding), dan kolom kategori seperti tipe kendaraan atau jenis kelamin pengemudi tidak bisa langsung dirata-ratakan karena **69,6%** kecelakaan melibatkan `≥ 2` kendaraan yang berbeda.
>
> 3. **Ketiga, tabel `Casualty` (`23` kolom):** Tabel ini **tetap kami pakai** di tahap Struktur Data (cek 100% kunci `collision_index`) dan tahap EDA Outlier (`age_of_casualty`), **namun sengaja tidak digabung ke tabel akhir**. Alasannya, satuan baris `Casualty` adalah **1 baris = 1 korban** (`127.883` baris), sedangkan tabel utama kita adalah **1 baris = 1 kejadian** (`101.525` baris). Jika dipaksa digabung, kecelakaan berkorban banyak akan terhitung berulang kali, padahal total korban dan keparahan sudah terwakili oleh `number_of_casualties` dan `collision_severity`."

- **Yang ditunjuk di layar:** Tiga kolom kartu berdampingan (*Collision* `13/31`, *Vehicle* `2/30`, *Casualty* `0` digabung) serta baris *Tujuan* di bawah.
- **Transisi:** "Sekarang mari kita lihat bukti nyata hasil penggabungan antara tabel *Collision* dan ringkasan *Vehicle* tersebut."

---

### Slide 6 — Hasil Penggabungan Dataset Bersih (`101.525 × 16`)
**Pembicara:** Maheswara | **Durasi:** ~55 detik | **Fokus:** Alur *left join*, bukti tabel Colab `df_prep.head(5)`, dan verifikasi hitungan baris `#0`

> "Ini adalah bukti output penggabungan dataset bersih (`df_prep.head(5)`) beserta tiga penjelasan utamanya di bagian bawah:
> - **Pertama, Alur Penggabungan:** Tabel `Vehicle` (`183.948` baris) diringkas terlebih dahulu menggunakan `groupby('collision_index')` untuk menghitung rata-rata `avg_driver_age` dan `avg_engine_cc` dengan mengabaikan kode `-1`. Hasilnya lalu digabung dengan metode `left join` ke `13` kolom `Collision` plus `month`, menghasilkan tepat **`101.525` baris × `16` kolom** dengan **`0` duplikat** dan **`0` missing values** setelah pembersihan.
> - **Kedua, Contoh Bukti Baris `#0` (`202517H102225`):** Jika kita cocokkan dengan contoh di Slide 2 tadi, kejadian tanggal **2025-03-05** jam `12.0` ini melibatkan 3 kendaraan. Usia pengemudinya `[80, 75, -1]` — karena `-1` diabaikan, rata-ratanya `(80 + 75) / 2 = 77.5 tahun`, persis seperti yang tampil di kolom **`avg_driver_age`**. Kapasitas mesin `[1461, 1598, 1968]` rata-ratanya **`1675.67 cc`**, persis dengan kolom **`avg_engine_cc`**.
> - **Ketiga, Rincian 16 Kolom:** Terdiri dari `14` kolom asal `Collision` dan `2` kolom rata-rata dari `Vehicle`, yang selanjutnya siap masuk tahap *One-Hot Encoding* menjadi `39` kolom."

- **Yang ditunjuk di layar:** Output angka `(101525, 16)`, `Duplikat: 0`, `Total missing: 0`, baris ke-`0` pada kolom `avg_driver_age` (`77.5`) & `avg_engine_cc` (`1675.666667`), lalu tiga kotak kartu penjelasan di bawahnya.
- **Transisi:** "Untuk bukti kode penggabungannya dapat dilihat pada slide berikut."

---

### Slide 7 — Implementasi Kode: Seleksi 13 Kolom Collision & Agregasi Vehicle (Cell 16 & Cell 19)
**Pembicara:** Maheswara | **Durasi:** ~30 detik | **Fokus:** Kode `groupby` + `left join` dan serah terima ke Pembicara 2

> "Pada **Cell 16 dan Cell 19**, terlihat bagaimana kami membuang nilai `-1` terlebih dahulu dengan `.replace(-1, np.nan)` sebelum menghitung `mean` pada `veh_agg`, lalu memilih `selected_cols` dan menggabungkannya dengan `.merge(..., how='left')`. Output konsol di bawah membuktikan dimensi awal tepat setelah seleksi dan penggabungan adalah **`(101525, 16)`**.  
>
> Demikian tahap Struktur Data hingga Seleksi & Penggabungan. Untuk tahap **Exploratory Data Analysis (EDA)** akan dilanjutkan oleh rekan saya, **Al Qarnie**. Silakan."

- **Yang ditunjuk di layar:** Blok `groupby('collision_index').agg(...)`, `merge(..., how='left')`, dan output `(101525, 16)`.
- **Transisi:** Serah terima ke **Pembicara 2 (Al Qarnie)**.

---

### SESI 2: Exploratory Data Analysis — EDA (Slide 8–15)

---

### Slide 8 — EDA: Mayoritas Kecelakaan Ringan, Tertinggi di Hari Jumat
**Pembicara:** Al Qarnie | **Durasi:** ~55 detik | **Fokus:** Temuan *class imbalance* pada target dan pola hari kerja

> "Terima kasih Maheswara. Masuk ke tahap **Exploratory Data Analysis (EDA)**, di sini kami tidak hanya melihat angka, tapi menggali fitur dan pola apa yang paling penting dari **101.525 kejadian** selama 2025.
>
> Temuan pertama yang paling krusial ada pada grafik sebelah kiri, yaitu distribusi variabel target **`collision_severity`**:
> - Sebanyak **74.881 kasus (73,76%)** merupakan kecelakaan **Ringan (*Slight*)**.
> - Sebanyak **25.191 kasus (24,81%)** berdampak **Serius (*Serious*)**.
> - Sedangkan kasus **Fatal** hanya **1.453 kasus (1,43%)**.  
>
> Ketimpangan distribusi ini (*class imbalance*, di mana kelas Fatal hanya 1,43%) menjadi catatan sangat penting untuk strategi penyeimbangan data dan metrik evaluasi saat pemodelan di Tubes 2 nanti. Selain itu, rata-rata tiap kecelakaan melibatkan **`1,81` kendaraan** dan **`1,26` korban**.  
>
> Di grafik kanan, berdasarkan pola hari, jumlah kecelakaan meningkat di hari kerja dan memuncak pada **hari Jumat (`16.811` kasus)** seiring tingginya mobilitas akhir pekan, sedangkan yang terendah terjadi pada **hari Minggu (`11.197` kasus)**."

- **Yang ditunjuk di layar:** Angka persentase `73,76%`, `24,81%`, `1,43%` pada grafik keparahan kiri, dan batang tertinggi `Jumat (16.811)` vs terendah `Minggu (11.197)` di grafik kanan.
- **Transisi:** "Berikut implementasi kode di Google Colab yang menghasilkan grafik EDA tersebut."

---

### Slide 9 — Implementasi Kode: Statistik Deskriptif & Bar Chart EDA (Cell 8 & Cell 10)
**Pembicara:** Al Qarnie | **Durasi:** ~25 detik | **Fokus:** Bukti `describe().T` dan visualisasi `sns.barplot`

> "Di **Cell 8 dan Cell 10**, kami menggunakan `describe().T` untuk mendapatkan statistik ringkasan awal (`1,81` kendaraan dan `1,26` korban), memetakan kode angka 1–3 dan 1–7 menjadi label kategori, lalu mengurutkan sumbu hari Senin sampai Minggu dengan `.reindex()` sebelum divisualisasikan memakai `sns.barplot()`."

- **Yang ditunjuk di layar:** Kotak kode Cell 8–10 dan poin penjelasan di kanan.
- **Transisi:** "Selanjutnya kita melihat pola waktu berdasarkan jam serta sebaran wilayah kejadian."

---

### Slide 10 — EDA: Lonjakan Kejadian pada Jam Berangkat dan Pulang Kerja
**Pembicara:** Al Qarnie | **Durasi:** ~50 detik | **Fokus:** Pola *rush hour* (`17:00` vs `04:00`), dominasi area perkotaan (`66,14%`), dan jalan `30 mph` (`48,93%`)

> "Jika ditelusuri per jam dari `00:00` hingga `23:00`, tren grafik garis menunjukkan dua puncak yang jelas mengikuti jam sibuk kerja: mulai naik di jam berangkat pagi sekitar pukul **08:00**, lalu mencapai **puncak tertingginya pada pukul `17:00` dengan `8.877` kasus** saat jam pulang kerja. Sebaliknya, titik terendah berada pada dini hari pukul **`04:00` dengan `634` kasus**.  
>
> Dari sisi karakteristik lokasi dan batas kecepatan di panel kanan, mayoritas kecelakaan terjadi di **area perkotaan sebesar `66,14%` (`67.148` kasus)**, dan hampir separuhnya—**`48,93%` (`49.673` kasus)**—terjadi di ruas jalan dengan batas kecepatan **`30 mph`** (~48 km/jam), yaitu jalan arteri perkotaan yang padat lalu lintas."

- **Yang ditunjuk di layar:** Titik puncak grafik pada pukul `17:00 (8.877)`, lembah pukul `04:00 (634)`, serta angka `66,14%` dan `48,93%` di kanan.
- **Transisi:** "Implementasi kode untuk mengekstrak kolom jam dan menghitung persentase lokasi ada di slide berikut."

---

### Slide 11 — Implementasi Kode: Ekstraksi Jam & Sebaran Area (Cell 11)
**Pembicara:** Al Qarnie | **Durasi:** ~25 detik | **Fokus:** Konversi string `time` ke `hour` dan filter proporsi area/batas kecepatan

> "Pada **Cell 11**, kami mengekstrak angka jam (`0–23`) dari kolom teks `time` menggunakan `pd.to_datetime(..., format='%H:%M').dt.hour`, menggambar tren garisnya dengan `sns.lineplot()`, serta menghitung proporsi kejadian perkotaan (`== 1`) dan jalan `30 mph` (`== 30`) dengan filter boolean."

- **Yang ditunjuk di layar:** Baris kode ekstraksi `.dt.hour` dan `sns.lineplot()`.
- **Transisi:** "Setelah melihat distribusi dan tren, kami melakukan deteksi *outlier* menggunakan metode IQR dan Boxplot."

---

### Slide 12 — EDA: Deteksi Outlier dengan Metode IQR dan Boxplot
**Pembicara:** Al Qarnie | **Durasi:** ~60 detik | **Fokus:** Hasil IQR pada 6 fitur numerik, alasan angka `17,93%` pada korban, dan justifikasi mempertahankan outlier

> "Deteksi *outlier* dilakukan pada **6 fitur numerik utama** menggunakan metode *Interquartile Range* (IQR) setelah kode `-1` dikeluarkan terlebih dahulu agar tidak merusak perhitungan kuartil.  
>
> Pada boxplot dan ringkasan persentasenya, terdeteksi outlier paling besar pada **`speed_limit` (`18,03%`, maks `70 mph`)**, **`number_of_casualties` (`17,93%`, maks `142` korban)**, **`engine_capacity_cc` (`4,42%`, maks `48.000 cc`)**, **`number_of_vehicles` (`1,91%`, maks `17` kendaraan)**, serta **`age_of_driver` (`0,04%`)** dan **`age_of_casualty` (`0,01%`)** hingga **105 tahun**.  
>
> Di sini ada **dua hal penting**:
> 1. **Kenapa `number_of_casualties` terdeteksi `17,93%` outlier?** Karena `Q1` dan `Q3`-nya sama-sama bernilai `1`, sehingga `IQR = 0`. Akibatnya, rumus `Q3 + 1.5 × IQR` menganggap setiap kecelakaan dengan **2 korban atau lebih** langsung sebagai outlier—jika dibuang, hampir 18% data akan hilang.
> 2. **Seluruh outlier tetap kami pertahankan (tidak dihapus)** karena semuanya merupakan **kejadian nyata di lapangan**, bukan kesalahan input—seperti kecelakaan bus berkorban `142` orang, tabrakan beruntun `17` kendaraan, mesin truk besar, dan jalan tol `70 mph`."

- **Yang ditunjuk di layar:** Keenam boxplot, label `maks 142 korban`, `maks 17`, `maks 48.000 cc`, serta catatan penjelasan `Q1 = Q3 = 1` di bawah.
- **Transisi:** "Berikut bukti kode perhitungan batas atas IQR di Google Colab."

---

### Slide 13 — Implementasi Kode: Deteksi Outlier Metode IQR & Boxplot (Cell 13 & Cell 14)
**Pembicara:** Al Qarnie | **Durasi:** ~25 detik | **Fokus:** Filter `s >= 0` sebelum kuartil dan penghitungan batas `Q3 + 1.5 * IQR` tanpa drop baris

> "Di **Cell 13 dan Cell 14**, kami menyaring nilai `s >= 0` terlebih dahulu agar kode `-1` tidak ikut terhitung, menghitung `Q1`, `Q3`, dan batas atas `Q3 + 1.5 * IQR`, lalu hanya **mencatat jumlah dan persentase outlier-nya tanpa menghapus baris apa pun** dari dataframe."

- **Yang ditunjuk di layar:** Baris kode `s = s[s >= 0]` dan `Q3 + 1.5 * IQR` beserta hasil output-nya.
- **Transisi:** "Tahap EDA terakhir adalah menganalisis hubungan antar fitur melalui matriks korelasi."

---

### Slide 14 — EDA: Analisis Korelasi pada 11 Fitur Numerik dan Ordinal
**Pembicara:** Al Qarnie | **Durasi:** ~60 detik | **Fokus:** Pemilihan 11 fitur (alasan `road_type` dikeluarkan) dan 3+1 temuan korelasi terkuat

> "Untuk analisis korelasi, tidak semua kolom boleh dimasukkan. Kami secara eksplisit memilih **11 fitur numerik dan ordinal bermakna**, sedangkan kolom identitas (`collision_index`), teks tanggal, dan fitur kategorikal nominal murni seperti **`road_type`** dikeluarkan—karena angka `1, 2, 3, 6` pada `road_type` hanyalah kode nama jenis jalan, bukan urutan besar-kecil.  
>
> Dari heatmap korelasi Pearson di layar, terlihat tiga korelasi positif terkuat dan satu korelasi negatif terbesar:
> 1. **`+0,67`** *(kuat)* antara **`speed_limit` vs `urban_or_rural_area`**: semakin mengarah ke luar kota (*Rural*), batas kecepatan jalan cenderung semakin tinggi.
> 2. **`+0,43`** *(sedang)* antara **`weather_conditions` vs `road_surface_conditions`**: cuaca buruk (hujan/salju) berbanding lurus dengan permukaan jalan yang basah atau licin.
> 3. **`+0,21`** *(lemah)* antara **`light_conditions` vs `hour`**: semakin malam jam kejadian, kondisi pencahayaan semakin gelap.
> 4. **`-0,15`** *(korelasi negatif terbesar)* antara **`light_conditions` vs `avg_driver_age`**: pada kondisi gelap/malam hari, rata-rata usia pengemudi yang terlibat kecelakaan cenderung lebih muda."

- **Yang ditunjuk di layar:** Kotak `+0,67` dan `+0,43` di dalam heatmap, serta daftar 11 fitur dan kartu poin di sisi kanan.
- **Transisi:** "Bukti kode pembuatan heatmap korelasi ini ada pada slide berikutnya."

---

### Slide 15 — Implementasi Kode: Matriks Korelasi Pearson & Heatmap (Cell 16)
**Pembicara:** Al Qarnie | **Durasi:** ~25 detik | **Fokus:** Wajib `.replace(-1, np.nan)` sebelum `.corr()` dan serah terima ke Pembicara 3

> "Pada **Cell 16**, sebelum memanggil `.corr(method='pearson')`, kami wajib mengubah kode `-1` menjadi `NaN` lewat `.replace(-1, np.nan)` agar nilai minus `-1` tidak merusak arah dan nilai korelasi, lalu memvisualisasikannya dengan `sns.heatmap()` beranotasi dua angka desimal.  
>
> Sekian pemaparan tahap EDA dari saya. Selanjutnya, tahap **Data Pre-processing** hingga dataset akhir siap pakai akan dijelaskan oleh **Daffa**. Silakan."

- **Yang ditunjuk di layar:** Daftar `corr_features`, `.replace(-1, np.nan)`, dan `.corr(method='pearson')`.
- **Transisi:** Serah terima ke **Pembicara 3 (Daffa)**.

---

### SESI 3: Data Pre-processing, Kesimpulan, & Penutup (Slide 16–22)

---

### Slide 16 — Data Pre-processing: Pembersihan, Validasi, dan Imputasi Data Kosong
**Pembicara:** Daffa | **Durasi:** ~65 detik | **Fokus:** 4 tahapan ringkas dari duplikasi `0`, `-1 → NaN`, validasi rentang, hingga imputasi Median & Modus sampai `0` missing

> "Terima kasih Al Qarnie. Sekarang kita masuk ke tahap inti terakhir di Tubes 1, yaitu **Data Pre-processing**, agar tabel gabungan `101.525 × 16` kolom benar-benar bersih dan siap diproses algoritma Machine Learning.  
>
> Alurnya terdiri dari empat langkah berurutan:
> 1. **Cek Duplikasi:** Terbukti terdapat **`0` baris ganda** pada kunci `collision_index`.
> 2. **Cleaning & Validasi:** Seluruh kode `-1` kami konversi menjadi `NaN`, lalu kami melakukan validasi rentang nilai—`speed_limit` (`1–70 mph`), usia pengemudi (`10–105 tahun`), serta membersihkan **`4` baris** berkode `3` (*Unallocated*) pada `urban_or_rural_area`. Kami juga mengekstrak kolom `month` dan menghapus `age_of_vehicle` karena `100%` kosong.
> 3. **Imputasi Numerik dengan Median:** Untuk mengisi data kosong numerik, kami memilih **Median (bukan Mean)** karena data kami punya outlier ekstrem yang dipertahankan (seperti kapasitas mesin `48.000 cc`) sehingga Median jauh lebih tahan terhadap tarikan nilai ekstrem. Hasilnya: `avg_engine_cc` (**13,46%** kosong) diisi **`1.560 cc`**, dan `avg_driver_age` (**6,00%** kosong) diisi **`40 tahun`**.
> 4. **Imputasi Kategori dengan Modus:** Untuk fitur kategori, digunakan nilai terbanyak (Modus): `road_surface_conditions` (`634` baris) diisi **Kering (kode `1`)**, `light_conditions` (`16` baris) diisi **Terang (kode `1`)**, dan `urban_or_rural_area` (`4` baris) diisi **Perkotaan (kode `1`)**.  
>
> Setelah tahap ini, total *missing values* di seluruh dataset resmi menjadi **0**."

- **Yang ditunjuk di layar:** Empat kartu alur secara berurutan dari kiri/atas ke bawah, sorot angka `1.560 cc`, `40 tahun`, dan hasil akhir `missing values = 0`.
- **Transisi:** "Mari kita lihat bukti eksekusi kode dan output-nya untuk masing-masing langkah Cleaning dan Imputasi di dua slide berikut."

---

### Slide 17 — Implementasi Kode: Pembersihan Kode -1 & Validasi Data (Cell 21)
**Pembicara:** Daffa | **Durasi:** ~30 detik | **Fokus:** Bukti eksekusi Cell 21 (cek duplikat `0`, bersihkan 4 baris *Unallocated*, drop `avg_vehicle_age`)

> "Di **Cell 21** ini terlihat bukti eksekusinya: pengecekan duplikat menghasilkan `0`, kode `-1` diubah ke `NaN`, validasi rentang & penghapusan `4` baris *Unallocated* dijalankan, kolom `month` diekstrak dari `date`, dan `avg_vehicle_age` dihapus karena 100% kosong—sehingga karena `-1` kolom tapi `+1` kolom `month`, dimensinya tetap `101.525 × 16` kolom."

- **Yang ditunjuk di layar:** Screenshot kode Cell 21 beserta output konsolnya di bagian bawah kotak kiri.
- **Transisi:** "Setelah validasi selesai, Cell 23 menangani imputasinya."

---

### Slide 18 — Implementasi Kode: Imputasi Median & Modus hingga 0 Missing (Cell 23)
**Pembicara:** Daffa | **Durasi:** ~30 detik | **Fokus:** Bukti eksekusi Cell 23 (`median`, `mode`, dan output tabel verifikasi `0 missing`)

> "Di **Cell 23**, kami menerapkan imputasi Median (`1.560 cc` dan `40 tahun`) untuk fitur numerik serta Modus (kode `1`) untuk fitur kategorikal. Pada output paling bawah di sebelah kiri, fungsi `df_prep.isnull().sum().sum()` membuktikan seluruh kolom kini terisi penuh dengan **total *missing values* = `0`**."

- **Yang ditunjuk di layar:** Output konsol di bagian bawah screenshot Cell 23 yang menampilkan `0` missing pada seluruh kolom.
- **Transisi:** "Setelah data bersih 100% tanpa nilai kosong, langkah terakhir adalah *Data Construction* dengan *One-Hot Encoding*."

---

### Slide 19 — Pre-processing: One-Hot Encoding pada 5 Fitur Kategorikal (`16 → 39` Kolom)
**Pembicara:** Daffa | **Durasi:** ~60 detik | **Fokus:** Mengapa 5 fitur di-OHE, contoh baca `0 / 1`, perubahan dimensi `16 → 39`, dan alasan `collision_severity` tidak di-OHE

> "Tahap terakhir adalah ***One-Hot Encoding*** menggunakan `OneHotEncoder` pada **5 fitur kategorikal nominal**, yaitu `road_type` (`6` kategori), `weather_conditions` (`9`), `light_conditions` (`5`), `road_surface_conditions` (`6`), dan `urban_or_rural_area` (`2`).  
>
> Tujuannya agar kode angka kategori tidak disalahartikan oleh model ML sebagai urutan bertingkat (misalnya menganggap kode jalan `6` nilainya enam kali lebih besar dari kode `1`). Sebagai contoh pada tabel di slide: jika awalnya `urban_or_rural_area` bernilai `Urban`, setelah di-OHE ia dipecah menjadi kolom biner `Urban = 1` dan `Rural = 0`. Di setiap fitur, **tepat satu kolom bernilai `1` (aktif) dan sisanya `0` (tidak aktif)**.  
>
> Dari 5 fitur awal tersebut, terbentuk **`28` kolom biner baru**, sehingga dimensi dataset berubah dari **`101.525 × 16`** menjadi **`101.525 × 39` kolom** (`16 − 5 + 28 = 39`).  
>
> **Catatan penting:** Variabel **`collision_severity` tidak ikut di-One-Hot Encoding**, karena kelas `1 = Fatal`, `2 = Serious`, `3 = Slight` memang memiliki tingkatan urutan alami (*ordinal*) sekaligus berperan sebagai variabel target `y`."

- **Yang ditunjuk di layar:** Tabel contoh `Sebelum → Sesudah OHE (0 / 1)`, rumus `16 − 5 + 28 = 39 kolom`, dan catatan alasan `collision_severity` tidak di-OHE.
- **Transisi:** "Ini adalah bukti eksekusi kode *One-Hot Encoding* sekaligus verifikasi dataset akhirnya."

---

### Slide 20 — Implementasi Kode: OneHotEncoder & Verifikasi Akhir (Cell 25 & Cell 27)
**Pembicara:** Daffa | **Durasi:** ~30 detik | **Fokus:** Bukti eksekusi Cell 25 & verifikasi Cell 27 (`101.525 × 39`, `0` missing, `0` duplikat)

> "Pada **Cell 25**, sebelum menjalankan `OneHotEncoder(..., dtype=int)`, kami memetakan kode angka ke nama kategori yang deskriptif agar nama kolom binernya mudah dibaca. Kemudian 5 kolom asal diganti dengan 28 kolom hasil encoding lewat `pd.concat`. Di **Cell 27** di sebelah kanan, verifikasi akhir membuktikan dimensi final tepat **`101.525 baris × 39 kolom`** dengan **`0` duplikat** dan **`0` nilai kosong**."

- **Yang ditunjuk di layar:** Output Cell 25 (kiri) dan output verifikasi akhir Cell 27 (kanan) bertuliskan `(101525, 39)`.
- **Transisi:** "Sebagai penutup, berikut kesimpulan dari seluruh proses Tubes 1."

---

### Slide 21 — Kesimpulan
**Pembicara:** Daffa | **Durasi:** ~40 detik | **Fokus:** Rangkuman pencapaian Tubes 1 dan jembatan ke UAS ML (Tubes 2)

> "Sebagai kesimpulan dari seluruh rangkaian pekerjaan Tubes 1 ini:
> 1. Dari **99 kolom mentah** di tiga tabel UK Road Safety 2025, kami menyaring **15 fitur utama** yang bersih, relevan, dan bebas *target leakage* pada level **`101.525` kejadian kecelakaan**.
> 2. Tahap **EDA** mengungkap bahwa mayoritas kecelakaan bersifat **ringan (`73,76%`)** dengan **ketimpangan kelas (*class imbalance*)** pada kelas **Fatal (`1,43%`)**, memuncak pada hari **Jumat pukul `17:00`**, memiliki outlier nyata yang tetap dijaga, serta korelasi terkuat **`+0,67`** antara batas kecepatan dan area kota/desa.
> 3. Tahap **Pre-processing** menghasilkan dataset final berukuran **`101.525 baris × 39 kolom`** dengan **`0` duplikasi** dan **`0` nilai kosong**, yang kini siap sepenuhnya untuk eksperimen pemodelan klasifikasi dan deployment pada **UAS Machine Learning (Tubes 2)**."

- **Yang ditunjuk di layar:** Empat kartu angka besar (`99 → 15`, `101.525`, `+0,67`, `101.525 × 39`, `0` duplikat & kosong) serta catatan bawah untuk Tubes 2.
- **Transisi:** "Demikian presentasi dari kelompok kami."

---

### Slide 22 — Terima Kasih
**Pembicara:** Daffa *(mewakili tim)* | **Durasi:** ~15 detik | **Fokus:** Penutup sopan & membuka sesi tanya-jawab

> "Sekian pemaparan Tugas Besar Data Sains tahap pertama dari kelompok kami. Mohon maaf apabila masih terdapat kekurangan dalam penyampaian, kami sangat terbuka terhadap pertanyaan maupun masukan dari Pak Surya dan teman-teman. Terima kasih."

---

## 3. Cheat Sheet Tanya-Jawab Pak Surya (7 Pertanyaan Pamungkas)

> Hafalkan inti 2–3 kalimat di bawah ini agar tidak terjadi *moment of silence* saat sesi tanya-jawab lisan.

### 1. *Kenapa dari 99 kolom hanya diambil 15 parameter utama?*
**Jawab:**  
"Karena banyak kolom yang kosong parah bernilai `-1` hingga **86%–100%** seperti `local_authority_district`, `age_of_vehicle`, dan kolom `*_historic`; ada juga kolom yang bersifat **bocor target (*target leakage*)** seperti `enhanced_severity_collision`; serta kolom berkardinalitas raksasa seperti kode wilayah `lsoa` dan **777 merek mobil** (`generic_make_model`) yang tidak relevan dan bakal meledakkan dimensi saat di-*One-Hot Encoding*."

### 2. *Kenapa tabel `Casualty` tidak digabung ke dataset final?*
**Jawab:**  
"Karena satuan barisnya berbeda, Pak. Tabel `Collision` (`101.525` baris) berbasis **1 baris = 1 kejadian**, sedangkan `Casualty` (`127.883` baris) berbasis **1 baris = 1 korban**. Jika langsung di-merge, kecelakaan yang korbannya banyak akan terduplikasi berulang kali, padahal jumlah korban dan tingkat keparahannya sudah terwakili oleh `number_of_casualties` dan `collision_severity`. Tabel `Casualty` tetap kami pakai untuk cek kecocokan relasi dan EDA outlier `age_of_casualty`."

### 3. *Kenapa dari `Vehicle` cuma ambil usia pengemudi & cc mesin? Kenapa `vehicle_type` atau `sex_of_driver` nggak ikut dimasukkan?*
**Jawab:**  
"Karena hasil pemeriksaan kami menunjukkan **69,6% (`70.684` dari `101.525`) kecelakaan melibatkan 2 kendaraan atau lebih**, Pak. Fitur numerik murni seperti `age_of_driver` dan `engine_capacity_cc` bisa langsung dirata-ratakan (`mean`) per kejadian tanpa bentrok. Sebaliknya, `vehicle_type` (mobil vs motor) dan `sex_of_driver` (pria vs wanita) adalah kategori yang bentrok kalau dirata-ratakan; selain itu `sex_of_driver` punya 4 kode termasuk `3` (*Not known* `11,0%`) dan `-1` (*Missing* `2,3%`) yang jika barisnya dihapus akan menghilangkan **`22.011` kejadian (`21,68%` data)** termasuk kasus tabrak lari. Nantinya di **Tubes 2**, jika butuh menaikkan performa model, tipe kendaraan tetap bisa ditambahkan lewat agregasi *flag* biner (`ada_motor`, `ada_truk_bus`: `0/1`) tanpa merusak struktur `1 baris = 1 kejadian`."

### 4. *Kenapa imputasi numerik memakai Median, bukan Mean?*
**Jawab:**  
"Karena fitur numerik kami memiliki **outlier ekstrem yang sengaja dipertahankan**, seperti kapasitas mesin kendaraan besar hingga **`48.000 cc`**. Nilai `Mean` mudah tertarik oleh angka ekstrem tersebut, sedangkan `Median` (`1.560 cc` dan `40 tahun`) jauh lebih tahan (*robust*) untuk mewakili nilai tengah populasi kendaraan."

### 5. *Kenapa outlier hingga 142 korban dan 17 kendaraan tidak dihapus?*
**Jawab:**  
"Karena seluruhnya merupakan **kejadian nyata di lapangan**, bukan *error* sensor atau salah ketik—seperti kecelakaan bus berpenumpang banyak dan tabrakan beruntun di tol. Selain itu, pada `number_of_casualties`, nilai `Q1` dan `Q3` sama-sama `1` (`IQR = 0`), sehingga setiap kecelakaan dengan ≥2 korban otomatis terhitung outlier oleh rumus; menghapusnya berarti membuang **17,93%** kejadian kecelakaan nyata."

### 6. *Kenapa `road_type` tidak masuk heatmap korelasi dan `collision_severity` tidak ikut di-One-Hot Encoding?*
**Jawab:**  
"- **`road_type` dikeluarkan dari korelasi** karena meskipun nilainya angka (`1, 2, 3, 6`), sifatnya **nominal** (sekadar kode label jenis jalan seperti bundaran atau jalan satu arah), bukan urutan tingkatan besar-kecil.  
- **`collision_severity` tidak di-One-Hot Encoding** karena sifatnya memang **ordinal** (`1 = Fatal, 2 = Serious, 3 = Slight`) sekaligus merupakan **variabel target `y`** yang akan diprediksi."

### 7. *Nanti untuk Tubes 2 (UAS ML), dataset `101.525 × 39` ini mau diapakan?*
**Jawab:**  
"Sesuai arahan Pak Surya, kami akan menjadikannya proyek **Klasifikasi Multi-Kelas `collision_severity`** (*Fatal, Serious, Slight*) dengan membandingkan minimal 3–5 algoritma klasifikasi (seperti KNN, Decision Tree, Random Forest, Naive Bayes, SVM), melakukan tuning hyperparameter berbasis bukti eksperimen, mengevaluasi memakai **Confusion Matrix, Recall, dan Macro F1-Score** (mengingat *class imbalance* Fatal hanya `1,43%`), menguji penambahan *feature engineering* seperti *flag* `vehicle_type` serta mengevaluasi risiko *leakage* fitur pasca-kejadian sebelum men-**deploy 1 model terbaik ke dalam aplikasi**."
