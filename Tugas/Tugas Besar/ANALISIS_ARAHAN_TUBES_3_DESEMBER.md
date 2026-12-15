# Analisis Arahan Tugas Besar Data Sains — Berdasarkan Kuliah Pak Surya (3 Desember)

Dokumen ini merangkum **kesimpulan strategis, catatan kritis, daftar periksa (*checklist*) revisi Tubes 1, serta peta jalan pengerjaan Tubes 2** yang disarikan dari rekaman kuliah [Data sains 3 desember.mp3](file:///C:/Users/LENOVO/Documents/Data%20Sains/Materi%20dari%20pak%20Surya/Data%20sains%203%20desember.mp3) ([no_sensor_analisis_dan_transkrip_data_sains_3_desember.md](file:///C:/Users/LENOVO/Documents/Data%20Sains/Materi%20dari%20pak%20Surya/no_sensor_analisis_dan_transkrip_data_sains_3_desember.md)) dan dipetakan langsung terhadap progres kelompok pada [Laporan_Ringkas_Tugas_Besar_Data_Sains.md](file:///C:/Users/LENOVO/Documents/Data%20Sains/Tugas/Tugas%20Besar/Hasil%20jadi/Laporan_Ringkas_Tugas_Besar_Data_Sains.md), [Instruksi.txt](file:///C:/Users/LENOVO/Documents/Data%20Sains/Tugas/Tugas%20Besar/Instruksi.txt), [KONTEKS_AI.md](file:///C:/Users/LENOVO/Documents/Data%20Sains/Tugas/Tugas%20Besar/KONTEKS_AI.md), dan [Link PPT.md](file:///C:/Users/LENOVO/Documents/Data%20Sains/Tugas/Tugas%20Besar/Hasil%20jadi/Link%20PPT.md).

---

## 1. Identitas & Posisi Kelompok Saat Ini

* **Anggota Kelompok:**
  * Maheswara Ariq Athallah (`101032300050`)
  * Muhammad Al Qarnie (`101032330043`)
  * Daffa Hermansyah (`101032330090`)
* **Dataset:** *UK Road Safety Statistics 2025* (`Collision`: 101.525 baris × 44 kolom, `Vehicle`: 183.948 baris × 32 kolom, `Casualty`: 127.883 baris × 23 kolom; hasil akhir pre-processing: `101.525 × 39` kolom).
* **Status Presentasi Tubes 1:** **Belum presentasi.** Berdasarkan keterangan Pak Surya (`00:45`), baru **3 kelompok** yang sudah maju presentasi (*Faiz, Rafi, dan Marsha*).
* **Status Koreksi Laporan Fisik:** Pak Surya menyampaikan (`02:00`) bahwa beliau baru memeriksa laporan kelompok yang sudah presentasi saja, sedangkan laporan kelompok lainnya **belum dikoreksi** dan baru akan diambil serta dicek langsung saat presentasi berlangsung.

---

## 2. Timeline Perkuliahan & Batas Waktu Kritis

Dari pengumuman dosen pada menit `00:00`–`02:58`, `88:05`–`88:30`, dan `90:45`–`91:50`:

| Periode | Agenda & Keputusan Pak Surya | Dampak bagi Kelompok |
| :--- | :--- | :--- |
| **Minggu Depan (~10–12 Des)** | Pak Surya **tidak masuk** karena agenda rapat (EPAK penilaian angka kredit, rapat senat, dll.). Tidak ada libur resmi untuk Tubes. | Gunakan waktu ini untuk **merapikan slide presentasi Tubes 1** sekaligus **mencicil eksperimen Tubes 2 secara paralel**. |
| **Minggu ke-14 (~14–15 Des)** | Masuk kembali untuk membahas materi terakhir (**Evaluasi *Performance***) + melanjutkan presentasi Tubes 1 bagi kelompok yang belum mendapat jadwal. *(Catatan: sempat ada permintaan slot Kamis yang hanya 30 menit, namun mepet pukul 11.00 WIB).* | Kemungkinan besar jadwal presentasi Tubes 1 kelompok kalian jatuh di sini. Pastikan seluruh anggota siap dan slide sudah direvisi. |
| **Setelah Minggu ke-14** | Masuk masa ***Flexible Week*** (mahasiswa diminta cek kepastian di kalender akademik Tel-U / BAA / BPA), lalu segera disusul **masa ujian**. | **Tubes 2 wajib tuntas sebelum batas waktu nilai ujian.** Pak Surya menegaskan agar mahasiswa mengosongkan waktu semaksimal mungkin untuk menuntaskan Tubes 2. |

---

## 3. Hal-Hal Penting dari Pak Surya untuk **Tubes 1**

Pak Surya secara terbuka menceritakan evaluasi dari 3 kelompok pertama yang telah presentasi (termasuk hal-hal yang membuat mereka "dijungkirbalikkan" saat sesi tanya-jawab). Poin-poin berikut wajib menjadi acuan audit sebelum kelompok kalian maju:

### 3.1. Wajib Menampilkan *Screenshot* Bukti Hasil di Dalam *Slide*
* **Teguran Pak Surya (`88:35`):** Pada 3 kelompok awal, isi slide hanya berupa kalimat klaim seperti *"sudah dilakukan impute data"*, *"sudah dicek tidak ada duplikasi"*, atau *"tidak ada missing data"* **tanpa menyertakan tangkapan layar (*screenshot*) hasilnya**. Saat ditanya *"Mana buktinya?"*, mahasiswa menjawab *"Di laporan, Pak"*. Pak Surya meminta bukti tersebut dimunculkan langsung di slide agar beliau tidak perlu bolak-balik membuka buku laporan.
* **Tindakan pada Slide Canva ([Link PPT.md](file:///C:/Users/LENOVO/Documents/Data%20Sains/Tugas/Tugas%20Besar/Hasil%20jadi/Link%20PPT.md)):**
  Pastikan setiap langkah pre-processing dari [Tugas_Besar_Data_Sains.ipynb](file:///C:/Users/LENOVO/Documents/Data%20Sains/Tugas/Tugas%20Besar/Hasil%20jadi/Tugas_Besar_Data_Sains.ipynb) dan [Laporan_Ringkas_Tugas_Besar_Data_Sains.md](file:///C:/Users/LENOVO/Documents/Data%20Sains/Tugas/Tugas%20Besar/Hasil%20jadi/Laporan_Ringkas_Tugas_Besar_Data_Sains.md) memiliki **screenshot output kode/tabel** di slide:
  1. Verifikasi ukuran tabel awal (`Collision`, `Vehicle`, `Casualty`) & hasil penggabungan `101.525 × 16`.
  2. Bukti cek duplikasi = `0` baris ganda pada `collision_index`.
  3. Bukti konversi kode `-1` menjadi `NaN`, validasi rentang nilai (`speed_limit` 1–70 mph, `avg_driver_age` 10–105 tahun, pembersihan 4 baris `urban_or_rural_area` berkode `3`), serta bukti penghapusan `age_of_vehicle` (`100%` bernilai `-1`).
  4. Bukti tabel/output imputasi Median (`avg_engine_cc` = `1.560 cc`, `avg_driver_age` = `40 tahun`) dan Modus (`road_surface_conditions`, `light_conditions`, `urban_or_rural_area` = kode `1`) hingga `missing values = 0`.
  5. Bukti sebelum vs. sesudah `OneHotEncoder` (5 fitur nominal berubah menjadi 28 kolom biner; total akhir `101.525 × 39` kolom).

### 3.2. EDA Jangan Minimalis — Gali Fitur yang Paling Penting
* **Teguran Pak Surya (`89:25`):** Tiga kelompok sebelumnya dinilai *"kurang menceritakan EDA"* (EDA ada, namun minimalis). Ekspektasi beliau adalah mahasiswa mampu **menggali dan menyimpulkan fitur penting**, seperti: *"Ternyata, Pak, dari sekian tumpuk data, fitur-fitur inilah yang penting, Pak."*
* **Fokus Narasi EDA Kelompok Kalian:**
  Jangan sekadar membacakan angka grafik. Tonjolkan temuan kunci dari laporan kalian:
  * **Pola dominan & target:** Mayoritas kasus adalah *Slight* (`73,76%`), *Serious* (`24,81%`), dan *Fatal* (`1,43%`) — menunjukkan **ketimpangan kelas (*class imbalance*)** yang sangat relevan untuk tahap pemodelan Tubes 2.
  * **Faktor waktu & jalan:** Puncak kejadian di hari Jumat (`16.811` kasus) dan pukul `17:00` (`8.877` kasus), dominan di perkotaan (`66,14%`) dan batas kecepatan `30 mph` (`48,93%`).
  * **Korelasi terkuat & pemilihan fitur korelasi:** Tekankan mengapa hanya 11 fitur numerik/ordinal yang masuk korelasi (mengapa `collision_index`, teks/tanggal, dan `road_type` nominal dikeluarkan) serta soroti 3 korelasi utama: `speed_limit` vs `urban_or_rural_area` (`+0,67`), `weather_conditions` vs `road_surface_conditions` (`+0,43`), dan `light_conditions` vs `hour` (`+0,21`).
  * **Justifikasi mempertahankan *outlier*:** Jelaskan mengapa 6 fitur numerik dengan outlier IQR (seperti `18.208` kasus/`17,93%` pada `number_of_casualties` dengan Q1=Q3=1, hingga 142 korban bus dan 17 kendaraan tabrakan beruntun) **dipertahankan** karena merupakan kejadian nyata di lapangan.

### 3.3. Jaga Batas Ruang Lingkup Sesuai Materi Kelas
* **Teguran Pak Surya (`02:10`):** Kelompok yang mengerjakan melampaui batasan materi malah memancing pertanyaan ke mana-mana. Presentasikan seluruh tahapan yang dibahas di kelas (termasuk materi *hands-on*), dan **jangan memaksakan teknik yang tidak sesuai tipe data** (*"kalau enggak ada ngolah image, ngapain ngolah image"*).
* Keputusan laporan kalian yang **tidak** melakukan *Image Segmentation* serta membatasi Tubes 1 sampai tahap *One-Hot Encoding* (`101.525 × 39` kolom) sudah tepat dan selaras dengan [Instruksi.txt](file:///C:/Users/LENOVO/Documents/Data%20Sains/Tugas/Tugas%20Besar/Instruksi.txt).

### 3.4. Kebijakan Penggunaan AI: Boleh, Asal Paham Isi & Alasan Teknis
* **Pernyataan Pak Surya (`89:55`):** Beliau **tidak menyalahkan mahasiswa memakai AI**, selama mahasiswa benar-benar memahami apa yang dikerjakan. Beliau memperingatkan keras terjadinya *moment of silence* atau jawaban melenceng saat diuji lisan (*"men sana in corpore sano — pertanyaan saya ke sana, jawabannya ke sono"*).
* **Simulasi Pertanyaan Kunci untuk Dikuasai Bertiga (Maheswara, Al Qorni, Daffa):**
  1. *Mengapa dari 99 kolom hanya dipilih 15 parameter utama?* (Karena kolom `*_historic`, `age_of_vehicle`, `special_conditions_at_site` 86%–100% kosong/`-1`; `enhanced_severity_collision` & `age_band_of_driver` redundan/bocor target; `lsoa` & `generic_make_model` kardinalitas terlalu tinggi/spesifik).
  2. *Mengapa tabel `Casualty` tidak di-merge ke dataset final?* (Agar setiap baris tetap merepresentasikan 1 kejadian unik `101.525` baris tanpa duplikasi penghitungan kecelakaan berkorban banyak, karena total korban & keparahan sudah terwakili oleh `number_of_casualties` dan `collision_severity`).
  3. *Mengapa imputasi memakai Median & Modus, bukan Mean?* (Karena fitur numerik memiliki *outlier* ekstrem yang dipertahankan — seperti kapasitas mesin hingga `48.000 cc` — sehingga Median lebih tahan/*robust* dibanding Mean).
  4. *Mengapa `collision_severity` tidak ikut di-One-Hot Encoding?* (Karena bertipe ordinal `1=Fatal, 2=Serious, 3=Slight` sekaligus menjadi variabel target `y`).
  5. *Mengapa `road_type` tidak dimasukkan ke heatmap korelasi padahal nilainya angka?* (Karena angkanya sekadar kode kategori nominal, bukan urutan numerik besar-kecil).

---

## 4. Hal-Hal Penting dari Pak Surya untuk **Tubes 2**

Pak Surya meminta mahasiswa **segera mencicil Tubes 2 secara paralel** (`01:58`, `03:05`–`04:05`, `90:45`–`91:15`) dengan ketentuan utama sebagai berikut:

### 4.1. Alur Wajib: Komparasi Metode $\to$ Evaluasi $\to$ *Deploy* 1 Metode Terbaik
1. **Bandingkan Beberapa Metode (*Modeling*):**
   * Pak Surya mencontohkan alur: *"Pak, saya memakai metode A, B, C, D, E. Saya ketemu nih, Pak, ternyata metode D yang paling bagus."*
   * Dengan dataset hasil Tubes 1 (`101.525 × 39` kolom) yang memiliki variabel target `collision_severity` (klasifikasi 3 kelas: *Fatal, Serious, Slight*), metode *Supervised Classification* yang relevan merujuk kuliah sebelumnya ([no sensor-transkrip_kuliah_machine_learning_klasifikasi.md](file:///C:/Users/LENOVO/Documents/Data%20Sains/no%20sensor-transkrip_kuliah_machine_learning_klasifikasi.md)) antara lain: **K-Nearest Neighbors (KNN)**, **Decision Tree**, **Random Forest**, **Naive Bayes**, dan **SVM** (atau pendekatan lain bila diperlukan).
2. **Validasi Pemilihan Hyperparameter Secara Ilmiah (Bukan Cocoklogi):**
   * Dari pembahasan kuliah 3 Desember mengenai *Elbow Method* (`39:15`–`41:00`), tuning $\varepsilon/\text{MinPts}$ DBSCAN (`77:50`), dan pengalaman revisi jurnal (`seed 42–46`), Pak Surya menekankan bahwa setiap pemilihan parameter (misal nilai `K`, `seed`, `max_depth`, `C`, dll.) **wajib punya dasar eksperimen/grafik pembuktian**, tidak boleh dijawab *"biar gampang"* atau *"paling cepat"*.
3. **Pengukuran *Performance* Harus Sesuai Jenis Masalahnya (Materi Minggu ke-14):**
   * Pak Surya memperingatkan (`03:40`) agar mahasiswa **tidak salah memilih metrik evaluasi**: jangan mengukur **klasifikasi** dengan metrik *error* regresi, dan jangan mengukur **prediksi** dengan *Silhouette Index* (metrik *clustering*). Wajib melakukan *cross-check* ke **paper/literatur** untuk memastikan parameter evaluasi yang digunakan sah.
   * Untuk kasus klasifikasi `collision_severity` (*imbalanced multi-class*), siapkan evaluasi berbasis **Confusion Matrix**, **Accuracy**, **Precision**, **Recall**, **F1-Score** (macro/weighted & per kelas agar performa pada kelas minoritas `Fatal` `1,43%` ikut terlihat jelas).
4. **Deployment Hanya untuk 1 Metode Terbaik (Belajar Mandiri):**
   * Dari metode A–E yang diuji, **cukup *deploy* metode terbaik saja** (misalnya metode `D`) ke dalam aplikasi yang bisa dijalankan — bebas memilih **Web App, Mobile App, atau Desktop App** (`03:20`).
   * Pak Surya menegaskan bahwa **materi teknis *deployment* tidak akan diajarkan di kelas**, sehingga kelompok perlu menyiapkannya secara mandiri (misal menyimpan model terbaik ke `.pkl`/`.joblib` lalu membungkusnya dengan antarmuka web sederhana seperti Streamlit/Flask/FastAPI atau desktop/mobile app).

---

## 5. Rencana Kerja Rekomendasi untuk Tim

| Tahap | Target Waktu | Aksi Konkret |
| :--- | :--- | :--- |
| **1. Audit & Revisi Slide Tubes 1** | Segera (Minggu ini) | Periksa semua 18 slide Canva pada [Link PPT.md](file:///C:/Users/LENOVO/Documents/Data%20Sains/Tugas/Tugas%20Besar/Hasil%20jadi/Link%20PPT.md); pastikan **screenshot bukti pre-processing** tampil di slide dan narasi **EDA fitur penting** ditonjolkan. |
| **2. Latihan Tanya-Jawab Internal** | Sebelum Minggu ke-14 | Simulasikan pertanyaan lisan antar 3 anggota kelompok menggunakan daftar 5 pertanyaan di Bagian 3.4 agar tidak ada *moment of silence*. |
| **3. Eksperimen Model & Parameter (Tubes 2)** | Paralel mulai sekarang | Buat notebook Tubes 2 memakai dataset bersih `101.525 × 39`; latih dan bandingkan minimal 3–5 algoritma klasifikasi lengkap dengan pengujian hyperparameter & metrik evaluasi (siapkan penyesuaian setelah kuliah *Performance* Minggu ke-14). |
| **4. Implementasi *Deployment* (Tubes 2)** | Minggu ke-14 s.d. *Flexible Week* | Ekspor model terbaik dan bangun aplikasi antarmuka prediksi (*Web / Mobile / Desktop*) sebelum masa ujian dimulai. |
