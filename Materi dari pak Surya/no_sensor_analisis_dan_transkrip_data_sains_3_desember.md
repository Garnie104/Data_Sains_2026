# Analisis Mendalam & Transkrip Lengkap Tanpa Sensor — Kuliah Data Sains (3 Desember)

> **Catatan Dokumen:** Dokumen ini berisi **analisis mendalam** (teknis, pedagogis, arahan Tugas Besar/KP, dan dinamika kelas) serta **transkrip lengkap tanpa sensor (*uncensored verbatim*)** dari keseluruhan rekaman audio kuliah berdurasi **91 menit 56 detik** oleh **Dr. Surya Michrandi Nasution, S.T., M.T.** pada pertemuan tanggal **3 Desember**. Semua ucapan dosen, interaksi mahasiswa, celetukan kasual, absensi, dan percakapan latar belakang di dekat mikrofon disajikan apa adanya.

---

## Metadata Rekaman

| Atribut | Keterangan |
| :--- | :--- |
| **File Sumber** | [Data sains 3 desember.mp3](file:///C:/Users/LENOVO/Documents/Data%20Sains/Materi%20dari%20pak%20Surya/Data%20sains%203%20desember.mp3) |
| **Durasi Total** | `91 menit 56 detik` (`5.516,62 detik`) |
| **Spesifikasi Audio** | MP3 (MPEG-1 Layer III), `192 kbps`, `48.000 Hz`, ukuran `132,4 MB` (`126,3 MiB`) |
| **Dosen Pengampu** | Dr. Surya Michrandi Nasution, S.T., M.T. (Pak Surya) |
| **Topik Utama** | *Unsupervised Learning*: **Clustering** (K-Means, Hierarchical Clustering, DBSCAN) + sekilas **PCA** (*Dimension Reduction*) |
| **Topik Non-Materi** | Penjadwalan Minggu ke-14 & *Flexible Week*, Revisi/Presentasi **Tubes 1**, Ketentuan **Tubes 2 & Deployment**, Penggunaan AI, Kebijakan **KP**, dan **Absensi/Dispen** |
| **Keterkaitan Materi** | Melanjutkan kuliah sebelumnya tentang *Supervised Learning — Classification* ([no sensor-transkrip_kuliah_machine_learning_klasifikasi.md](file:///C:/Users/LENOVO/Documents/Data%20Sains/no%20sensor-transkrip_kuliah_machine_learning_klasifikasi.md)) dan menjadi fondasi sebelum materi minggu berikutnya (*Performance Evaluation*). |

---

# BAGIAN I: ANALISIS MENDALAM PERKULIAHAN

## 1. Peta Alur & Garis Waktu (*Timeline*) Perkuliahan

| Rentang Waktu | Segmen | Ringkasan Isi |
| :--- | :--- | :--- |
| **00:00 – 04:08** | Pembukaan, Jadwal & Peringatan Tubes | Pengumuman ketidakhadiran dosen minggu depan (rapat EPAK & senat), perpanjangan masa presentasi Tubes 1 (baru 3 kelompok: Faiz, Rafi, Marsha), gambaran jadwal Minggu ke-14 (*Performance*), *flexible week*, batas Tubes 1, dan gambaran Tubes 2 (*deployment* metode terbaik + pemilihan metrik evaluasi yang tepat). |
| **04:08 – 15:25** | Pengantar *Unsupervised Learning & Clustering* | Perbandingan matematis *Supervised* ($y = mx_1 + kx_2 + \dots$) vs *Unsupervised*; contoh nyata rekomendasi Spotify & Netflix/Disney+; studi kasus DroneEmprit (Twitter 2014 Jokowi & klaster percakapan COVID-19, pelacakan provokator/*buzzer*); penegasan bahwa klaster awalnya tidak berlabel (*unlabeled*). |
| **15:25 – 22:08** | Aplikasi, Kapan Pakai *Clustering* & Logika *Centroid* | Aplikasi: *recommendation engine*, *market segmentation* (iklan IG/Threads yang *nguping*: sepatu *Vivaia* di TSM, konten data sains), SNA, *medical imaging*, *anomaly detection*; kapan pakai clustering; *pseudo-label*; cerita bimbingan TA anotasi manual di Roboflow (500–2.000 gambar); outlier pengguna Netflix *game*; perbedaan mekanisme KNN vs pergeseran *centroid* hingga konvergen. |
| **22:08 – 29:50** | Ukuran Jarak, Jenis *Clustering* & Tiga Kategori Metode | *Euclidean Distance* (Pythagoras/*line of sight*) vs *Manhattan Distance* (langkah blok siku-siku); *Hard Clustering* vs *Soft Clustering* (analogi sepatu pantofel vs olahraga & kebijakan magang MBKM vs KP); pengenalan *Partitioning*, *Hierarchical*, dan *Density-Based*. |
| **29:50 – 49:25** | **K-Means Clustering** & **Elbow Method** | Publikasi TA mahasiswa (*scraping* `detik.com` + TF-IDF + K-Means) yang menyalip sitasi tesis dosen; sifat iteratif & konvergensi (*metronome* vs *resonance*); ilustrasi $K=1, 2, 3, 4$; bahaya $K$ terlalu kecil (*hidden info*) vs terlalu besar; **WCSS** & **Elbow Method**; pentingnya justifikasi parameter (*seed*/$K$) saat sempro/sidang; alur algoritmik K-Means. |
| **49:25 – 62:55** | **Hierarchical Clustering** | Kasus *heatmap* data besar; studi kasus genetika (4 gen $\times$ 3 sampel warna); penggabungan bertahap (*Cluster 1* = Gen 1 & 3, *Cluster 2* = Gen 2 & 4) menjadi **Dendrogram**; *Bottom-Up* (**Agglomerative**) vs *Top-Down* (**Divisive**, analogi klasifikasi dinosaurus $\to$ buaya/cicak); simulasi matriks jarak 6 titik; optimasi pemotongan (*cut-off* dendrogram). |
| **62:55 – 78:25** | **DBSCAN** (*Density-Based Clustering*) | Kelemahan K-Means (memaksa *outlier* masuk klaster bulat); kemampuan DBSCAN membentuk klaster sembarang ("cacingan", donat, oval, linear) dan membuang *noise*/*outlier*; parameter **Epsilon** ($\varepsilon / R$) & **MinPts**; *Density Reachability* & *Connectivity*; trikotomi **Core**, **Border**, **Noise**; simulasi langkah demi langkah $R=2, \text{MinPts}=5$; sifat *debatable* dalam tuning $R$ dan *MinPts*. |
| **78:25 – 80:05** | **PCA** (*Dimension Reduction*) & Rangkuman Perbandingan | Penjelasan singkat PCA untuk mereduksi 19 fitur menjadi 2 dimensi ($X, Y$) untuk *mapping*; perbandingan *advantage/disadvantage* K-Means vs Hierarchical (*big data* vs *small-to-medium*, sifat *merge* yang tidak bisa dibatalkan). |
| **80:05 – 82:35** | Diskusi Kebijakan **KP** (Kerja Praktek) | Tanya jawab soal waktu pelaksanaan KP vs pengambilan SKS di semester 7 agar nilai tidak terlambat *submit* ke PDDIKTI. |
| **82:35 – 88:25** | **Absensi & Daftar Dispen** | Pembacaan daftar hadir seluruh mahasiswa; hampir separuh kelas berstatus **dispen**; celetukan dosen dan obrolan latar belakang mahasiswa soal harga/kotak katering dan *technical meeting*. |
| **88:25 – 91:56** | **Evaluasi Presentasi Tubes 1, Kebijakan AI & Penutup** | Kritik keras terhadap slide 3 kelompok pertama (klaim tanpa *screenshot*, EDA minimalis), sikap terbuka terhadap penggunaan AI asal paham isinya (sindiran *"men sana in corpore sano — ke sana, jawabannya ke sono"*), dan penegasan tenggat Tubes 2 sebelum ujian. |

---

## 2. Analisis Mendalam Materi Teknis (*Data Science & Machine Learning*)

### 2.1. Pergeseran Paradigma: *Supervised* $\to$ *Unsupervised Learning*
Pak Surya membuka materi inti dengan membedakan fondasi matematis kedua paradigma:
- ***Supervised Learning* (Regresi & Klasifikasi):** Dataset selalu memiliki variabel bebas ($X$) dan variabel target/tak bebas ($y$), yang dimodelkan dalam bentuk hubungan fungsional $y = mx_1 + kx_2 + lx_3 + \dots$. Ada kunci jawaban (*ground truth*) sejak awal, baik untuk **prediksi** masa depan maupun **inferensi** klasifikasi.
- ***Unsupervised Learning* (*Clustering*):** Dataset bersifat *unstructured* dan *unlabeled* (tidak ada kolom $y$). Algoritma tidak "belajar menuju label target", melainkan mencari **struktur tersembunyi** (*hidden patterns*) dengan mengelompokkan titik data yang mirip agar berada dalam satu klaster (*high intra-cluster similarity*) dan terpisah dari klaster lain (*low inter-cluster similarity*).
- **Alternatif *Pseudo-Label* & Efisiensi Anotasi:** Jika target tidak tersedia tetapi bisa diturunkan secara aritmetis dari fitur yang ada (misal `untung = harga_jual - harga_beli`), kita dapat membuat *pseudo-label*. Namun untuk kasus pelabelan visual/teks masif (seperti mahasiswa bimbingan TA yang harus melabeli `500` hingga `2.000` atau `3.000` gambar manual satu per satu di **Roboflow**), *clustering* menjadi solusi eksplorasi awal untuk mengelompokkan data tanpa anotasi manual yang menguras sumber daya.

### 2.2. Metrik Jarak & Kemiripan (*Distance & Dissimilarity Measures*)
Walaupun sama-sama menghitung jarak seperti KNN, perannya berbeda:
- **KNN (*Supervised*):** Titik baru diukur jaraknya terhadap **$K$ tetangga terdekat yang sudah punya label**, lalu kelas ditentukan via *majority voting*.
- ***Clustering* (*Unsupervised*):** Titik data diukur jaraknya terhadap **pusat klaster (*centroid*)**, dan masuknya titik baru akan menggeser posisi *centroid* tersebut secara iteratif hingga stabil (*converge*).

Dua ukuran jarak utama yang ditekankan di kelas:
1. ***Euclidean Distance*:** Jarak garis lurus (*line of sight* / "terbang") berbasis teorema Pythagoras:
   $$d(p, q) = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$
   *(Pada contoh papan tulis Pak Surya: langkah horizontal $3$ dan vertikal $4$ menghasilkan jarak Euclidean $5$).*
2. ***Manhattan Distance*:** Jarak menyusuri blok vertikal + horizontal secara siku-siku (seperti menelusuri jalan kota/robotika):
   $$d(p, q) = |x_2 - x_1| + |y_2 - y_1|$$
   *(Pada contoh yang sama: $4 + 3 = 7$ langkah).*
3. **Ukuran *Dissimilarity* Lain (disebutkan di slide):** *Pearson correlation distance* dan *Spearman correlation distance*.

### 2.3. *Hard Clustering* vs. *Soft Clustering*
- ***Hard Clustering*:** Satu data hanya boleh masuk tepat ke **satu klaster** (eksklusif). Contoh: sepatu pantofel hanya untuk kerja; atau kebijakan prodi bahwa magang hanya boleh saat MBKM atau saat KP secara terpisah (tidak boleh dirangkap—yang oleh mahasiswa sering dikeluhkan di *Tel-U fess*).
- ***Soft Clustering*:** Satu data boleh menjadi anggota **lebih dari satu klaster** (tumpang tindih/*probabilistic*). Contoh: sepatu olahraga dipakai bekerja oleh Pak Surya sekaligus dipakai kuliah oleh mahasiswa. Algoritma K-Means termasuk *hard clustering*.

### 2.4. K-Means Clustering & Penentuan $K$ Optimal (*Elbow Method*)
- **Mekanisme Iteratif:**
  1. Tentukan jumlah klaster $K$.
  2. Inisialisasi $K$ buah *centroid* secara acak (*random*).
  3. Hitung jarak (*Euclidean*) setiap titik data ke seluruh *centroid*, lalu masukkan data ke klaster dengan *centroid* terdekat.
  4. Hitung ulang posisi *centroid* baru (rata-rata aritmetika titik-titik anggota klaster $\mu_k$).
  5. Ulangi langkah 3–4 hingga **konvergen** (tidak ada lagi data yang berpindah klaster dan *centroid* berhenti bergeser—dianalogikan Pak Surya seperti metronom yang berhenti diam, berbeda dengan *resonance* audio visual yang memantul terus).
- **Optimasi Jumlah Klaster ($K$) dengan WCSS & *Elbow Method*:**
  - *Within-Cluster Sum of Squares* ($\text{WCSS} = \sum_{k=1}^{K} \sum_{x_i \in C_k} \|x_i - \mu_k\|^2$) mengukur variasi di dalam tiap klaster. Semakin kecil WCSS, semakin homogen klaster tersebut.
  - Trade-off $K$: Jika $K$ terlalu kecil (misal $K=2$), dua kelompok berbeda (misal penonton film India dan penonton Anime) bisa terpaksa menyatu sehingga informasi penting tersembunyi (*hidden*). Jika $K$ terlalu besar, analisis menjadi rumit dan tidak bermakna.
  - **Elbow Method:** Mem-plot $K$ (sumbu X) vs WCSS (sumbu Y). Titik terbaik adalah "siku" (*elbow*) di mana penurunan WCSS masih tajam sebelum grafik mulai melandai (*flat*).
  - **Pesan Metodologis Penting untuk Tugas Akhir:** Pak Surya menekankan bahwa dalam sempro/sidang TA atau penulisan jurnal, pemilihan hyperparameter (baik $K$ pada K-Means maupun `seed` pada klasifikasi) **tidak boleh memakai cocoklogi** ("karena paling gampang/cepat"), melainkan wajib dibuktikan dengan kurva *Elbow* atau tabel eksperimen komparatif (misal membandingkan `seed 42–46` atau $K=1\dots10$).

### 2.5. Hierarchical Clustering (*Agglomerative* vs. *Divisive*)
- **Dua Pendekatan:**
  1. ***Agglomerative* (*Bottom-Up*):** Dimulai dari $N$ klaster tunggal (1 data = 1 klaster; misal 4 gen = 4 klaster, atau 1.000 observasi = 1.000 klaster). Secara bertahap dua klaster terdekat digabung (*merge*) menjadi satu klaster baru (misal Gen 1 + Gen 3 $\to$ Klaster 1; Gen 2 + Gen 4 $\to$ Klaster 2; lalu Klaster 1 + Klaster 2), menghasilkan pohon hierarki (**Dendrogram**).
  2. ***Divisive* (*Top-Down*):** Dimulai dari 1 klaster raksasa berisi seluruh data, lalu dipecah terus-menerus (analogi taksonomi dinosaurus: darat/udara/laut $\to$ herbivora/karnivora $\to$ buaya/cicak).
- **Optimasi & Keterbatasan:**
  - Dendrogram dapat dipotong (*cut*) pada level tertentu sesuai kebutuhan jumlah klaster (dianalogikan seperti parameter `max_depth` pada *Decision Tree*), namun tetap perlu mempertimbangkan signifikansi variasi (*Elbow*).
  - **Kelemahan utama:** Sekali dua klaster digabung (*merge*), tidak bisa dibatalkan, dan **tidak skalabel untuk Big Data** (1.000 data saja dendrogramnya sudah sangat padat dan rumit, apalagi jutaan baris data). Lebih cocok untuk data ukuran kecil hingga menengah (*small-to-medium*).

### 2.6. DBSCAN (*Density-Based Spatial Clustering of Applications with Noise*)
- **Mengapa DBSCAN Hadir?** K-Means mengasumsikan klaster berbentuk bulat/*spherical* dan **memaksa semua titik termasuk *outlier*** masuk ke salah satu klaster (yang akibatnya menarik/menggeser *centroid*). DBSCAN mengatasi kedua kelemahan ini.
- **Konsep Inti & Parameter:**
  - **$\varepsilon$ (*Epsilon* / $R$):** Jari-jari ketetanggaan di sekitar sebuah titik.
  - ***MinPts* ($M$):** Jumlah titik minimum di dalam radius $\varepsilon$ agar area tersebut dianggap cukup padat (*dense*).
  - ***Density Reachability* & *Density Connectivity*:** Kemampuan suatu titik dijangkau secara langsung maupun berantai melewati titik perantara ($P \to R \to S \to T \to Q$) sehingga membentuk klaster dengan bentuk sembarang (memanjang/"cacingan", oval, linear, melingkar seperti donat).
- **Klasifikasi Tiga Jenis Titik:**
  1. **Core Point:** Memiliki jumlah titik $\ge \text{MinPts}$ di dalam radius $\varepsilon$.
  2. **Border Point:** Memiliki jumlah tetangga $< \text{MinPts}$ di dalam radius $\varepsilon$, **tetapi** masih menjangkau setidaknya satu *core point* (berada di tepi klaster).
  3. **Noise / Outlier:** Memiliki jumlah tetangga $< \text{MinPts}$ dan **tidak terhubung dengan *core point* mana pun** — otomatis dikeluarkan dari semua klaster.
- **Tantangan Praktis:** Penentuan kombinasi $\varepsilon$ ($R$) dan *MinPts* bersifat sensitif dan masih menjadi bahan eksplorasi (*debatable*), karena sedikit perubahan pada $R$ atau *MinPts* dapat mengubah status sekelompok titik kecil dari *outlier* menjadi klaster tersendiri.

### 2.7. Tabel Perbandingan Tiga Algoritma *Clustering*

| Aspek | K-Means (*Partitioning*) | Hierarchical (*Agglomerative/Divisive*) | DBSCAN (*Density-Based*) |
| :--- | :--- | :--- | :--- |
| **Basis Pengelompokan** | Jarak ke *centroid* (rata-rata massa klaster) | Penggabungan/pemecahan berjenjang (matriks jarak) | Kepadatan lokal (*density* dalam radius $\varepsilon$) |
| **Bentuk Klaster** | Bulat / *spherical* / oval | Cenderung *spherical* saat dilihat per level potong | **Sembarang** (*arbitrary*: lengkung, linear, donat, "cacingan") |
| **Penanganan *Outlier*** | **Buruk** — dipaksa masuk klaster & menggeser *centroid* | Sensitif — sering membentuk cabang singleton terisolasi di bawah | **Sangat Baik** — otomatis memisahkan *Noise/Outlier* |
| **Parameter Utama** | Jumlah klaster ($K$) | Jumlah klaster / titik potong dendrogram + metode *linkage* | Radius ($\varepsilon$ / $R$) dan *MinPts* |
| **Skalabilitas Data** | Cepat & cocok untuk **Big Data** | Lambat; ideal untuk **Small–Medium** ($\sim1.000$ data sudah padat) | Baik untuk berbagai ukuran dengan deteksi *noise*, sensitif pada kepadatan yang sangat beragam |
| **Sifat Proses** | Iteratif hingga *converge* | Sekuensial; hasil *merge* tidak dapat dibalik | Ekspansi berbasis *reachability* & *connectivity* |

### 2.8. Sekilas *Dimension Reduction* (PCA) & Catatan Klarifikasi Konseptual
- **PCA (*Principal Component Analysis*):** Pak Surya menegaskan bahwa PCA **bukan metode *clustering***, melainkan **reduksi dimensi** (*dimension reduction*), misalnya memadatkan dataset berdimensi tinggi (seperti `19` fitur) menjadi 2 dimensi ($X, Y$) agar mudah divisualisasikan atau dipetakan.
- **Catatan Klarifikasi atas Selip Ucap (*Slip of the Tongue*) Dosen di Kelas:**
  1. Pada menit ~`47:05` saat menunjuk grafik *Elbow Method*, Pak Surya sempat berucap *"titik konvergensinya itu di $K=1$"*, padahal maksudnya mengacu pada titik siku optimal setelah penurunan tajam (sebelum grafik mulai landai di $K=5\text{--}6$).
  2. Pada menit ~`16:15` dan `22:45`, Pak Surya membandingkan KNN dengan *clustering* sebagai ilustrasi jarak ke *centroid* agar mahasiswa mudah membayangkan mekanismenya; secara formal, KNN menghitung jarak ke $K$ sampel berlabel terdekat (*supervised*), sedangkan K-Means menghitung jarak ke *centroid* klaster (*unsupervised*).
  3. Pada menit ~`25:15`, Pak Surya menuliskan ulang rumus kemiringan gradien $m = \frac{y_2-y_1}{x_2-x_1}$ bersebelahan dengan rumus jarak Pythagoras $r = \sqrt{\Delta y^2 + \Delta x^2}$ saat menggambar segitiga jarak di papan tulis.

---

## 3. Analisis Kebijakan Akademik, Tubes 1, Tubes 2 & KP

Poin-poin krusial berikut wajib diperhatikan mahasiswa kelas Pak Surya:

1. **Jadwal Perkuliahan & Sisa Semester:**
   - Minggu depan (sekitar **10–12 Desember**) Pak Surya **tidak masuk** (agenda rapat EPAK penilaian angka kredit, rapat senat, dll.).
   - Kelas akan bertemu lagi di **Minggu ke-14** (sekitar **14–15 Desember**) untuk materi terakhir (**Evaluasi *Performance* Model**) sekaligus melanjutkan presentasi kelompok yang tersisa.
   - Setelah Minggu ke-14 adalah ***Flexible Week***, lalu disusul masa ujian akhir. Mahasiswa diminta memastikan kepastian kalender akademik melalui web BAA/BPA Tel-U.
2. **Standar & Evaluasi Tubes 1 (Berdasarkan 3 Kelompok Pertama: Faiz, Rafi, Marsha):**
   - **Tampilkan bukti visual (*screenshot*) di dalam *slide*:** Jangan hanya menuliskan teks *"tidak ada duplikasi"*, *"tidak ada missing value"*, atau *"sudah di-impute"* lalu baru menyuruh dosen mengecek buku laporan. Masukkan bukti tangkapan layar langsung ke slide presentasi.
   - **EDA (*Exploratory Data Analysis*) Jangan Minimalis:** Gali secara mendalam fitur-fitur mana saja yang paling penting/berpengaruh dan ceritakan temuan (*insight*)-nya, jangan hanya grafik standar tanpa narasi analitis.
   - **Ruang Lingkup:** Presentasikan seluruh tahapan yang diajarkan di kelas (baik saat Pak Surya hadir maupun melalui materi *hands-on*), dan jangan mengada-ada mengerjakan ranah yang tidak diminta (misal mengolah citra bila dataset bukan citra).
   - **Kebijakan Penggunaan AI:** Pak Surya **tidak melarang** penggunaan AI (mengingat kompetisi *data science* dan penulisan *paper* pun kini banyak yang memperbolehkannya), **asalkan mahasiswa benar-benar memahami apa yang dikerjakan**. Jika ditanya lisan dan terjadi *moment of silence* atau jawaban melenceng (*"men sana in corpore sano — ditanya ke sana, jawabannya ke sono"*), penilaian akan jatuh.
3. **Ketentuan Tubes 2 & *Deployment*:**
   - **Wajib selesai sebelum ujian** agar nilai dapat masuk tepat waktu (dosen bahkan memotong porsi materi lain sampai Minggu ke-14 demi memberi ruang Tubes 2).
   - Alur kerja Tubes 2: bandingkan beberapa metode (misal A, B, C, D, E) $\to$ ukur performa masing-masing $\to$ pilih metode terbaik (misal D) $\to$ ***deploy* metode terbaik saja** ke dalam aplikasi (*web app*, *mobile app*, atau *desktop app*). Materi *deployment* tidak diajarkan di kelas dan menjadi eksplorasi mandiri mahasiswa.
   - **Validitas Metrik Evaluasi:** Pastikan metrik sesuai jenis tugasnya berdasarkan literatur/*paper*: jangan mengukur klasifikasi dengan metrik *error* regresi, dan jangan mengukur *forecasting* dengan *Silhouette Index*.
4. **Kebijakan KP (Kerja Praktek):**
   - Di prodi (IF), terdapat wacana/isu agar KP **dilaksanakan terlebih dahulu**, sedangkan **SKS-nya baru diambil di semester 7**. Tujuannya agar masa pengerjaan dan presentasi KP lebih panjang dan tidak menabrak tenggat *input* nilai PDDIKTI.

---

## 4. Analisis Dinamika Kelas & Observasi Audio Tanpa Sensor

- **Gaya Pedagogis Pak Surya:** Sangat kontekstual, humoris, dan berbasis intuisi sehari-hari sebelum masuk ke formalitas matematis. Hampir setiap konsep dikaitkan dengan pengalaman mahasiswa Telkom University maupun pengalaman riset pribadinya:
  - *Clustering* tanpa label $\to$ rekomendasi musik Spotify (*Surya Playlist*, Nadin Amizah, Tulus, Mocca, Sheila on 7 versi asli vs *remake*, Dewa 19, Padi) & tontonan Netflix/Disney+ (*Spider-Man*, *Loki*, *Avengers*, *WandaVision*, *Suicide Squad*, *Cinema 31*).
  - Aplikasi industri & sosial $\to$ *DroneEmprit* (analisis Twitter Pemilu 2014 & klaster COVID-19, pelacakan *buzzer*), algoritma iklan *nguping* Instagram/Threads (sepatu *Vivaia* di TSM Bandung yang dibahas istrinya), hingga candaan isi IG mahasiswa (*skincare*, *touring*, rakit PC/*mouse/keyboard*, *healing*, kunci jawaban, *canvas*).
  - Pengalaman akademik jujur $\to$ mengaku dulu sempat tidak paham kegunaan praktis K-Means sampai akhirnya artikel pengelompokan berita `detik.com` milik mahasiswa bimbingannya justru memperoleh sitasi ratusan dan menyalip tesisnya sendiri.
- **Kondisi Kehadiran & Interaksi Latar Belakang:**
  - Saat absensi di menit `82:35`, sangat banyak mahasiswa berstatus **dispen** (*dispensasi*), diselingi candaan khas Pak Surya (*"Agil masih mengaji? Dia yang bikin buku trauma..."*, *"Alen enggak perlu jadi asisten di sini kali ya?"*).
  - Karena posisi mikrofon berada di dekat meja mahasiswa, rekaman turut menangkap **obrolan pelan mahasiswa** sepanjang kelas (pembahasan tugas/Tubes, isu privasi WA/pertengkaran di menit `17:30–21:00` lengkap dengan celetukan kasual tanpa sensor, serta diskusi *technical meeting* dan pembelian paket makan/katering 4 pcs vs 6 pcs seharga Rp10.000–Rp18.000 pada menit `83:00–87:00`). Semua terekam dan dituliskan utuh pada transkrip di bawah ini.

---
---

# BAGIAN II: TRANSKRIP DETAIL TANPA SENSOR (`00:00` – `91:56`)

> **Konvensi Penulisan:**
> - `[MM:SS]` menunjukkan perkiraan penanda waktu (*timestamp*) pada rekaman audio asli.
> - `*[...]*` menandai konteks suara kelas, aktivitas papan tulis, serta **percakapan latar belakang mahasiswa di dekat mikrofon** secara apa adanya tanpa sensor.
> - Istilah asing dan teknis ditulis dengan penulisan akurat agar mudah dijadikan bahan belajar maupun rujukan ujian/Tubes.

---

## Sesi 1: Pembukaan, Jadwal Kuliah & Arahan Awal Tubes (`00:00` – `04:08`)

**[00:00]** *[Suara kursi bergeser dan persiapan dosen di depan kelas]*

**Dosen:** *Good news*-nya, minggu depan saya tidak ada. Ya. *Bad news*-nya, silakan dilanjutkan si... eee... tugas yang bagian kedua. *Good news* berikutnya, masa presentasi saya panjangin lagi.

Ya, minggu depan saya enggak ada. Minggu ini tuh mepet banget, saya jam sebelas... jam sebelas sudah rapat EPAK, penilaian angka kredit. Besok jam sembilan saya sudah rapat lagi senat, gitu ya. Apa? Mau presentasi lagi?

**Mahasiswa:** Iya, Pak. Boleh, Pak.

**Dosen:** Boleh. *So far* yang baru presentasi itu tiga kelompok: Faiz, Rafi, eee... kamu ketiga ya? Yang ketiga kemarin. Satu lagi Marsha kemarin. Baru tiga kelompok, gitu ya. Silakan, eee, *share* apa yang dirasakan sama tiga kelompok itu yang dijungkirbalikkan sama saya kemarin. Apa saja, gitu ya, di dalam cek... Oke.

**[01:02]**

Kemudian, hmm... karena *timeline* tetap mepet, eee, mungkin kita ketemu lagi berarti di sekitar minggu 15 itu berarti minggu ke... tanggal 15 Desem... 14, 15 Desember itu... minggu ke-14 ya? Iya, kan? 12, 13-nya saya enggak ada, 14-nya kita masuk lagi. Mungkin di situ kita akan bahas materi yang terakhir. Habis itu rasanya *flexible week*. Rasanya. Ya. Udah tahu saya kan malas banget ngecek-ngecek. Gitu ya. Silakan dicek sendiri di kalender akademik Tel-U, gitu ya, di BPA, di BAA, dicek aja web-nya. Seingat saya udah *flexible week*. Cuma saya nanya, memang kalau *flexible week* kamu pulang enggak? Eee... enggak Natalan kan? Pulang enggak? Pulang. Bagus. Gitu ya. Saya yakin juga kalau bisa pulang, pulang. Saya juga kalau bisa pulang, pulang, tapi enggak mungkin gitu ya.

**[01:55]**

Oke. Eee... sehingga materi kita, secara materi, insyaallah sih tidak ada yang... apa ya, tidak ada... jadinya tidak ada kuliah yang beneran libur atau mengenai tubes enggak ada, gitu ya. Jadi, sambil paralel tubes bagian duanya dicicil. Ya.

Saya *spill* lagi sedikit: tolong dipastikan tubes satu itu batasannya sampai mana. Saya baru... saya lihat laporannya yang sudah presentasi saja. Ya, yang belum masih kejeblak dengan manis di bawah eee koreksian... yang belum dikoreksi. Gitu ya. Pada saat presentasi diambil, baru dicek. Jauh amat ngerjainnya! Gitu ya. Malah ditanya kiri kanan segala macam. Gitu ya. Mohon dipastikan. Gitu ya. Yang dipresentasikan semuanya yang diceritakan di kelas, baik ada sayanya, enggak ada sayanya. Gitu ya. Kecuali memang yang saya waktu itu bilang: kalau enggak ada ngolah *image*, ngapain ngolah *image*. Gitu ya. Oke, sudah tolong dipastikan...

**[02:58]**

Habis materi hari ini... materi hari ini *clustering*. Besok... eee... minggu berikutnya adalah ngukur *performance*. Gitu ya, di minggu ke-14 kita nanti kita coba cerita membahas tentang *performance*.

Nah, yang enggak dibahas dalam kuliah *data science* itu adalah antara *deployment*. Jadi *engine*-mu sudah jadi, ya, dalam tahapan di tubes dua itu adalah: "Pak, saya memakai metode A, B, C, D, E. Saya ketemu nih, Pak, wah ternyata metode D yang paling bagus." Yang di-*deploy* adalah metode D saja ke dalam sebuah—mau bikin *web* boleh, mau bikin *mobile app* boleh, mau bikin eee *desktop app* juga boleh. Dipersilakan. Gitu ya. Tapi saya tidak akan pernah membahas materinya untuk *deployment* misalnya. Gitu ya. Tapi sebelum di-*deploy*, kamu ngukur dulu pakai *performance*-nya apa yang diukur. Gitu ya. Nah, mohon dipastikan *performance*-nya betul. Misal: ngukur hmm klasifikasi, tapi yang diukur *error*. Itu salah. Ya. Ngukur prediksi, tapi yang diukur *Silhouette Index*. Gitu ya. Tidak tepat ya. Nah. *Cross check*! Tahu dari mana? Baca *paper*. Apa yang diuji dalam eee misalnya *forecast*, apa... parameter apa yang diuji? Dalam klasifikasi, apa yang diuji? Gitu ya, itu dicek. Oke?

---

## Sesi 2: Pengantar *Unsupervised Learning* & Konsep Dasar *Clustering* (`04:08` – `22:08`)

**[04:08]**

**Dosen:** Mari kita lanjut. *Clustering*.

*Machine learning* dari dua minggu terakhir kita membahasnya tentang *supervised*. Rumusnya selalu seperti ini. Yang di sini itu rumusnya selalu $y = mx + x_1... kx_2 + lx_3$ dan seterusnya. *Always*! Dalam data kita, kita selalu punya ini. Benar ya? Dalam data kita, kita selalu punya si $x$-nya berapa, $y$-nya berapa. Ini *statement* *supervised*. Ya. Dalam suatu tabel, tujuanmu ngapain sih? "Ngitung harga, Pak." Harganya ada di tabel? Nah itulah $y$-nya. Yang kita lakukan adalah memprediksikah, menginferensikah, mengapakah, gitu ya, dari si harga $y$ yang berikutnya jika ada $x$ sekian. Yang kita analisis dalam *supervised*: pola si $x, x, x, x$ ini terhadap si $y$ itu apa.

**[05:18]**

Nah, yang kita bahas hari ini itu adalah *unsupervised*. Kepakai enggak sih Pak di dunia nyata? Definisi kepakainya di dunia nyata kepakai kok. Waktu itu kan saya udah arahin... Hmm... Di Netflix kalian nontonnya apa sih? Anime. Enggak pernah nonton Netflix? Bocah. Nontonnya Cinema 31 ya. Sama, dulu anak kos banget. Eee atau ginilah: Spotify? Ada? Spotify dengar? Enggak juga? Ya, Spotify dengar. Ada kan lagu-lagu yang direkomendasiin? Benar ya?

Nah, tahu dari mana dia? Dia akan ngecek. Dia enggak punya kelas, kan? Sebetulnya dia enggak punya kelas, tapi kebetulan aja orang-orang yang dengar lagu-lagu yang sama dengan kamu itu habis ini muter lagu ini. Kamu tidak pernah dikasih tahu secara eksplisit sama mereka bahwa kamu masuk kelas apa—eee kalian itu dengar apa sih... eee Nadin Amizah lah gitu ya, misalnya... itulah si Tulus lah, siapalah, gitu ya. Atau ternyata saya dengarnya, wah, Mocca tahu gitu ya. Ya.

Nah, artinya apa? *Next*, yang diputar—yang ditawarkan—lagu berikutnya apa? Atau jangan-jangan dia sudah bikin satu *playlist* sendiri yang khusus... kalau saya sih di *player* musik saya ada "Surya Playlist". Artinya dia sudah nyiapin *playlist*-nya saya apa, gitu ya. Dari mana? Orang-orang yang mendengarkan lagu ini... nah dibikinin satu lagi, "Ini biasanya kamu juga demen sih. Bagi orang-orang yang suka lagu ini, berikutnya dia akan mendengarkan lagu ini, ini, ini, ini, ini, ini."

**[07:20]**

Nah itu masuknya *clustering*. Kenapa? Karena tidak punya kategorinya. Enggak ada tuh grup... eee apa ya... belum tentu ya, saya misalnya sekarang dengarnya lagu pop, habis itu saya muter dangdut ah! Bisa jadi ya. Habis itu saya dengarnya eee lagu-lagu ini deh, si DJ-DJ-an apalah gitu ya. Se-*random* itu kan? Tapi kan setiap orang pasti punya pola itu. Sehingga tidak perlu di-label: "Wah ini serumpun dengan Surya nih. Klaster A deh," gitu ya. Sori, bukan—klaster apa ya? Klaster umur 40-an lagunya ini, ya. Kalian umur 20-an lagunya ini. Enggak juga kan? Boleh kan kalian misalnya ikut dengar bapak-ibu kalian muter lagu apa? Sheila on 7 lah, misalnya. Ya bapak-ibumu enggak jauh umurnya dari saya. Gitu ya. Anggaplah muternya Sheila on 7, Dewa lah, apa, gitu ya. Tiba-tiba muncul di *playlist* kalian juga. Loh, kan ini lagunya orang 40-an, kok muncul di umur 20-an? Boleh. Kenapa? Karena tidak dipatok-patokkan dengan kelas tadi. Gitu ya. Salah satu metodenya yang paling cocok itu adalah tadi, *clustering*.

**[08:40]**

Oke. Contoh. Ini paling... paling sering banget muncul. Mau dimulai muncul ginian itu pada saat Jokowi naik 2014. Oleh DroneEmprit. Zaman 2014 itu Twitter *booming* kan? Masih *booming*, ya. Jadi semua orang—eh sori—Twitter itu bisa di-*scrape* datanya pada zamannya. Kalau sekarang sudah X, sudah berbayar kalau enggak salah, ya. Jadi diambil tuh data Twitter semuanya. Lu mau pakai *keyword* apa? Jokowi. Ambil, *set*, semua yang cerita Jokowi. Kemudian diklasterisasi.

Ya. Di sini kelihatan contoh, ini *social network*—oh ini pas COVID, DroneEmprit contohnya, ya. Nah. Di sini enggak akan bahas dulu ya, tapi di sini kebanyakan orang itu cerita tentang COVID. Ya. Apa sih topik yang dibahas sama orang-orang di Twitter? Oh ternyata: *government supporter*, *government*-nya, *COVID-19 cluster*, *media*, *opposition*, DKI, apa lagi yang kecil enggak kebaca. Ya. Sehingga topik yang ada di Twitter sana atau sosial media lainnya itu enggak jauh-jauh dari ini. Sampai pada level... pada waktu kapan gitu ya, berdasarkan ini dia bisa nge-*track* orangnya ada di mana. Pernah. Ya. Wah dia *posting* ini, ini... oh bukan, bukan nge-*track* orang: siapa provokator utama? Dia ngomporin... "Udah bakar aja, boikot..." dan lain sebagainya. Ya.

Nah. Jadi bisa dirunut: oh postingan ini viral, siapa yang punya postingan ini, siapa yang di-*repost* berkali-kali. Gitu kan? *Buzzer*-nya yang mana. *Literally*, ya. Bukan mengarang tapi benar, ini tuh ngecek sampai ke sana. Wah, oh ini akun yang ini *buzzer*, ya, bisa ngelacak bisa sampai ke sana. Ya.

**[10:35]**

Tapi kita lihat, dia punya—punya *class* sendiri enggak? Enggak, enggak dibikinin *class*. Kebetulan topiknya sama, jadi seolah-olah dia punya *class*. Aslinya dia cuma punya—dia cuma tahu: oh ini klaster A, oh ini klaster B, ini klaster C, ini klaster D. Gitu ya. Ini kumpulan yang ini. Isi kumpulannya itu apa? Enggak tahu, pokoknya ada kumpulan yang sama. Pokoknya ada kumpulan lain yang sama. Pokoknya ada kumpulan lagi yang sama. Kalau di *class*, dia dikasih label. "Oh klaster A ini yang ngebahas tentang *government*." Dari awal sudah bahas *government*. Beda cerita kalau: "Oh klaster A... oh ternyata dia *government*, maka `Cluster A = Government`." Kita *setting* seperti itu. Judulnya *government* selesai, di-*label*. Ya.

Oke, dari data sudah dinyatakan bahwa tidak ada *class*-nya kalau di *clustering*, ya. Tapi kalau di klasifikasi dari awal sudah ada labelnya. Sehingga kita akan mengecek: benar enggak sih dia masuk ke label yang tepat? Gitu ya.

**[11:38]**

Oke. Teknik *clustering* melakukan pembelajaran mesin tanpa ada supervisi—ya, *unsupervised*—untuk menyelesaikan suatu masalah. Identifikasi dan pengelompokan titik data serupa dalam *dataset* yang lebih besar tanpa memperhatikan hasil atau luaran tertentu. Dapat dianalogikan sebagai tugas mengidentifikasi subkelompok dalam data sedemikian rupa sehingga titik data dalam subkelompok yang sama sangat mirip, sedangkan titik data dalam klaster yang berbeda sangat berbeda.

Ya, makanya tadi: lagunya saya Dewa, eee Sheila on 7, apa lagi? Ya era-era 2000-an awal, Padi, terus... ya itulah ya. Nah, gitu yang kalian, Sheila on 7 Pak, tapi yang *remake*. Gitu ya. Kan ada yang *remake*. Pas muncul di *playlist* ini "Indonesia Top 40" gitu klik. Lagunya Sheila, tapi yang nyanyi bukan Duta, ya, udah beda. Sama-sama Sheila tapi oh ternyata orangnya beda, sehingga kita tuh *somehow* dibikin klasternya berbeda.

**[12:45]**

Tapi ternyata ketika kita mendengarkan hal yang sama—atau gini saya misalnya nonton Netflix. Ada yang pernah nonton di Netflix si Spider-Man? Di bioskop, sudah lama banget pasti ya... *Let's say* kalau di bioskop kita enggak bisa diklaster sama dia, ya. Karena anonim kan? "Oh ada orang nonton." Siapa dia? Enggak tahu. Tapi kalau di Netflix akunnya ada. Oh, eee misal saya waktu di Disney+... sampai sekarang tuh masih masuk di *part*... "Kan Bapak sudah nonton eee Loki, sudah nonton eee Avengers, sudah nonton apa... Ini ada Wanda nih, si Vision, apa WandaVision. Bapak enggak nonton?" Katanya kan? Rekomendasinya itu. "Eh enggak ngerti saya, langsung nonton lagi dong Vision." Iya kan? Itu lagi disaranin terus tuh. Buka lagi Disney+ "Enggak mau ah, di sini enggak ada apa..." Itu di Disney+ ya. Ya cukuplah Netflix aja kita dulu.

Nah, apa namanya... Dia menawarkan misalnya: "Bapak kan suka nonton eee genre ini, ini. Kira-kira cocok nonton yang berikutnya." Gitu ya. Jadi dia menawarkan seperti itu. Atau di *end* dia munculin tiga ini. Saya rasa kalau kita menonton film yang sama, kita tonton sampai ujung, rekomendasi kita bisa jadi berbeda. Ya. Saya misalnya habis nonton Spider-Man: "Wah ini tentang *hero* yang lain nih, misalnya Suicide Squad." Ditawarin tuh. Kalian yang lain misalnya... ya bikin tentang anjing misalnya. Misal! Misal. Ya, bisa aja ya.

**[14:35]**

Keputusan tentang ukuran kemiripan dapat ditentukan melalui jumlah *centroid* masing-masing kelompok dan jaraknya.

Jadi pada saat kemarin kita di KNN, kita ngitung jarak kan? Ini ada sebaran data, terus data baru... terus data baru itu *set*, masuk! Pertanyaannya adalah pada saat di KNN: ini data yang baru masuk, data siapa? Data kelompok mana? Gitu ya. Diukurlah: oh ternyata dari *centroid* yang kelompok satu dia eee jaraknya 10. Dari kelompok dua jaraknya lima. Dari yang satunya lagi jaraknya tiga. "Oh berarti data ini masuk kelompok tiga karena jaraknya paling pendek." Gitu ya. Direbutin oleh banyak... "Oh sekian, oh dia masuk ke sini." Gitu ya.

**[15:25]**

Oke. Aplikasi *clustering*: *recommendation engine* (tadi yang nonton di Netflix tadi), kemudian *market segmentation*... Hmm, kalau iklan yang ada di Threads dan Instagram saya itu adalah: sepatu! Karena istri saya bahas sepatu melulu. Sepatunya *Vivaia*, ya di TSM tuh. Itu yang dibahas istri saya. Keluarnya ini aja terus!

Targetnya adalah—Instagram *nguping*, kan tahu kan? Ya, Instagram *nguping*. Kita ngobrolin apa besok iklan. Enggak usah besok, 15 menit lagi iklannya itu ya. Saya *scroll*—ini *scroll* terakhir saya lagi tentang data sains nih. Apa... promosi tabel... eee visualisasi. Wah, cocok nih, gitu ya. Tapi bayar, enggak cocok. Kalau bisa gratis, cocok kita ya.

Oke, eee artinya dia memasarkan. Kenapa hanya di Instagram saya dan istri saya membahas tentang sepatu *Vivaia* tadi? Ya, jangan-jangan nih kalau di Instagram kalian mungkin eee apa... *skincare* kah, *cream* kah, eee apa namanya *touring* kah, ya, atau apa lagi gitu... eee PC kah? Ya, gitu ya. Mau beli *mouse* lah gitu ya, *keyboard* ya, atau mau *healing* gitu ya, atau ini kunci jawaban... atau *tanning*... *canvas* gitu ya. Enggak usah dijawab, cukup dalam hati aja. Itu semua masuk ya. Nah kayaknya IG buat kalian enggak akan ke arah sana.

**[17:12]**

Oke, lanjut. Dalam *social network analysis*, yang tadi: siapa nih provokatornya? Wah ditangkap. Kenapa ditangkap? *Buzzer*, ya. Berdasarkan data gini doang tuh bisa. Kemudian *search result grouping*, *medical imaging*, *image segmentation*, *anomaly detection*, dan lain-lain.

Kapan harus pakai *clustering*? *Dataset*-nya *unstructured*, ukurannya sangat besar. *Unstructured* dulu nih: *unstructured*, *unlabeled*, gitu ya. Masa pakai... boleh pakai yang lain? Boleh, ya. Kemudian jumlah kelas pembagian atasnya tidak diketahui. Itu jelas, jumlah kelas itu si $y$. Ya. Kalau $y$-nya enggak jelas, ya sudah.

*[Di latar belakang terdengar samar obrolan dua mahasiswa di dekat mikrofon: "Sudah di bawah... sama..." / "Masih..." / "Belum dipanasin..." / "Sakit hati ini mah..." / "Buat ini bawa keluar..." / "Langsung jangan buka WA-nya..." / "Privasi..." / "Kalau berantem sih... di sini... privasi..."]*

**[18:10]**

**Dosen:** Ah, opsinya dua: kalau $y$-nya enggak jelas, bisa kita bikin *pseudo-label*. *Pseudo-label* nih: "Wah, kalau gini mah yang kita ukur misalnya rupiahnya. Misalnya harga beli, harga jual. Wah berarti saya harus ngitung label harga untung misalnya." Untungnya berapa? "Saya mau mengklasifikasikan untung." Enggak punya tuh di fitur—fitur untung tadi enggak ada, kita bikin itungannya. Boleh. Gitu ya, boleh. Kalau enggak, ya udah berarti jelas orang...

*Clustering* adalah langkah pertama yang baik untuk persiapan data karena membantu menjawab pertanyaan kunci tentang struktur keseluruhan *dataset*.

*Labeling* dan anotasi manual dikenal membutuhkan banyak sumber daya. Nah, ini nih! Ini nih saya sudah melihat anak bimbingan saya yang:
"Udah sampai mana TA-nya?"
"Nganotate, Pak."
"Di Roboflow, Pak."
*[gumaman pelan]* "...siti... ini... siapa... Ya. *Labeling*, Pak. Kotakin satu-satu."
"Berapa gambar?"
"500, Pak."
"Berapa gambar?"
"2.000, Mas."
Satu-satu! Ya.

Enak kalau TA-nya sekelompok isi tiga. 3.000 dibagi orang kan? Seminggu kelar ya, bagi-bagi sehari berapa tuh...

*[Percakapan pelan mahasiswa di dekat mikrofon: "...penting... anjir..."]*

**Dosen:** Nah, kalau ngerjain TA sendiri ya, 3.000 gambar, jebol.

*[Mahasiswa pelan di dekat mikrofon: "Kayak meleket banget, tai."]*

**Dosen:** Oke. Sehingga kalau kita pakai *clustering*, kita membuang permasalahan tadi. Otomatis langsung ke-klaster. Oke?

**[19:50]**

Tidak berfokus pada pengertian keluaran, namun berfokus pada pengategorisasian data. Mencari anomali data—kebanyakan algoritma *clustering* sensitif terhadap *outlier*. Nanti kita lihat. Ya. Kalau di *clustering*, dia kan bikin kelompok. Gitu ya, dia bikin kelompok secara otomatis. Nanti akan kelihatan: "Ini ada data kok enggak masuk kelompok mana-mana?"

Ya. Ibaratnya tadi: saya nonton apa, kamu nonton apa, tiba-tiba ada satu orang yang buka Netflix buat main *game*. Bisa kan, ada kan Netflix *game*-nya kan? "Dia nonton?" "Saya enggak nonton, tapi saya *download game*-nya." Ada itu? Bisa! Ya kan? Tidak untuk filmnya, tapi ternyata... wah ini pencilan buat Netflix. Ya udah dia masuk ke... enggak bisa masuk ke grup mana pun. Tapi gitu rame, udah banyak orang yang melakukan hal yang sama, dia bikin satu kelompok baru: "Ini orang-orang yang punya—eh bayar Netflix ratusan ribu tapi cuman buat main *game*." Nah! Ya.

**[20:55]**

Oke. Proses *clustering*: caranya banyak, tapi pada intinya enggak jauh beda sama si *K-Nearest Neighbor*. Dia mengukur jarak data baru ke kelompoknya. Tapi kalau kemarin, kalau di KNN, dia mencari data baru ini sama seluruh data yang mendekati dia, ngecek tetangga terdekatnya grupnya apa. Gitu kan?

Kalau sekarang, perbedaannya adalah: ini ada data baru, dia jaraknya seberapa jauh dengan *centroid* klaster yang sudah ada. Jadi setiap data yang boleh dikumpulin nih—misal... nah ini deh... enggak gede gambarnya... nah! Misal sudah punya data begini...

*[Suara spidol menggambar diagram klaster di papan tulis]*

**Dosen:** Anggap ya, ini cuma ilustrasi aja. Oke. Artinya, dari sini tuh *somehow* dia bisa bikin: "Oh ini tuh klaster 1," karena ngumpul datanya. Di sini bisa bikin klaster 2, klaster 3, klaster 4. Dilalahnya ada empat klaster.

Setiap klaster harus punya yang namanya *centroid*, titik tengah. Oh ternyata dari semua data, titik tengahnya tuh ini.

*[Suara spidol menandai titik centroid di papan tulis]*

**Dosen:** Oke. Kemudian, *by default*, selanjutnya itu adalah: "Ada data baru, Pak!" Ada data baru, Pak. Ya, ada data baru. Data baru ini akan ditebak, dia mau masuk klaster mana. Kalau kemarin di KNN, setiap data yang tetangganya dia sejumlah $K$-nya punya grup apa, gitu ya. Kalau sekarang, dia itu dekat sama klaster mana sih sebetulnya?

Oh ternyata paling dekatnya dengan klaster ini, dengan klaster ini [klaster terdekat]. Maka *by default* dia akan diceplokkan ke klaster yang di sana. Lalu klaster yang barusan ada nempel nih, tadi, akan dihitung ulang *centroid*-nya. *Centroid* itu artinya dari seluruhnya itu jarak tengahnya berapa? Ya, di mana jarak tengahnya.

Ternyata, "Oh Pak, geser! *Centroid*-nya geser karena ada data baru." Maka lingkaran yang tadi yang hijau ini, yang hijau ini itu akan berubah jadi sebuah lingkaran baru, *centroid*-nya bergeser. Terus dilakukan sampai yang disebut dengan namanya *converge*. Dihitung lagi enggak berubah, dihitung lagi enggak berubah, ya udah itulah klasternya. Gitu ada data baru: dihitung, berubah; dihitung, berubah; terus sampai dia tidak berubah lagi. Gitu ya.

---

## Sesi 3: Ukuran Jarak, *Hard vs. Soft Clustering* & Tiga Cabang Metode (`23:36` – `30:10`)

**[23:36]**

**Dosen:** Oke. Caranya enggak jauh beda sama yang kemarin. Kemarin pakai *Euclidean Distance*, atau dengan bahasa gampangnya adalah Pythagoras. Ada $y$, ada $x$, yang dihitung adalah $z$, $r$. Ya, seperti itu.

Itu cara yang pertama. Yang kedua—ini enggak jauh beda lagi enak—yang kedua, dia menggunakan *Manhattan Distance*.

*[Dosen menggambar di papan tulis sambil mencontohkan rute jalan]*

**Dosen:** Misalnya... kamu ke... siapa... ke Ace [atau Pace/nama tempat]... sama Little... ke MS Glow, sebelah 3,5... 4... terus ternyata... oh nyusurin *fabulous*... tembus *Rafles*, *sret*! *Sret* itu enggak 3 kilo! Gitu ya.

Jadi *by default* kita, ketika kita membahas si *Euclidean Distance*, itu yang dibahas ukuran ini [garis lurus miring]. Tarik garis! Ya, yang *line of sight*-lah istilahnya. Tapi ketika kita makainya *Manhattan*, ngitungnya itu adalah begini [siku-siku/vertikal-horizontal mengikuti blok].

Gitu ya. Itu teori di robotiklah ini masuk, dibahas. Di sini cerita aja. Gitu ya. Nanti kayaknya kalau enggak salah pembahasannya cuma dua ini.

*Euclidean Distance*, sudah dibahas kemarin ya:
$m = \frac{y_2 - y_1}{x_2 - x_1}$, kemiringan ini. Atau $r = \sqrt{y^2 + x^2}$... atau... ya, sama dengan Pythagoras. Ya.

Kemudian kalau *Manhattan*, nah itu hitung lurusnya ke bawah, ke kanannya berapa. Maka saya harus—untuk menuju titik yang baru, saya harus berapa langkah ke depan, berapa langkah ke kiri—eh ke kanan berarti. Ya. Step 4, geser ke sini 3, berarti *step* saya 7. Dibandingkan dengan si *Euclidean*: "Wah saya bisa terbang, Pak." "Oh jarak saya 5." Gitu ya.

Oke. Sudah ya, beres ya, cuma dua doang.

**[26:05]**

Kemudian jenis *clustering*. Yang pertama ada yang namanya *hard clustering*, yang kedua namanya *soft clustering*.

Contoh yang *hard clustering*: dari satu data cuman boleh masuk ke satu klaster saja. *Hard*! Tidak boleh nebeng-nebeng ke klaster lain. Itu yang *hard*.

Kalau yang *soft*, itu masih boleh. Contoh... kalau enggak salah itu ada di sini... Misal kita ingin membagi sepatu menjadi dua klaster: sepatu olahraga dan sepatu kerja. Lah saya pakai sepatu olahraga buat kerja! Boleh kan? Kalian juga pakai sepatu olahraga ke kuliah. Boleh kan? Jadi sepatu olahraga + sepatu kuliah! Maka itu masuk ke *soft clustering*. Beda kalau saya pakai pantofel. *Fix* buat kerja. Maka saya masuknya ke *hard clustering*. Gitu ya.

Ada aturan nih, misal ada aturan... eee... contohnya gini: kalau mau magang, pada saat MBKM saja. Ya. Kalau mau magang, pada saat KP saja. Aturannya *hard clustering*! Kalau ada mahasiswa yang mau KP, mau magang di luar itu, urus aja sendiri! Pasti ribut gitu ya. Pembagiannya jelas, ya kan? Nah sekarang ada mahasiswa: "Kok enggak bisa, Pak?" Berharap pakai *soft clustering*: "Kan sama-sama magang, Pak!" Iya kan? *Soft clustering* kan? Iya. Enggak boleh! Ngambek, nulis di *Tel-U fess* kan? Hmm... *fess*-nya gitu... ketahuan lagi siapa yang nulis...

*[Percakapan pelan mahasiswa di dekat mikrofon: "...malam... apa orang... 100... yang kemarin... yang mau dikirim..."]*

**Dosen:** ...ya kalau enggak prodi kita, prodi sebelah. Paling komen anak TI...

Oke, gitu ya. Jadi kalau ini yang *hard clustering*, dia *fix*. Satu data cuman boleh masuk ke klaster tertentu saja. Cuman boleh masuk ke klaster tertentu saja. Tapi kalau *soft clustering*, dia masih boleh. Ya, masih boleh. Jadi tadi masih ambigu. Enaknya di *soft clustering* ya bisa masuk ke sini, bisa masuk ke sana. Oke.

**[28:25]**

*Next*, yang kita bahas hanya... ini, ini, dan ini. Ya, yang sisanya saya *bypass*, saya lewatin.

Oke, *clustering* tadi kebagi: *partitioning-based clustering*, *hierarchical clustering*, dan *density-based clustering*. Ya.

*Partitioning method*: pembahasannya... *find mutually exclusive clusters of spherical shape*, *distance-based* (ini yang tadi kita bahas, gimana masukin ini), *may use mean/medoid to represent cluster center*, *effective for small to medium* (ukuran data kecil ke menengah).

Kalau hierarki, ini tuh kayak bikin rantai... rantai makanan. Tumbuhan dimakan apa, dimakan apa, seterusnya ya. Atau gini deh: dinosaurus. Dinosaurus ada yang begini, ada yang terbang, terus yang terbang ini apa aja... Ya. Oke, itu hierarki. Gitu ya.

Kemudian *density-based*: ngumpul di mana sih titik datanya? Sebenarnya semuanya ngumpul datanya, cuman nanti di *density*, dia akan ngitung *density*-nya berapa, ketebalannya berapa, gitu ya. Oke, ini tadi *distance measure* ada dua tadi yang bisa dipakai—sebenarnya banyak, cuman yang di sini dijabarkan dua: *Euclidean* dan *Manhattan*. Ini... sori, ini yang tambahannya lagi, *distance measure*-nya: ini yang beneran ukuran, yang ini bentuknya si *dissimilarity*, gitu ya: *Pearson correlation distance*, *Spearman correlation*. Oke, kita *skip* ke sini: *K-Means*.

---

## Sesi 4: Algoritma K-Means & Penentuan $K$ (*Elbow Method*) (`30:10` – `49:25`)

**[30:10]**

**Dosen:** *K-Means* itu adalah sebuah algoritma yang laku banget. Komputasinya tidak berat. *[Mahasiswa pelan di dekat mikrofon: "K-Means..."]* Oke ya. Terbukti dari seluruh penelitian saya, publikasi saya, ada satu mahasiswa yang TA-nya tentang pengelompokan dokumen—di-*publish* ke salah satu jurnal nasional—laku! Laku banget, orang ngasih sitasi semua. Yang tadinya sitasi saya paling tinggi itu adalah tesis saya, disalip! Dalam beberapa tahun disalip. Saya punya sitasinya ratusan tentang ini, ternyata. Yang dulunya saya sama sekali enggak ngerti: K-Means saya tahu itu *clustering*, ngapain saya enggak tahu. Ya, ternyata laku. Kenapa laku? Karena di kita sekarang mencuri... eh sori...

Kalau dulu: "Pak, saya *scraping* dari detik.com, Pak. Saya punya sekian berita, saya *scraping*, saya *save, save, save, save*, jadi data, diolah TF-IDF-nya lah segala macam, dapatlah *clustering*-nya pakai K-Means." Dulu kayak gini nih. Kalau sekarang enggak tahu, dataset sudah banyak, gitu ya.

**[31:20]**

Oke, salah satu algoritma *clustering* bersifat iteratif. Kenapa iteratif? Tadi saya bilang: dihitung, dihitung, dihitung, dapat—*converge*. Selesai. Jadi definisi *converge* tuh jadi gini deh: kalau metronom tuh... *tek... tok...* udah, diam. Itu kita sebut dengan *converge*. Kalau yang gini kan ada tuh di Instagram: saya lagi nge-post... eh sori, yang *visual audio*... *tes, tes, tes, tes*, terus *rebound*... ya. Itu *resonance*. Ya. Tapi ini *set*... udah, klasternya enggak berubah lagi. Diam aja. Ada data baru dia *sret* udah, klasternya jadi begini, terus *converge*. Oke?

Jadi dia untuk bisa gini: iteratif! Dia melakukan iteratif: hitung—oh salah—oh hitung—oh berubah, berubah, berubah, berubah, sampai dihitung dia tidak berubah lagi sama sekali. Oke.

Kemudian di mana setiap titik data hanya dimiliki oleh satu kelompok. Tadi yang si *hard clustering*. Kemudian K-Means menetapkan poin data ke klaster sedemikian rupa sehingga jumlah jarak kuadrat antara titik dan pusat massa klaster—*Euclidean distance* dengan data baru dengan si pusat klaster (*centroid* klasternya)—ya, rata-rata aritmetika dari semua titik data yang termasuk klaster itu eee menjadi minimal.

Kemudian semakin sedikit variasi yang kita miliki di dalam klaster, semakin homogen. Gitu ya, sehingga: "Oh klasternya ini hanya orang-orang yang nonton film India di Netflix. Ini orang-orang yang hanya menonton film apa... eee Spanyol, Latin," gitu ya. "Ini orang-orang yang nontonnya *TV series*. Ini orang yang *anime*." *Anime*-nya nanti dipecah lagi nih: *anime*-nya *anime* yang lucu-lucu atau *anime* yang serius? Gitu ya.

Begitulah kira-kira, ya. Nah ini dia. Sama, ini aslinya: *klik, klik, klik, klik*, berubah terus. Ya. Oke.

**[33:35]**

Ngukurnya: $x_i - \mu_k$, $\mu_k$ adalah *mean value of point* dalam klaster $C_k$, *data point assigned to cluster* $C_k$, ya. Oke. Nah, *illustrate*-nya gimana? Kita punya data mentah yang tidak ada klasternya sama sekali. Di awal ini belum ada. Kemudian disuruh hitung *centroid*-nya berapa.

Ngitung $K$, kan sama tuh KNN: "Kita mau pakai berapa?" Kemarin *statement*-nya: boleh enggak dua? Boleh sih, cuman enggak adil. Kalau tiba-tiba imbang satu-satu, bingung. Sehingga kita geser ke 1, 3, 5, 7, 9, dan seterusnya, dan kita akan cari mana yang paling bagus. Konsep di K-Means sama: $K$ itu menandakan jumlahnya berapa.

Jadi kalau di sini diilustrasikan ada sebuah data sudah dapat *centroid*: kita pakai $K=1$, berarti seluruh data kita bikin satu *centroid*. Nangkap logikanya? Semua data kayak gini, saya cukup bikin satu data. Artinya dari seluruh data yang tersebar, semua data saya *centroid*-nya di sini nih, Pak. Gitu ya. Semua data saya kesebar di mana pun, *centroid*-nya di sini, Pak.

Kalau $K$-nya satu. Pada kenyataannya kan data enggak kayak gitu—yang titik-titiknya begini. Datanya kesebar dari sini dan dari tengah, kiri, kanan. Apakah betul *centroid* dengan $K=1$, *centroid*-nya adalah di sini? Apa betul? Tidak bisa dijawab kalau tidak dibuktikan dengan: $K=3$ gimana, $K=2$ gimana, $K=3$ gimana, $K=4$ gimana... Kalau saya punya 2 $K$, saya taruh di sini *centroid*-nya, sama saya taruh di sini *centroid*-nya...

Kira-kira dari seluruh data yang ada di sekitar saya, saya tuh titiknya akan ke mana? Oh ternyata: "Pak, Bapak itu untuk yang $K=2$, ternyata Bapak itu ini *centroid*-nya ke sini, ini ke sini, ini ke sini..." Ya, dan seterusnya. Ternyata, "Pak, *centroid* Bapak tuh bukan di sini. Di iterasi yang berikutnya, *centroid* Bapak itu pindah ke sini, Pak."

**[35:24]**

Gitu ya, *centroid*-mu tuh pindah ke sini. Kemudian nanti dihitung lagi di iterasi kedua: apakah benar *centroid* yang ini tadi dengan seluruh data dia ada di situ? Gitu ya. "Wah ternyata salah, Pak. Di *loop* ketiga oh dia di sini."

Yang tadinya ini dianggap sebagai masuk ke klaster yang ini, ternyata dia sudah keluar dari klaster: "Oh ternyata dia lebih dekatnya ke sini." Oke, dia ngitung lagi: "Oh ini saya dekat nih, sudah dekat," tiba-tiba *range*-nya pindah, yang datanya pindah ke sini: "Saya lebih dekat sama ini, Pak. Udah enggak *circle* saya, Pak." Gitu, udah pindah *circle* saya. Gitu ya.

Oke. $K=2$ lebih baik, kita bisa dapat kuantifikasi yang agak lebih baik dibandingkan dengan *total variation* dua klaster: satu klaster gimana, dua klaster gimana. Oke.

Sekarang kita lihat lagi $K=3$. Ya, di $K=3$ lebih bervariasi lagi. Klasternya lebih kecil-kecil, lebih kelihatan. Sebenarnya dari awal kita sudah bisa lihat ya: "Udah jelas, Pak. Ini tuh kalau saya masukin $K=1$ ngumpul di tengah—bisa jadi atau dia bergeser lah. $K=2$ berarti ini akan dibagi dua kelompok, akan ada perpecahan di antara mereka," gitu ya. "Yang di tengah nih bisa berantem nih: ini mesti dua kah," gitu ya. Ternyata ketika kita kasih $K=3$, ya sudah, ternyata mereka memang satu *circle* sendiri. Ya, kelihatan datanya. Oke.

**[37:00]**

Tapi kalau $K=4$ gimana, Pak? Kita lihat lagi. $K=3$ tadi... $K=3$ sebenarnya sudah menjelaskan ya? $K=3$ sudah menjelaskan: "Oh sudah lebih baik daripada $K=2$." Ternyata kalau kita naikin lagi $K=4$, oh ternyata bisa lebih simpel lagi, Pak: yang dua data pertama yang biru itu bisa satu klaster, data yang hijau bisa satu klaster, yang oranye bisa satu klaster, yang ungu bisa satu klaster.

Bisa naik lagi? Bisa. Tapi kita lihat juga kadang: "Oh enggak, mentok nih." Sebenarnya kalau ini mau kita naikin bisa aja. Ini masih bisa pecah loh. Tapi untuk menentukan $K$ yang baik itu berapa, sama dengan KNN: seberapa signifikan *error*-nya? Seberapa signifikan perbaikan akurasinya segala macam. Gitu ya. Sehingga ini jatuhnya adalah variasi total dalam setiap klaster adalah semakin kecil dengan $K=3$, ya, variasinya... oh enggak signifikan nih lihat perubahan variasinya:

Satu kedua signifikan ya! Segini perubahannya.
Dua ketiga segini perubahannya.
Ternyata gitu tiga keempat: minimalis! Gitu ya.

**[38:20]**

Nah, inilah muncul yang saya bilang kemarin: *Elbow Method*. Muncul di sini, nah! Dengan menggunakan *Elbow Method*, kita akan lihat variasi $K$ berapa yang memberikan nilai itu... variasi dengan jumlah klaster—reduksinya dengan jumlah klaster. Reduksinya gede, gede, gede, pada saat $K$-nya di berapa: kecil! Berarti sudah tidak signifikan nih. Dengan data yang tadi gitu ya, dengan yang di *slide* tadi: pada saat 3 dia mengurangi—reduksi variasinya besar. Tapi pada saat 4 dia sudah mulai *flat*. Artinya: "Udah Pak, enggak usah pakai 4. Tiga cukup." Dengan data tadi pakai 3 klaster sudah cukup. Maka yang harus diuji itu adalah *elbow plot*-nya. Ya. Ini menentukan parameter.

Sama kayak kemarin saya lagi ngelakuin revisi jurnal. Revisinya adalah: "Tahu dari mana komposisi yang Anda gunakan ini tepat?" Gitu ya *statement*-nya itu ya. Komposisi artinya parameter yang ditanya. Sehingga revisi yang harus dilakukan adalah nge-*breakdown* parameternya. Saya pakai klasifikasi, pakai *seed*. *Seed* 42 hasilnya gimana, *seed* 43 gimana hasil, 44 gimana hasilnya, 45, 46. Saya membandingkan lima *seed*. Dari situ saya akan buktikan bahwa *seed* yang saya pakai yang ini itu adalah yang terbaik. Sama: $K$ berapa yang terbaik?

Jadi kalau pada saat nanti nulis di... misalnya TA-nya pakai *clustering*, gitu ya—biasanya yang bermain dengan *security* ini bisa jadi masuk sini, *anomaly detection* bisa masuk sini, gitu ya—nanti akan ngecek... bisa jadi akan ditanya penguji:
"Kamu pakai *clustering*?"
"Iya, pakai K-Means."
"$K$-nya berapa?"
"Empat, Pak."
"Kenapa empat?"

Ini jawabannya! Kenapa mau pakai $K=4$? Harus berdasarkan ini. Enggak bisa cocoklogi:
"Karena saya biar gampang, Pak."
Wah, mati lu! Enggak boleh ngomong kayak gitu. Ya.
"Karena cocok, Pak. Karena paling cepat, Pak." Gitu ya. "Karena gini..."

Tapi kalau kamu nunjukin:
"Kenapa empat?"
"Karena ini, Pak [menunjukkan grafik *Elbow Method*]."
Sudah!
"Oh gitu ya, berarti data kamu cocoknya di empat."
Sudah, kelar!

Gitu ya, *statement*-nya sesederhana itu. Tapi kalau enggak diuji, ya dipersulit di situ.

**[41:10]**

Oke ya, itu K-Means. Nah ini *step-by-step*-nya. Pertama: memilih jumlah klaster awal $K$ yang ingin dibuat. Sebagai contoh terdapat data dua dimensi. Ini datanya kecil-kecil, jelek banget, enggak berwarna. *Hap, hap, hap, hap.* Udah. Gitu ya. Datanya jelek kan? Oke, maaf.

*Next*, diukur jarak *Euclidean distance*. Ya. Membagi dalam dua klaster. Diukur semuanya, ya. Sehingga nanti akan terbentuk yang kita sebut dengan *centroid*. Ya. Dari semua data tadi, titik tengahnya di mana sih? Sebenarnya gitu. Titik tengah dari data-data ini tuh ada di mana sih?

Kemudian—saya bacain dulu—dari *dataset* yang kita miliki buat *dataset* yang terdekat dengan titik *centroid*. Oh, sori. *Centroid*, kalau di klaster kita memakai $K=2$, kita lempar dulu! Kita lempar dulu datanya. Ya, kita... sori... kita lempar dulu titik *centroid* asal!

Baik, kita mau bikin dua: kita lempar aja dulu dua *centroid*, *random*. Nanti baru dari situ kita hitung: data yang ini—*let's say* tadi ini *centroid*-nya yang pertama—data yang ini seberapa jauh dengan ini? Data yang ini seberapa jauh dengan ini? Terus! Yang di sini juga, semuanya. Sehingga dia akan menentukan: *centroid* yang itu, dia akan arahnya ke mana? *Centroid* yang ini, dia akan arahnya ke mana? Jadi benar-benar mengelompokkan, ya, ini sampai mana. Ya. Oke. Dapat tuh data yang—data *centroid* yang baru, gitu ya.

**[43:00]**

Oke. Kemudian empat: lakukan evaluasi dan tempatkan pusat *centroid* yang baru di—untuk setiap klasternya. Setelah dihitung, digeser *centroid*-nya. Dihitung ulang, digeser *centroid*-nya, gitu ya.

Langkah keempat dalam melakukan perhitungan sesuai algoritma K-Means: mencari titik posisi pusat yang paling sesuai untuk setiap klasternya berdasarkan perhitungan jarak terdekat. Perhitungan jarak masing-masing titik data ke pusat klaster dapat menggunakan *Euclidean distance*. Gitu ya. Jadi ini mengilustrasikan pindah dari 3,26... *yes* berarti ini... ternyata ini pindah ke sini *centroid* barunya. Ya, *centroid* barunya akan pindah, bergeser.

Kemudian... *ah*, ada yang... Dari *dataset* yang kita miliki, diambil jarak *centroid* terdekat sehingga *dataset* tadi menjadi bagian dari klaster tersebut. Jika masih ada data yang berubah kelompok—ini dia tadi yang saya bilang: iteratifnya tuh ada di sini—jika masih ada data yang berubah kelompok, lakukan hitung ulang! Setelah selesai hitung ulang, dicek lagi: datanya ada yang pindah kelompok enggak? "Oh ada!" Hitung ulang lagi! Sehingga *centroid*-nya akan terus *literally* bergeser sampai dia *converge*. Oke. Jika tidak, maka klaster terbentuk dianggap sudah baik.

Langkah terakhir di algoritma K-Means adalah melakukan pengecekan pada titik pusat yang telah ditentukan sebelumnya. Pusat titik terdekat dan masuk ke dalam pusat klaster tersebut. Jika masih ada perpindahan klaster, ah diulang lagi. Oke.

**[44:35]**

Oke, kemudian ini optimasi: jika terlalu sedikit $K$, misalnya 2, pembagian klaster jadi cepat, namun ada informasi yang tersembunyi. Bisa jadi gini: ada yang harusnya dia disuguhkan filmnya film India, katanya karena kita cuman bikin dua klaster... "Wah dia India dan anime misalnya, wah nonton India... India aja deh." Yang animenya enggak dianggap. Padahal ternyata klasternya *let's say* dia klaster orang-orang yang menonton India dan adalah orang-orang yang nonton film TV *series*—anime TV *series* juga sebenarnya ya... ini deh, film Spanyol... gitu. Udah tuh bagi dua aja. Ternyata ada orang satu lagi yang nonton India dan anime. Ternyata kuatan anime, tapi karena dia pernah nonton India dimasukin klasternya ke ini. Itu kalau terjadi $K=2$. Ketika jadi $K=3$, ternyata grup anime muncul! "Oh ternyata orang yang tadi dimasukin ke India dia lebih sering makai yang di anime." Pindah! Pindah klaster, geser ke bawah.

Ternyata ada juga orang yang nonton anime—tadi animenya yang serius sama yang lawak misalnya gitu ya—oh ternyata dari klaster yang di bawah tadi kebagi lagi dua. Mencah lagi, mencah lagi.

Jadi kalau klasternya besar, ada informasi yang *hidden*. Ya. Ada... ada grup yang enggak ketahuan, sebenarnya ini orang ngapain sih? Gitu ya. Tapi kalau terlalu banyak, ngukurnya lama, kemudian juga akan terlalu sulit untuk membuat analisisnya. Ya, jangan-jangan nanti "Wah ketemunya sampai 9 klaster," jadi jelek. Ya, enggak jelas juga sih—bagus, tergantung datanya lah ya, gitu ya.

**[46:35]**

Oke, lanjut. Gitu ya, pakai WCSS. Ini salah satu parameter sih sebenarnya, ya. WCSS: *Within-Cluster Sum of Squares*. Diukur jarak $P_i$ ke $C_1$, $P_i$ ke $C_2$ tambah $P_i$ ke $C_3$, ketemu, gitu ya. Ini saya *skip* saja.

Nah, *in the end* ini dia tadi yang disebut dengan *Elbow Method*. Oke, *elbow* kan? *Elbow*: oh curam, wah landai! Di sini ternyata titik... titik konvergensinya itu di $K=1$ *[maksudnya di titik belok siku grafik]*. Semakin kecil skor WCSS semakin baik. Sumbu X adalah jumlah klaster, sumbu Y adalah skor WCSS. Bisa dilihat bahwa K1 nilai WCSS-nya tinggi, kemudian turun sampai K5, kemudian mulai K6 mulai landai sampai K10 enggak ada perubahan. Sehingga kalau tadi balik lagi: kalau sempro, kalau sidang, ditanya: "Kenapa K-Means-nya sekian?" "Karena sudah dilakukan pengujian dari $K=1$ sampai 10, *elbow*-nya ada di sini."

Ibaratnya kalau di praktikum fisika tuh delta... delta apa sih? Itulah pokoknya ada di penurunan grafik, delta terbaiknya ada di sini, Pak. Delta yang besar. Yang di sini nilainya kecil. Ya? Oke.

**[48:15]**

Alur K-Means: *determine* $K$-nya berapa, *centroid initialization*, kemudian *measure distance*, *assign to the nearest cluster*. Habis dapat klaster baru, dihitung ulang *centroid*-nya. *Literally* sebenarnya ini ngukur ulang ke atas. Ya, makanya yang ini tapi *looping*-nya kayak *measure distance* aja. Karena dia punya *centroid* baru, *distance* masing-masing data seperti apa, apakah terbentuk perpindahan klaster tadi? Kalau iya, hitung lagi! Hitung lagi sampai selesai, ya. Kalau sudah dapat, baru ukur variansnya berapa, dapat optimal result. Selesai. Gitu ya.

*Literally* kalau ini dikerjakan komputer cenderung cepat, karena komputer didesain untuk mengerjakan matematika. Gitu ya, apalagi cuman pangkat-pangkatan. Cuman permasalahannya kalau datamu sejuta, disuruh bikin klaster, ya *takes time* itu ya. Oke.

---

## Sesi 5: *Hierarchical Clustering* (`49:25` – `62:55`)

**[49:25]**

**Dosen:** Lanjut yang kedua: *Hierarchical Clustering*.

*Heatmap* yang kalian bikin enggak ada apa-apanya dibanding ini. Ya. *Heatmap*-nya enggak keluar. Banyak—saking banyaknya enggak kelihatan! Sehingga daripada pusing, ya udah Pak, dari *heatmap*-nya kita bikin *clustering*. Ya. Nah, hierarki ini cocoknya biasanya suka dipakai untuk data yang besar *[dalam konteks merangkum visualisasi heatmap banyak variabel/observasi, sebelum later dibandingkan dengan K-Means untuk jutaan baris]*.

Oke, kita lihat. Ini sih ilustrasinya: nah, misal saya mau mengolah genetik, ya. Saya punya empat gen: empat jenis gen. Masing-masing punya tiga sampel. Sampel satu warnanya seperti ini, sampel dua yang di tengah, sampel tiga yang di kanan.

Kalau gini kan enggak kelihatan, ya? Dari gen 1 sampai gen 4 itu enggak kelihatan variasinya apa, pengelompokannya gimana. Nah, pada saat di sini, kalau kita pakai *hierarchical clustering*, kita kumpulin yang mirip. Kita kumpulin dulu yang mirip, ya.

Sehingga kita eee bisa ngelihat bahwa: "Pak, kayaknya dari gen 1, 2, 3, 4, yang paling mirip itu adalah gen 1 sama gen 3." Enggak mirip sih, cuman paling mirip! Sama-sama berwarna cenderung cokelat, ya. Ini biru, ini apa sih... *peach*, gitu ya. Ini sudah masuk ke warna merah bata—bata merah—sini udah cokelat. Ini sama ini mirip kan? Oke. Kebetulan juga: oh ini sama-sama apa tadi? *Peach*. Yang di sini sama-sama biru. Saya bisa narik *conclusion* dong. Oke, enggak kelihatan *[menunjuk layar/slide]*.

Ya. Saya bisa narik *conclusion*, sebenarnya gen 3 dan gen 1 nih mirip: serupa tapi tak sama. Oke? Saya siapin dulu kan gen 1 dan gen 3-nya. Gen 2 mirip enggak? Enggak, jauh ke mana-mana. Sama gen 4? Enggak mirip, Pak. Jadi kita akan mencocokkan dulu gen 1 dan gen 3 akan kita jadikan satu klaster.

**[51:45]**

Kalau enggak salah *next*-nya... oh belum. Nah, yang di sini. Saya *bypass* ke sini. Ya. Cocok kan? Sama kan? Kita ambil dia, kita deketin. Jadi satu klaster. Oke. Sehingga—coba lihat lagi—yang di sini dan di sini akan jadi satu. Dideketin, dibikin hierarki, dibikin satu klaster. Oke.

Habis itu, gitu ya, kita cek lagi sekarang: benar enggak sih 2 sama 4 tuh cocok? "Oh cocok sih, Pak, tapi yang ini sama yang ini cocok, Pak, yang ini juga sama ini cocok, yang ini enggak, Pak." Tapi paling cocok dibandingin yang lain, kan? "Kayaknya sih iya, soalnya yang ini—1 sama ini—enggak cocok, Pak." Yang ini sama 2, 4 enggak cocok, enggak cocoknya dua. Tapi yang 2 sama 4 enggak cocoknya cuman satu. Berarti *somehow* oh kita boleh kumpulin dulu. Gitu ya, mau dibikin klaster atau tidak, nanti dulu. Gitu ya.

Sehingga *next step*-nya itu adalah: tadi kita udah ngumpulin, "Oh kita deketin, kita jadiin satu klaster." Oke. Kemudian setelah jadi satu klaster, kita ulang bandingin lagi. Apakah yang gen 2 dan 4 tadi masih berlaku atau enggak? Ya. Mari kita lihat.

**[52:55]**

Ternyata klaster satu paling *similar*—di sini ada tulisannya—paling *similar* dengan gen 4. Gen 2 dan... eh, gen 2 paling *similar* dengan 4. Namun perhatikan bahwa kita sedang membandingkan adalah gen 2 dengan klaster 1. Bukan per gen lagi! Jadi tadi yang pertama kita bandingin gen 1 vs 2 vs 3 vs 4. Setelah jadi klaster—jadi klaster 1 dan 3 (atau yang klaster 1 yang isinya gen 1 dan gen 3) vs gen 2 vs gen 4.

Jadi udah nganggapnya klasternya, ya. Baru kita lihat lagi: oh ternyata klasternya dia biru, terus kemudian agak merah-merah dikit, terus kemudian yang satunya biru juga—sama sih sebenarnya, gitu ya. Tapi di sini dianggap, ya contohnya: "Oh klaster 1 itu sama dengan gen 4," gitu ya, paling dekat dengan gen 4. Maka... oh sori, dari sini yang dibandingkan tadi adalah klaster 1: "Oh paling mirip sama ini."

Tapi tentunya akan dibandingkan ya: tetap akan dibandingkan klaster 1 versus gen 2, klaster 1 versus gen 4, gen 2 versus gen 4. Akan dibandingkan semua. Ya, yang mana? Mengecek lagi: benar enggak gen 2 dan gen 4 itu masih yang paling cocok? Gitu ya.

Sehingga di *next step*-nya itu akan... akan: "Oh ternyata benar, Pak! Gen 2 paling cocok sama gen 4. Kalau gitu gen 2 dan gen 4 kita jadikan satu klaster."

Ya, kita jadikan satu klaster, kita sebut dengan namanya klaster 2. Sekarang klaster 2, klaster 1 sudah selesai, Pak. Ujungnya ini akan kita satukan saja, Pak. Gitu ya. Nah, sehingga grafiknya akan dibikin jadi seperti ini [dendrogram] untuk mengklasterisasi: "Saya itu masuk gen berapa sih?" Gitu ya.

Kalau ini... ini udah disusun. Kalau enggak disusun berarti kan 1, 2, 3, 4. Yang ini sama ini digabung, yang ini sama ini digabung. Ini *output* ini sama *output* ini digabung, jadi!

**[55:15]**

Oke. *Hierarchical clustering*. Ya. Ini udah di tengah-tengah nih.

Nah, ada dua. Yang pertama... Oke, yang pertama tadi yang kita bahas dari tadi itu adalah *bottom-up*: *agglomerative*. Jadi dari data yang ada, kita bikin satu pusatnya apa, ya—*agglomerative*—dihitung jadi satu, dihitung jadi satu, dihitung jadi satu dan seterusnya.

Tapi ketika kita membahas yang ada satu lagi *top-down*—*divisive*—dari satu klaster besar dipecah, dipecah, dipecah, dipecah, dipecah. Ya. Baru ternyata yang tadi saya bilang: dinosaurus! Dinosaurus ada yang di darat, ada yang di udara, ada yang di laut. Yang di air... air laut, di darat di udara di laut. *Okay thank you*. Habis itu yang di darat: makan tumbuhan, makan daging. Turun lagi, turun lagi, turun lagi sampai ujungnya cicak. Gitu ya. "Oh ini buaya nih!" Ya, ilustrasinya seperti itulah kira-kira. Oke? Dari *bottom* terus ke atas, ya.

**[56:20]**

Langkah-langkahnya... perlulah ya. Buat setiap data poin dalam *dataset* menjadi sebuah klaster sehingga $N$ data kita memiliki $N$ klaster. Jadi gen 1 sampai gen 4 itu *by default* adalah "Saya punya 4 klaster, Pak." Tapi dari 4 klaster ini: "Oh yang klaster 1 sama 3 tadi mirip, Pak. Saya bikin jadi 1 klaster lagi. Oh ternyata 2 dan 4 jadi 1 klaster lagi. Oh jadi 2." Setelah ini, *next*-nya: "Oh ternyata secara keseluruhan dia mirip, Pak. Klaster 1 dan 2 jadi satu klaster besar." Gitu ya. *Next, next, next* ngumpul.

Oke. Jika *row*-nya ada 500, maka kita dapat 500 klaster. Kemudian cari dua klaster yang paling berdekatan lalu dijadikan satu, kemudian cari dua lagi yang jadi satu, *next* dua lagi jadi satu sampai ujung. Ini saya *skip* aja... boleh sebagai ilustrasi.

Kita mau lihat yang di ini dulu. Nah, *in the end* kira-kira akan jadi seperti ini [dendrogram]. Datamu sejuta untuk klasterkan, diawali dengan sejuta klaster! Mengecil, mengecil, mengecil, mengecil, mengecil selesai. Ini cuman 1.000 nih. Ini 1.000 observasi, ya, 1.000 data. Di-*cluster* ternyata bikin bentuknya jadi seperti ini. Gitu ya. Balik lagi ke atas karena cuman butuh gambar tadi.

**[57:50]**

Oke, *agglomerative*, ya. Pertama kita bikin dulu *dataset*-nya nanti. Datanya tersebar nih, ya, datanya tersebar di sini. Kemudian dari data ini saya akan ngukur paling cocok sama siapa. Kalau bentuknya datanya kayak begini, kita ukur dong *distance*-nya. Bisa enggak kita ukur *distance*-nya kalau gini, ya? Kalau warna tadi kita harus olah lagi, ya.

Oh ternyata, Pak, yang dari 6 data ini, data yang paling dekat itu adalah 2 dan 3. Kita bisa bandingkan 1 ke 2, 1 ke 3, 1 ke 4, 1 ke 5, 1 ke 6; 2 ke 3, 2 ke 4, 2 ke 5, 2 ke 6 (habis); 3-4, 3-5, 3-6; 4-5, 4-6; [5-6]. Dapat semua jarak, kan? Dari situ kita bisa urut: yang mana yang paling dekat? Oh ternyata yang ini, Pak. Dari yang ini ternyata—ah ini udah dikumpulin—satu klaster.

Oke, satu klaster. *Next slide*-nya kita menggabungkan. Satu klaster ini punya *centroid*, ya? Nah, diukur lagi dengan ini, dengan ini, dengan ini, dengan ini, dengan ini. Eh, sori: 1, 2, 3, 4... 5, 6. Nah diukur lagi yang paling dekat sama siapa? Oh ternyata... oh yang ini, Pak! Ternyata di dekat grup kedua, Pak. Sudah dua klaster. Ya. Habis itu kita ukur lagi: yang 2, 3, 4, 5 dekat-dekatan mana? Apakah dia dekat sama ini, dekat sama ini, atau dekat sama ini? Yang ini gimana? Ini apa ini? Yang ini gimana? Ini apa ini? Gitu ya.

Oke. Nah, ternyata yang berikutnya adalah: klaster berikutnya setelah diukur, oh X6! X6 masuk, Pak. Jadi enam. Oke, baru yang ini harusnya... udah ini ke arah yang ini *next*-nya. Setelah itu baru keseluruhan. Jadi kayak bikin pohon mundur.

Ya, *hierarchical*. Hijau, cokelat, ini apa... kuning apa cokelat... merah. Ya. Nah, yang X2 dan X3 ini yang paling puncak. Ya. Yang kalau di-*reverse* dia paling bawah. Ya. Tuh, *in the end* dia satu kesatuan besar. Sama-sama kelihatannya? Iya. Oke, itulah contoh *hierarchical clustering*.

**[60:55]**

Nah, tadi udah lihat datanya ribuan observasi, ribet kan? Oke, sekarang ada yang namanya optimasi. *Somehow* kalau di *Decision Tree* kemarin boleh kita potong: "Pak, saya cuman mau ngambil *tree* sampai ke sekian, *max depth*-nya sekian." 800, anggap ya. 200 ke bawah—sori, 800 sampai ke bawah. Yang di bawah saya potong, Pak! Saya enggak peduli *next*-nya apa, saya cuman berhenti dari besar sampai ke tahapan 800. Selesai.

Sama. Saya cuman mau nganggap sampai sekian klaster aja nih, Pak. Ya, sehingga saya enggak mau—enggak peduli tuh yang di bawah sini saya enggak peduli. Apalagi nih, saya makai satu... tadi ada 6 klaster, diawali 6 klaster. Terus di paling bawah ternyata ini jadi 1, 2, 3, 4. Kalau saya menganggap sampai ke paling bawah empat klaster, ini tuh ngapain sendirian? Ini tuh ngapain sendirian? "Ya udah Pak, saya bikin aja eee empat klaster nih, Pak: 1, 2, 3, 4." Saya motong di situ. Ya. Atau kalau mau lebih jahat lagi potongnya di sini. Walaupun tidak menceritakan apa pun: "Oh dua klaster, Pak, tapi gede isinya." Gitu ya.

Oke, itu kita sebut dengan optimasi. Saya enggak peduli sampai yang receh-receh di dalamnya. Saya cukup pengen cukup sampai 4 saja klasternya, udah cukup. Ya. Tapi tentunya balik lagi: *elbow*-nya tadi gimana? Apakah sesignifikan itu kalau dipecah banyak-banyak atau tidak? Kalau memang signifikan, lanjutkan. Kalau tidak, ya enggak. Gitu ya. Ini ceritanya kalau misalnya di-*cut* sampai ke sini. Oke. Ya. Mau pakai tahapan berapa? Dipotong. Ya, tentu masih oke.

---

## Sesi 6: Algoritma DBSCAN & PCA (`62:55` – `80:05`)

**[62:55]**

**Dosen:** Oke, masuk ke materi terakhir: **DBSCAN**.

DBSCAN kalau tadi bentuknya *spherical*, bentuknya bulat-bulat kalau enggak oval. Kalau DBSCAN bisa begini *[menggambar bentuk tak beraturan/melengkung]*: "Data saya gini bentuknya, Pak. Ini klaster yang pertama, yang klaster kedua yang cacingan punya." Gitu ya, DBSCAN. Cara ngitungnya lucu. Nah.

K-Means, DBSCAN. K-Means cenderung mengelompokkan semua *point* ke dalam beberapa kelompok, dengan kata lain memaksakan. Gitu ya. Ada data yang harusnya *outlier*, enggak punya teman, dipaksa masuk. Kelemahannya K-Means itu.

Di DBSCAN, bisa dibuang! Titik yang abu-abu ini dia enggak punya teman, dia enggak punya tetangga dekat, enggak usah masuk, enggak apa-apa. Ya. Itu *outlier*, saya keluarkan dari klaster saya. Gitu ya. Ternyata dia bukan klaster mana-mana: *outlier*. *Fix* itu *outlier*.

Oke. DBSCAN: *Density-Based Spatial Clustering of Applications with Noise*. Algoritma dasar untuk mengelompokkan basis *density*. Algoritma ini dapat menemukan klaster dalam berbagai bentuk dan ukuran dari sejumlah besar data mengandung *noise* dan *outlier*. *Noise* dalam DBSCAN adalah *point* dengan padatan—nah, kepadatan! Makanya namanya *density-based*. Makanya namanya DBSCAN: *Density-Based Spatial... Scan*-nya enggak tahu ya. Oke. Karena dia yang ngukur padatannya seberapa banyak di situ. "Oh ini tuh karena masih padat, ini tuh kelompok yang ini," gitu ya.

**[64:40]**

Oke, parameter yang diukur adalah jumlah titik minimum, kemudian radius, ya. Kemudian atau parameter dapat dijelaskan dengan baik menggunakan dua konsep: *density reachability* dan *density connectivity*. *Reachability* dalam konsep ini untuk menentukan kepadatan dilakukan dengan menerapkan suatu titik yang dapat dijangkau dengan titik yang lain—dapat dicapai dengan oleh siapa, gitu ya. Kemudian *connectivity* bisa ditentukan dengan titik $P$ dan $Q$ dihubungkan lewat $R, S, T$—berarti nyambung. Ya, masih satu grup dia, nyambung, gitu ya.

Oke, kita lihat. Ini $x$ secara langsung dapat dijangkau kepadatannya—oh ini penjelasan *reachability* dan *connectivity*. Kita lihat bahwa $x$, $x$ ini secara langsung dapat dijangkau kepadatan dari $y$. Nih, dari $y$, dia bisa diukur, tapi tidak sebaliknya.

Oke, kita lihat lagi. Titik $x$ merupakan kerapatan... *density-reachable* dari titik $y$ dan *min points* adalah... jika titik $O$... sama dengan lupa... $x, y$... enggak apa-apalah kalimatnya...

Oh, yang ini *stop* dulu. Ini titik $x$ dan $y$, dapat dicapai secara langsung. Kalau yang di sebelah kiri—ah yang ini nih. He-eh. Dia bisa nyampai, tapi tidak *direct*, dia lewatin beberapa klaster dulu [titik perantara]. Gitu ya, arahnya seperti itu.

**[66:15]**

Oke. Radius: jari-jari untuk area terdekat. Ini titik yang kita amati, dia akan mengukur: "Oh jarak maksimum kita $R$-nya berapa?" Ini ditentukan. "Ada berapa data di sekitar saya?" ya. Dari satu titik ini ada berapa data di sekitar saya.

Oke, dia akan ngukur sini. Kemudian dia harus menentukan *minimum points*-nya berapa. Kalau mau dianggap satu klaster, saya harus memenuhi *minimum points*. Misal dalam satu klaster—eh sori, dalam satu lingkaran sekitar saya, minimal 5!

*Sret!* "Oh tiga, Pak!" Dia bukan titik tengah klaster. "Wah lima... oh tujuh, Pak!" Bisa jadi dia titik tengah. Gitu ya.

Oke. Dia akan ngukur dulu: "Oh ternyata sini 1, 2, 3, 4, 5—di sekitar saya ada 5! Oke, mungkin dia masuk ke dalam sebuah klaster," gitu ya.

Oke. Kemudian tiga jenis titik:
Yang pertama tadi **core**: memenuhi si *minimum points* tadi, gitu ya.
**Border**: *min point*-nya ada, tapi enggak sebanyak itu. Dia masih... "Wah cuman di-detect tiga, Pak." Bisa jadi dia klaster, tapi udah di pinggir-pinggir, jadi enggak ada tetangga lagi, gitu ya.
Kemudian **noise atau outlier**: sekitar dia itu enggak ada siapa-siapa. Beneran enggak ada siapa-siapa, gitu ya.

*Core* adalah titik yang memiliki setidaknya $M$ titik dalam jarak radius $N$ dari diri sendiri. *Border* adalah titik yang memiliki setidaknya satu titik inti [*core point*], ya. Oke. Kemudian *noise*: dia enggak punya titik inti sekitar dia. *Literally* dimiliki kurang dari $M$ titik—kurang dari $M$ titik yang *minimum points* tadi—dalam jarak $N$ diri sendiri, tapi tidak ada *core*-nya di situ. Gitu ya.

**[67:55]**

Yuk, kita lihat *[simulasi step-by-step pada slide]*.

Ditentukan $R$, *epsilon* 2, ya, $R$-nya 2. *Minimum points*-nya 5. Berarti... anggaplah dulu ya, radius jaraknya itu 2, segini 2, *whatever*. Tapi *minimum points*-nya adalah 5.

Maka kita akan *sampling*, ambil satu titik dulu. Saya akan ngukur radiusnya sesuai dengan $R=2$, $\varepsilon=2$ tadi, dan saya akan ngukur: ada 5 enggak di sekitar saya? Kalau minimumnya 5 tercapai, maka dikategorikan sebagai *core*. Oke?

Oke. Dari *core* tadi, saya belok ke sebelah, ke titik-titik yang lainnya: "Oke titiknya A, B, C, D, E. Habis saya ngukur A, oh ternyata B, C, D, E ini tetangga saya."

*Next*, saya akan ngukur B. B saya ukur: "Wah *minimum points* tercapai! Tetangga saya ternyata A, B, C, D, F... A, B di situ, A, C, D, E, F," ya, dapat ya.

Saya ngukur lagi *next*-nya, saya ngukur C. Gitu saya ngukur C: "Wah tetangga saya itu cuman A, B, D, E—4!" Ya, empat. Di antara saya ada dua *core point* tadi. Di sekitar saya tetangga saya tuh minimum—kurang dari batas poin tadi kan—tapi di lingkaran saya masih ada *core*. Berarti C ini bisa jadi sudah di pinggir, sudah mulai di perbatasan, gitu ya, di pinggir. Oke ya? Konsepnya begitu kira-kira, ya.

**[69:30]**

Nah. Langkah satu: ambil poin secara acak, ukur $\varepsilon$-nya 2. *Nah*, ketemu. "Oh ternyata di sekitar saya tetangganya ada 5, $R$-nya 2. Dapat nih, ini klaster saya, ini satu klaster," gitu ya.

Oke, tahapan berikutnya, tadi titik yang ini ya... dari titik yang ini kan. Oke, titik yang itu diukur, kemudian *next*, geser titik lagi, diukur lagi: "Oh ternyata ada tetangga baru nih." Ya, tetangga baru saya punya dapat, kemudian: "Oh ternyata di sekitar saya cuma ada empat. Tapi empat ini saya masih ada di *core point*—ada tetangga saya ada yang *core point*." Maka saya tidak—saya masih masuk ke dalam klaster itu. Tapi saya posisinya mungkin sudah jauh [di pinggir/*border*].

Oke. *Next* lagi, saya ukur lagi. Ternyata yang titik yang ketiga dia bilang di sini: "Saya masih tetanggaan sama yang ini, saya masih tetanggaan sama yang ini, saya masih tetanggaan sama *core point* ini." Sehingga ini tuh masih satu klaster. Gitu ya, masih satu klaster.

Kita lihat: "Oh tetangga saya *minimum points*-nya lewat, Pak—enam! Berarti ini juga masuk *core*." Ya, ini tuh masih masuk *core*: ini *core*, ini *core*, ini tadi bukan *core*. Sehingga ini tuh masih satu... yang sampai sekarang nih di titik yang ini, ini masih satu klaster.

**[71:25]**

Oke. *Next* lagi: tadi udah ke atas, sekarang dia mau ke bawah. Dia ukur lagi... saya balik lagi ke atas... tadi ke atas ke sini kan? Sekarang dia ke bawah.

*Nah*, kita ukur ke bawah. "Oh ternyata di sini masih klaster saya, Pak! Tapi dia cuman punya tetangganya adalah 1, 2, 3, 4. Minimum 5. Tetangga saya empat." Eh ini dianggap—sori, akhirnya masuk ke *border* [atau masih masuk]. Gitu ya.

Oke. *Next*-nya harusnya turun lagi ke bawah. Oh ada! Dia ambil *sample* yang lain. Ya. Terus diukur misalnya yang ini: ternyata dia masih masuk ke *circle* ini. "Wah, dia masih masuk klaster yang sama!" Selesai itu, dia ngukur yang lain.

"Oke saya ngukur ini, Pak. Ternyata saya itu tidak punya tetangga sama sekali!" Persiapan: sini *outlier*, situ *outlier*. Persiapan. Ya, karena belum tahu. Ternyata jangan-jangan ada pencilan.

Ada data satu yang lain: "Di sini saya punya tetangga, tapi bukan minimum—tapi bukan *core*. Apakah saya *outlier*? Mungkin! Jangan-jangan yang ini, karena belum diukur, dia tuh masuk ke sebuah klaster." Jangan-jangan! Ya.

Kemudian kita lihat lagi. Nah, dia ngambil *random* lagi: titik yang ini, ternyata ini dianggap semua klaster. Yang ini harus dihitung! Untuk apa? Untuk memastikan yang ini tuh beneran *outlier* atau bukan. Gitu ya.

Oke. Terus ini... dilakukan semuanya, terus sampai yang titik ini. Di titik ini dia menentukan bahwa dia cuman punya $R$ hanya ada kurang dari 5, tapi dia punya *core* di dalamnya, kalau enggak salah jadi *border*. Ini masuknya ke *border* tadi yang cuman sedikit, ini sebenarnya juga masuknya ke *border*. Gitu ya. Oke.

Sehingga kita *in the end*, kita akan punya klasternya *let's say* kayak gini: yang hitam itu dianggap bukan *core*, yang merah itu dianggapnya masih *core*. Gitu ya. Jadi klasternya sudah kelihatan: dua, Pak!

**[73:35]**

Oh masih ada... masih ada? Nah, di sini.

Dari sini kita bisa lihat bahwa: "Pak, ternyata berdasarkan *density*-nya, berdasarkan kepadatannya, kita punya dua klaster. Klaster pertama ada di sebelah kiri dengan kepadatan 5 *core*, ya, dengan populasinya sekian. Terus yang di sebelah kanan *core*-nya cuman satu, Pak." Gitu ya, *core*-nya kebetulan cuma satu, kemudian tetangganya di sini populasinya 5 kalau enggak salah. Dan satu *outlier*.

Ini kalau dimasukin ke dalam K-Means, yang atas ini dipaksa masuk ini! Dia akan menentukan *centroid* mana yang terdekat sama dia. "Oh yang ini, Pak!" Maka ini akan begini: *centroid*-nya akan pindah ke sini. Gitu ya, kalau kita cerita K-Means. Gitu.

**[74:30]**

Oke, kesimpulan. Sori. Memiliki kemampuan untuk mengelompokkan *dataset* dengan bentuk sembarang. Beda ya kalau tadi di hierarki: walaupun dia bentuknya apa sih, dendrogram ya, hierarki gitu kan—pada saat di-*view*-nya, *point of view*-nya diubah dari atas, bentuknya tetap *spherical* sebenarnya. Tetap melingkar, ngumpulin dua, gitu ya.

Ketika kita pakai K-Means jelas: dia mengumpulkan data berdasarkan lingkaran atau lingkungan—atau bentuk yang mungkin elips atau mungkin apa pun, gitu ya. Tapi ketika kita menggunakan si DBSCAN, kebetulan aja gambarnya begini. Tapi ini berpeluang, Pak, kalau ternyata datanya nyebar dan ternyata harus lebih detail, bisa begini data kita! Yang ini juga bisa cuma gini, Pak.

Persis, *exact* seperti yang gambar di atas tadi. Oke? Serius, bisa seperti itu. Kalau ini berarti kan grupnya gini dia: *clustering*-nya gini, kayak donat! Ini ditambah ini ditambah ini tambah ini. Ya. Dua oval, dua linear, satu *cluster compact*, muncul. Gitu ya. Mantap.

**[75:55]**

Ilustrasi DBSCAN: memiliki kemampuan sekaligus untuk deteksi *noise* atau *outlier*. Tadi kelihatan ya, karena dia ngukur tetangga dia minimum berapa: "Wah enggak punya, Pak!" Berarti dia masuknya ke *outlier*. Tapi kalau dia masih punya tetangga—kalau dia masih punya tetangga tapi sedikit—ini belum tentu *outlier*. Harus dicek data yang lain: jangan-jangan dia tetangganya *core*, ya. Tetangga dia itu masih ada yang *core*, berarti dia *border* dong, bukan *outlier*.

Tapi kalau setelah dicek dia sama-sama ini juga, tidak punya tetangga... ya, jangan-jangan dia *outlier*! Karena minimumnya 5, dia cuman bertiga ngumpul, ya *outlier* bertiga itu. Tapi ketika $R$-nya—si *minimum points*-nya—kurang, ya jadi satu klaster. Oke ya, oke.

Memiliki kecerdasan lebih baik daripada K-Means, ya, karena tadi: dia bisa mendeteksi *outlier*. Kemudian tidak tergantung pada bentuk awal klaster data. Kalau si K-Means lingkaran, dia jelas: masuk *tag* semua melingkari, *range* saya berapa. Kalau ini enggak, dia ngukur aja: "Radius saya berapa?" Bukan bentuk klasternya, radiusnya saja! Bentuk klasternya ngikutin "Oh dia masuk radiusnya segini." Gitu ya.

Oke, kemudian pemilihan parameter $R$ dan *minimum points* masih *debatable*, *based on* praktis setiap individu. Ini yang harus diulik! Kalau tadi *Elbow Method*, yang ini adalah $R$ dan *minimum points*-nya yang diulik. Gitu ya, karena *setting* parameter dan *dataset* itu memengaruhi hasil. Oke ya.

**[78:25]**

Oke, sip-sip. *Clustering*, *clustering*, *dimension reduction*. Ini yang kemarin pakai PCA nih, ya. Jadi PCA itu adalah *dimension reduction*. Dari misal kita punya data 19—waktu itu saya bahas—kita punya data 19, enggak mungkin kita *mapping* dengan mudah. Kita... dimensinya kita kurangin banyak-banyak, sehingga saya mau *mapping* jadi cuman X dan Y saja. Kita gunakan yang namanya salah satunya adalah PCA: *Principal Component Analysis*. Ya, kita mengukur segala macam, kita *reduce* jadi simpel. Oke ya, oke. Tapi dia bukan *clustering* sebenarnya, ya, oke. Masuknya justru lebih ke *dimension reduction*. Oke.

Kalau di K-Means: non-hierarki, gitu ya. Kemudian *disadvantage*-nya: kita butuh $K$-nya berapa, ya. Kemudian kalau di hierarki: kita butuh inisiasi-nya berapa, kalau udah di-*merge* kita enggak bisa balik lagi—masalahnya di situ. *Advantage*-nya: sama-sama mudah diimplementasi; *works well for big data*, kalau yang hierarki bagusnya untuk *small to medium*. Seribu aja tadi udah kelihatan hierarkinya seribet seperti apa. Apalagi sejuta! Apalagi dua juta, tiga juta, lima juta, sepuluh juta! Gitu ya. Kurang cocok kalau kita pakai hierarki. Gitu ya.

Oke, udah, segitu saja!

---

## Sesi 7: Kebijakan KP, Absensi/Dispen & Evaluasi Keras Tubes (`80:05` – `91:56`)

**[80:05]** *[Suasana kelas selesai materi; mahasiswa mulai berbisik dan membereskan barang, dosen membuka laptop untuk absensi]*

*[Percakapan mahasiswa di dekat mikrofon: "Jauh berarti dari sini..." / "Dekat... di depan..." / "14 ribu... ada yang 4 piece, 6 piece 10 ribu... bisa isi 4 sama isi 6..."]*

**Dosen:** Eh, kalian udah KP, ya? KP udah, ya?

**Mahasiswa:** Belum, Pak.

**Dosen:** Belum ada KP? Hah?

**Mahasiswa:** *[Samar]* Dari prodi apa...

**Dosen:** Hah?

**Mahasiswa:** Ada info dari koordinator KP sebelumnya yang biasa menentukan tentang kinerja KP...

**Dosen:** Gitu ya? KP itu mau dilaksanakan dulu tapi SKS-nya diambil belakangan. Kalau sekarang kan semester 6 KP-an, terus kerjain KP, presentasi, harus... harus secepat mungkin biar nilainya bisa masuk, gitu kan? Kalau perlu diirit-irit suruh balik ke sini presentasi karena *offline*. Ada juga kan yang *offline*, ya?

**Mahasiswa:** Iya, Pak.

**Mahasiswa:** Kalau di IF ya, Pak?

**Dosen:** Di IF gitu?

**Mahasiswa:** Iya.

**Dosen:** Kalau kemarin sih isu terakhir itu adalah: KP dulu, nanti SKS-nya diambil di semester 7. Presentasinya bisa panjang. Terserah—terserah nanti tim KP mau dibikinin seperti apa. Jadi enggak mepet-mepet, karena historis yang sekarang itu nilai itu harus ke-*submit* PDDIKTI sebelum tanggal sekian, sedangkan tanggal sekian itu baru berakhir KP! Wah, itu... ambyar.

**[82:35]**

Oke. Rafi Ibrahim! Yang dispen tadi siapa aja sih? Muhammad... Banyak? Hah? Dispen apa? *[melihat surat/daftar dispen]*

Rafi Ibrahim, dispen.
Ferdi Jofan, dispen.
Fernando... dispen.
Marsha Islami, dispen.
Nabila... ada Nabila? *[Mahasiswa lain: "Iya, Pak / Ada."]* Apa? Oh, Nabila...
Faisal Basir... Dispen.
Fahmi Husein... dispen.

*[Percakapan mahasiswa di dekat mikrofon tentang kotak makan/catering: "18... 18 ribu... 18 yang pakai nasi 4 piece... 6 piece... lebih untung yang ini... 2.000 satu biji..."]*

**Dosen:** ...Jeziran?
*[Mahasiswa lain: "Maheswara."]*
**Dosen:** Oh, Maheswara.
Arif? Arif, Arif, Arif? Arif Athala?
**Mahasiswa:** Iya, Arif Athala.
**Dosen:** Desilia?
**Mahasiswa:** Hadir, Pak.
**Dosen:** Reza Erdian Putra...

*[Terdengar suara batuk/berdeham beberapa kali dan obrolan mahasiswa: "Ini strategi... target 19,5..."]*

**Dosen:** Akhirnya ada sesuatu yang positif dalam hidup saya... *foto-foto*... yang menandakan saya sudah tua, gitu ya. Saya khatamin enggak ada yang... *[gumaman]* balik ya... yang mana yang seharusnya...

Reza tadi? Dispen.
Reza ada, Reza dispen.
Irham... hadir? Hadir.

*[Suara batuk]* ...19...
Luthfia?
**Mahasiswa:** Hadir, Pak.
**Dosen:** Hadir.
Nawal? Nawal...

*[Mahasiswa di dekat mikrofon masih berbisik tentang harga dan katering: "...14... udah... bagi enam... lebih untung yang ini... technical meeting... 2.000 satu biji..."]*

**[85:10]**

**Dosen:** *[melanjutkan absen]* ...*[nama kurang terdengar jelas]*... Hadir? Ada, kelas?
Auzia / Fathia Sabila? Hadir.
...[tidak jelas]... saya enggak lihat... pakai kacamata...
Aduh...
Najwan? Dispen.

*[Mahasiswa lain: "Di sana juga."]*
**Dosen:** Di sana juga?
**Mahasiswa:** Iya.

**Dosen:** ...Syahputra? Ada.
Faiz? Ada? Ada. *[Mahasiswa: "Masih di luar."]*
Firdaus Arif? *[Mahasiswa: "Dispen juga, Pak?"]* Dispen?
Fatihudin Al Banjari? *[Mahasiswa: "Di luar, Pak / Ada?"]*
...[tidak jelas]... dispen.
Ronald... *[Mahasiswa: "Hadir, Pak."]*
Dimas Widianto? Hadir.
Amar Zaki? *[Mahasiswa: "Ada / Dispen."]*
Fandy? *[Mahasiswa: "Hadir."]*
Zaki Yusuf? *[Mahasiswa: "Dispen."]*
Naufal... *[Mahasiswa: "Ada, Pak, namanya Naufal."]* Cahya Ramadhana? Hadir?
Atta? Dispen, ya?
**Mahasiswa:** Hadir, Pak. Hadir, Pak.
**Dosen:** Agil? Masih mengaji? Dispen, ya? Dia yang bikin buku *trauma*...
Azmi Muhammad Bakir?
Rahmadhani Siregar? Al Qorni?
**Mahasiswa:** Hadir, Pak.
**Dosen:** Daffa Hermansyah? I Made Marcello? Wayan Sakti? Alif Naufal? Dispen.

Alen?
**Mahasiswa:** Sudah pulang, Pak? *Eh...*
**Dosen:** Alen tuh enggak perlu... enggak perlu jadi asisten di sini kali, ya?
*[Mahasiswa berbisik: "18... harganya sudah pas 12..."]*

**Dosen:** Satrio? Dispen.
Zidan? Zidan ada? Belum datang? Ada yang tahu dia ke mana?
**Mahasiswa:** Zidan kan pertama?
**Dosen:** Yes. Dispen enggak?
**Mahasiswa:** Kurang tahu.

**Dosen:** *[Membaca nama]* ...Lihatin *list* dispen-nya dong! Lihatin ke...

**Mahasiswa:** *[berbisik]* ...bisa... *[lainnya menjawab]* Bisa.

**Dosen:** ...*[nama kurang jelas]*... ada? Ada di luar katanya?
Hafizh Shakti? Enggak ada.
...[nama tidak jelas]... Enggak ada.
Rafif Pasha? Enggak ada.
Tio Ramadhan? Tidak ada.

Oke!

**[88:05]**

*[Percakapan mahasiswa pelan: "Dua minggu depan masuk ke..."]*

**Dosen:** Presentasinya kita lanjut di minggu 14 bagi yang belum dapat jadwal. Kemarin ada yang minta: "Hari Kamis bisa enggak, Pak?" Waktunya tinggal setengah jam. Bisa, cuman mepet banget saya jam 11.00. Tapi... tapi biasanya gini ya: kalau disampaikan yang dispen tapi enggak masuk, ya udah...

Presentasinya yang serius! Definisi yang serius itu adalah: apa yang saya ajarkan di kelas—ataupun yang saya minta selain masuk ke kelas untuk menjelaskan *hands-on* segala macam—itu ditampilkan!

Jadi dalam *slide*—ini saya sudah tiga kelompok—saya tidak menemukan bahwa: "Pak, sudah saya lakukan *impute* data... eee sori, saya sudah mengecek tidak ada data duplikasi." Yang muncul dalam *slide* itu hanya kata-kata saja, tapi tidak ada *screenshot* hasil! "Tidak ada duplikasi." Gitu ya. "Tidak ada data yang di-*impute*, tidak ada *missing data*, tidak ada..." Tapi kali itu cuman presentasinya aja: "Mana buktinya?" "Di laporan, Pak." Gitu ya.

Nah, saya cuma minta yang dilaporkan munculin ke dalam *slide*! Jadi kita nanti enggak se-intens itu bolak-balik buku [laporan]. Ya. *Tap* tiga kali sudah.

*[Mahasiswa tertawa pelan]*

**Dosen:** Yang merasa senyum-senyum berarti merasa aja. Berarti gua ada di situ... *[gumaman pelan mahasiswa: "3.000... 3.000/500 ml..."]*... Jangan senyum! Oke.

**[89:25]**

Kemudian... eee apa ya... dari tiga kelompok yang sudah bisa presentasi—*literally* yang tadi saya bilang—yang saya baru lihat pada saat presentasi, gitu ya: dari tiga yang presentasi itu kurang menceritakan EDA. Gitu ya. Jadi EDA-nya ada, cuman minimalis. Gitu ya. Yang saya... yang saya harapkan tuh digali! "Ternyata, Pak, dari sekian tumpuk, itu fitur-fitur inilah yang penting, Pak." Gitu ya.

Lagi-lagi, saya tidak menyalahkan kalian menggunakan pakai AI. Karena kemarin saya *scrolling*—apa segala macam—di kalangan *data science* itu lomba, ada *nulis paper* lah segala macam, ada kok satu lomba yang pakai AI enggak apa-apa. Jadi *somehow*, ya pakai AI enggak apa-apa, asal tahu apa yang dikerjakan! Ya.

Jangan sampai begitu kalian pakai AI, terus saya tanya... eee *there's a moment of silence*, gitu ya. Nah, itu sudah *men sana in corpore sano* istilahnya... *[tertawa]* Istilah yang diajarkan Pak Agus... *men sana*... pertanyaan saya *men sana*—pertanyaan saya ke sana, jawabannya ke sono! Gitu ya.

Jadi udah tolong disiapkan dengan matang.

**[90:45]**

Jadi saya kasih *spare* waktu karena sudah mepet, dan Tubes 2 saya yang luar biasa entah apa aja—ada aja yang diisi nanti—terpaksa didiskon [waktunya], ditambah sampai ke minggu 14. Tapi ingat: habis minggu 14 *flexible week*, terus balik lagi ke sini, enggak lama ujian kan?

**Mahasiswa:** Iya, Pak.

**Dosen:** Untuk itu, Tubes 2 *harus* kelar! Untuk itu rasanya silakan kosongkan waktu kalian semaksimalnya biar nilai kalian bisa masuk sebelum batas waktu. Oke? *Yes*.

**Mahasiswa:** *[Samar: PDL / PBL masuk enggak, Pak?]*

**Dosen:** Kayaknya sih masuk. Soalnya saya minta rapatnya diundur-undurin. Oke?

Oke. Sampai jumpa dua minggu lagi.

**Mahasiswa:** Terima kasih, Pak.

**[91:56]** *[Suasana kelas bubar, suara kursi dan tas dibereskan, obrolan penutup mahasiswa: "Sudah oke dah enggak..."]*
