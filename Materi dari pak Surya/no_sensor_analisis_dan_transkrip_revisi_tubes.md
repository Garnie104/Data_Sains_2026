# Analisis Mendalam & Transkrip Lengkap Tanpa Sensor — Kritik & Revisi Tubes 1 oleh Pak Surya

> **Catatan Dokumen:** Dokumen ini berisi **analisis mendalam** (pemetaan poin revisi terhadap laporan & kode program, arahan teknis perbaikan, serta info pengumpulan revisi) dan **transkrip lengkap tanpa sensor (*uncensored verbatim*)** dari rekaman audio diskusi pasca-presentasi bersama **Dr. Surya Michrandi Nasution, S.T., M.T. (Pak Surya)**. Kata atau nama yang terdengar samar di audio ditandai apa adanya dengan `[terdengar: ...]`.

---

## Metadata Rekaman

| Atribut | Keterangan |
| :--- | :--- |
| **File Sumber** | [Revisi laporan data sains.mp3.mpeg](file:///C:/Users/LENOVO/Documents/Data%20Sains/Materi%20dari%20pak%20Surya/Revisi%20laporan%20data%20sains.mp3.mpeg) |
| **Durasi Total** | `02 menit 06 detik` |
| **Ukuran File** | `3.038.976 byte` (`~2,90 MiB`) |
| **Dosen Pengampu** | Dr. Surya Michrandi Nasution, S.T., M.T. (Pak Surya) |
| **Konteks** | Evaluasi langsung (*review* laporan cetak & hasil presentasi Tubes 1) setelah kelompok mempresentasikan Tugas Besar |

---

# BAGIAN I: ANALISIS MENDALAM KRITIK & ARAHAN REVISI

## 1. Status Umum Tugas Besar Anda
Pak Surya menilai fondasi laporan Anda **sudah bagus dan mayoritas aman**:
- *"Ini oke."* (saat meninjau bagian korelasi/heatmap).
- *"Saya rasa sisanya udah nggak terlalu bermasalah."* (untuk keseluruhan alur Struktur Data, EDA awal, dan Pre-processing).
- Untuk revisi yang diminta, Pak Surya bahkan menyebut sifatnya *"minor sih, nggak terlalu [berat]"*, dan **tidak perlu presentasi ulang** — cukup mengumpulkan hasil revisi *hardcopy* pada hari Jumat.

---

## 2. Pemetaan 3 Poin Kritik & Revisi Teknis

### Poin 1 (`00:00 – 00:15`) — Variasi Grafik Outlier (Tidak Harus Keempatnya Boxplot)
- **Ucapan Pak Surya:** *"Yang bukan pencilan satu atau dua doang. Tiga, empat, lima, enam, tujuh udah pencilan... Jadi ya, revisinya salah satunya boleh tuh diganti, nggak semuanya harus boxplot empat-empatnya, yang lain boleh."*
- **Analisis Konteks pada Laporan/Notebook Anda:**
  Pada `Gambar 3` (`3_eda_boxplot_outlier.png`), Anda menampilkan **4 Boxplot sekaligus** (`number_of_vehicles`, `number_of_casualties`, `age_of_driver`, `engine_capacity_cc`).
  - Pada **`number_of_vehicles`** (kotak biru `1–2`, garis pagar di `3`, sisanya `4..17` jadi titik outlier) dan **`number_of_casualties`** (kotak mengempis jadi garis tipis di angka `1`, semua `2..142` jadi titik outlier), bentuk boxplot-nya kurang informatif karena datanya bersifat **diskrit dan sangat miring ke kanan**.
  - Di sisi lain, pada `age_of_driver` (dan `engine_capacity_cc`), kotak dan sebaran *boxplot*-nya masih terbaca jelas.
- **Saran Perbaikan:**
  Pertahankan *Boxplot* untuk fitur kontinu/rentang lebar (`age_of_driver`, `engine_capacity_cc` atau skala log), dan **ganti/variasikan** tampilan untuk fitur jumlah diskrit (`number_of_vehicles`, `number_of_casualties`) dengan visualisasi lain yang lebih komunikatif memperlihatkan "ekor panjang" pencilannya—misalnya **Histogram / Bar Chart distribusi frekuensi** atau **Scatter / Strip Plot** dengan garis batas atas IQR (`upper bound`).

---

### Poin 2 (`00:16 – 00:29`) — Tambahkan *Feature Importance* untuk Melengkapi Heatmap Korelasi
- **Ucapan Pak Surya:** *"Ini oke. Kalau diganti—ditambah sama Feature Importance... kan beda ya? Ini kan baru si heatmap-nya doang kan? Nah, kalau Feature Importance gimana? Apakah dia bisa menyebutkan apa yang—fitur apa yang paling penting? Gitu ya."*
- **Analisis Konteks pada Laporan/Notebook Anda:**
  Pada `Bab 2.3` (`Gambar 4` Heatmap Korelasi), Anda baru menampilkan **korelasi linier Pearson berpasangan (`11 × 11`)**. Kelemahannya:
  1. Korelasi Pearson ke target `collision_severity` sangat kecil (`≤ 0,09`), sehingga heatmap belum menjawab tegas **"dari 15/38 fitur ini, fitur mana yang paling berpengaruh menentukan tingkat keparahan?"**
  2. Ingat materi kuliah Pak Surya sendiri di [Week 5 - SMC.pdf](file:///C:/Users/LENOVO/Documents/Data%20Sains/Materi%20dari%20pak%20Surya/Week%205%20-%20SMC.pdf) (halaman `31–34`) serta referensi Colab kelas: materi **Matriks Korelasi Heatmap** memang berpasangan langsung dengan **Feature Importance** (`ExtraTreesClassifier` / `RandomForestClassifier` / `SelectKBest`).
  3. Ini juga menjawab langsung penekanan Pak Surya di kuliah 3 Desember: *"Ternyata, Pak, dari sekian tumpuk, itu fitur-fitur inilah yang penting, Pak."*
- **Saran Perbaikan:**
  Tambahkan **1 sub-bagian + 1 grafik *Bar Chart Feature Importance*** (misalnya memakai `RandomForestClassifier` / `ExtraTreesClassifier` pada data bersih `df_final` terhadap target `collision_severity`, *hanya sebagai alat ukur peringkat kepentingan fitur di EDA/Seleksi Fitur*) dan tuliskan peringkat **top fitur paling berpengaruh** secara eksplisit. *(Jelaskan juga di laporan bahwa ini dipakai untuk pemeringkatan relevansi fitur, bukan pemodelan/prediksi akhir UAS).*

---

### Poin 3 (`00:33 – 01:25`) — Gambar / Visualisasi *Before vs After One-Hot Encoding* (Wajib!)
- **Ucapan Pak Surya:**
  - *"Paling itu tadi tuh: gambar One-Hot Encoding nggak ada di sini."*
  - *"Cerita tentang One-Hot Encoding berarti kan bisa kamu bikin: tabelnya begini, terus diubah jadi begini, total sekian... Si gambarnya yang nggak ada."*
  - *"Yang definisi ini nih, kan masih tersirat nih di sini nih... Tampak lebih enak lihat ini daripada ini. Ini tidak memberikan visualisasi apa-apa. Jadi benar-benar harus dibaca."*
  - *"Dengan kamu melengkapi One-Hot Encoding: awalnya gini, dari tabelnya begini... kemudian diubah jadi begini tabelnya. Itu minor sih..."*
- **Analisis Konteks pada Laporan Anda:**
  Pada `Bab 3.4 One-Hot Encoding` di [Laporan_Ringkas_Tugas_Besar_Data_Sains.md](file:///c:/Users/LENOVO/Documents/Data%20Sains/Tugas/Tugas%20Besar/Hasil%20jadi/Laporan_Ringkas_Tugas_Besar_Data_Sains.md#L107-L118), seluruh bagian sebelumnya (`Bab 2.1`, `2.2`, `2.3`) memiliki gambar grafik besar (`Gambar 1` s.d. `Gambar 4`), sedangkan `Bab 3.4` hanya berupa **paragraf teks + tabel ringkasan kategori**. Akibatnya, pembaca harus membaca teks untuk membayangkan bagaimana tabel `16` kolom berubah menjadi `39` kolom biner `0/1`.
- **Saran Perbaikan:**
  Buat dan sisipkan **Gambar 5 (Visualisasi Transformasi *One-Hot Encoding*)** beresolusi `300 DPI` ke dalam `.ipynb` dan Laporan Ringkas, yang menampilkan secara visual berdampingan / atas-bawah:
  - **Sebelum OHE (`101.525 × 16`):** cuplikan 3–5 baris nyata kolom awal (`road_type`, `weather_conditions`, `light_conditions`, `road_surface_conditions`, `urban_or_rural_area` berbentuk teks/kode tunggal),
  - **Panah proses `OneHotEncoder` (`-5` kolom asal, `+28` kolom biner)**,
  - **Sesudah OHE (`101.525 × 39`):** cuplikan kolom biner hasil pemecahan bernilai **`0` / `1`** (dengan penekanan warna pada sel bernilai `1` agar langsung terbaca tanpa harus mengeja teks!).
  *(Sekaligus cek kata/angka yang Pak Surya tanya di `00:57` — pastikan definisi istilah dan angka seperti jumlah data/kolom tertulis eksplisit di keterangan gambar atau teks).*

---

## 3. Logistik Pengumpulan Revisi & Jadwal Kelas (`01:26 – 02:06`)
1. **Pengumpulan Revisi:** Cukup kumpulkan **revisi *hardcopy* pada hari Jumat** (`"Pokoknya hari Jumat aja"`), tidak ada presentasi ulang.
2. **Penitipan Berkas:** Ditaruh/dititipkan ke staf prodi/admin di ruangan tersebut (`[terdengar: Mbak Zita / Sinta]`), dengan **cover laporan tetap disertakan** (`"cover-nya wajib ikut ya"`).
3. **Jadwal Kuliah Esok Hari (`01:41 – 01:55`):** Kemungkinan tetap ada kelas, namun berpotensi **terlambat atau dimajukan** karena Pak Surya menjadi wali/bertugas di **acara pameran** pada esok hari.

---
---

# BAGIAN II: TRANSKRIP DETAIL TANPA SENSOR (`00:00` – `02:06`)

> **Konvensi Penulisan:**
> - `[MM:SS]` menunjukkan penanda waktu pada file audio asli.
> - `*[...]*` menandai konteks suara ruangan, pembalikan kertas laporan, atau bagian samar.

---

**[00:00]**

**Pak Surya:** Yang bukan pencilan satu atau dua doang. Tiga, empat, lima, enam, tujuh udah pencilan. Gitu ya.

**[00:07]**

Jadi ya, revisinya salah satunya boleh tuh diganti, nggak semuanya harus *boxplot* empat-empatnya, yang lain boleh.

**[00:15]**

Ini oke. Kalau diganti—ditambah sama *Feature Importance*... kan beda ya? Ini kan baru si *heatmap*-nya doang kan? Nah, kalau *Feature Importance* gimana? Apakah dia bisa menyebutkan apa yang—fitur apa yang paling penting? Gitu ya.

**[00:29]**

Saya rasa sisanya udah nggak terlalu bermasalah. Paling itu tadi tuh: gambar *One-Hot Encoding* nggak ada di sini.

**[00:37]** *[Suara membalik halaman kertas laporan]*

**[00:40]**

**Pak Surya:** Nah, cerita tentang *One-Hot Encoding* berarti kan bisa kamu bikin: tabelnya begini, terus diubah jadi begini, total sekian. Gitu ya.

**Mahasiswa:** Siap, Pak. Siap.

**Pak Surya:** Nah, si gambarnya yang nggak ada. Gitu aja.

**[00:53]**

Yang definisi ini nih, kan masih tersirat nih di sini nih... gitu ya. `[terdengar: Seribu / Struktur]` ini disebut nggak? Sebut ya? Oke.

**[01:01]**

Tampak lebih enak lihat ini daripada ini. Ini tidak menceritakan apa-apa—*[langsung meralat]* bukan nggak menceritakan apa-apa—tidak memberikan visualisasi apa-apa. Jadi benar-benar harus dibaca. Oh ya.

**[01:11]**

Nah, dengan kamu melengkapi *One-Hot Encoding*: awalnya gini, dari tabelnya begini... gitu ya, atau tabel ini yang pengaruh, isinya pilihannya ini, kemudian diubah jadi begini tabelnya. Ya. Itu minor sih, nggak terlalu... ya.

**[01:26]**

Oke. `[terdengar: Jumat]` aman?

**Mahasiswa:** Aman. `[terdengar: Revisi / Presentasi lagi atau langsung...]`

**Pak Surya:** `[terdengar: Hardcopy-nya / Cover-nya]` wajib ikut ya.

**Mahasiswa:** Di jam berapa, Pak?

**Pak Surya:** Pokoknya hari Jumat aja.

**Mahasiswa:** Di sini, Pak?

**Pak Surya:** Iya. Tinggal taruh aja, titip ke `[terdengar: Mbak Zita / Sinta]`.

**Mahasiswa:** Iya, siap.

**[01:41]**

**Mahasiswa:** Besok ada kelas nggak, Pak?

**Pak Surya:** Harusnya sih ada. Harusnya ada. Kan ada itu juga ya, besok saya itu jadi wali satu... ada pameran, kan?

**Mahasiswa:** Hooh...

**Pak Surya:** Ya. Nggak tahu telat, nggak tahu dicepetin nanti kelasnya.

**[01:57]**

**Mahasiswa 1:** Terima kasih, Pak.  
**Mahasiswa 2:** Makasih, Pak.

**[01:59]** *[Suara langkah menjauh dan bisikan pelan mahasiswa di dekat mikrofon]*

**Mahasiswa:** Hm? Apa lagi?  
**Mahasiswa:** Iya. `[gumaman pelan tidak jelas: "...Jumat bersiap... ke..."]`

**[02:06]** *[Rekaman berakhir]*
