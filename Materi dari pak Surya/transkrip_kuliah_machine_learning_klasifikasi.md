# Catatan Kuliah Machine Learning: Klasifikasi (*Classification*)

## 1. Pengantar Supervised Learning & Klasifikasi

Klasifikasi termasuk ke dalam kategori ***Supervised Learning*** karena memiliki target atau tujuan yang jelas (terdapat variabel bebas dan variabel tak bebas di dalam *dataset*). Jika pada pertemuan sebelumnya dibahas mengenai **Regresi**, hari ini fokus utamanya adalah **Klasifikasi**.

### Pengertian Klasifikasi
Secara pengertian dalam *machine learning* dan statistik:
> *Classification is the problem of identifying to which of a set of categories a new observation belongs.*

Artinya, terdapat suatu masalah yang dikendalikan oleh variabel-variabel bebas, lalu sistem bertugas menentukan masalah tersebut masuk ke dalam **kategori** atau **kelas** apa.

### Contoh Kasus Klasifikasi
* **Urusan Kemahasiswaan:** Pelanggaran mahasiswa (mencontek, tawuran, narkoba) diklasifikasikan ke dalam kelas: *Rendah*, *Sedang*, atau *Tinggi*.
* **Kesehatan / Medis:** Diagnosis pasien berdasarkan tekanan darah, tinggi badan, usia, dan gejala untuk menentukan masuk kategori *Stroke / Tidak* atau *Diabetes / Tidak*.
* **Filter Email:** Menentukan apakah email yang masuk adalah *Spam* atau *Not Spam* (misalnya email broadcast/berulang otomatis masuk folder spam; jika salah sasaran, pengguna bisa melakukan *re-labeling* dengan melaporkannya sebagai *Not Spam*).
* **Contoh Lainnya:** Jenis kelamin (Laki-laki/Perempuan), kelompok usia (Anak-anak, Dewasa, Orang Tua), efisiensi bahan bakar mobil (Boros/Tidak).

### Mengubah Data Kontinu Menjadi Kelas (*Pseudo-Class*)
Bagaimana jika data targetnya berupa angka kontinu seperti harga rumah/tanah atau durasi perbaikan ATM (misal $0$ sampai $240$ menit)?
* Secara langsung, data kontinu lebih tepat menggunakan **Regresi**.
* Namun, jika ingin menggunakan **Klasifikasi**, data kontinu tersebut harus dikelompokkan terlebih dahulu menjadi kategori atau *pseudo-class* (misalnya: harga *Mahal* vs *Murah*, atau membagi $240$ menit menjadi $6$ kelas waktu).

### Prediksi (*Prediction/Forecasting*) vs Inferensi (*Inference*)
* **Prediksi (*Prediction / Forecasting*):** Memperkirakan suatu nilai di masa depan yang kita sendiri belum tahu kebenarannya (datanya belum terjadi). Contoh: Memprediksi suhu atau harga saham jam 2 siang nanti.
* **Inferensi (*Inference*):** Mengambil kesimpulan dari data yang sudah ada saat ini. Dalam penelitian atau tugas akhir, sering kali kita melakukan inferensi pada data uji (*testing*) yang sebenarnya sudah memiliki kunci jawaban (*ground truth*) untuk mengukur tingkat akurasi dan *error* model.

---

## 2. Klasifikasi vs Clustering

Terdapat garis tipis antara klasifikasi, *clustering*, dan *forecasting*. Beberapa contoh penerapan klasifikasi di dunia nyata antara lain *handwriting recognition*, *web search engine*, *biological classification*, dan *credit score* (menentukan apakah seseorang layak diberi kredit / sanggup bayar atau tidak).

**Perbedaan Utama:**
* **Klasifikasi (*Supervised*):** Mengelompokkan data ke dalam kategori/kelas yang sudah jelas labelnya (misal: Sakit vs Tidak Sakit, Mahal vs Murah).
* **Clustering (*Unsupervised*):** Mengelompokkan data yang memiliki kemiripan agar berkumpul di satu tempat, tetapi belum tentu jelas label/kategorinya (seperti klaster perumahan yang berisi berbagai profil penghuni).

---

## 3. K-Nearest Neighbors (KNN)

### Konsep Dasar
KNN adalah algoritma yang sangat sederhana. Jika kita memiliki sebaran data yang sudah berlabel, lalu muncul satu titik data baru ($x$), KNN akan menentukan kelas data baru tersebut dengan cara melihat **tetangga terdekatnya** (*majority vote*).

* Jika $K = 1$: Hanya melihat 1 tetangga terdekat. Rentan terhadap *noise* (seperti *copy-paste*).
* Jika $K = 2$: Berpotensi **ambigu** (seri, misal 1 positif dan 1 negatif).
* Jika $K = 3$: Mulai jelas karena jumlahnya ganjil, sehingga bisa dilakukan *voting*.

**Aturan Pemilihan $K$:**
* Gunakan angka **ganjil** ($3, 5, 7, 9, 11, \dots$) agar tidak terjadi hasil seri saat *voting*.
* Jika $K$ terlalu kecil, model terlalu sensitif terhadap *noise*. Jika $K$ terlalu besar, hasil akan makin bias/menyebar.
* Untuk mencari $K$ yang paling optimal pada dataset besar, lakukan pengujian berbagai nilai $K$ dan plot grafiknya (mirip *Elbow Method*). Pilih nilai $K$ di mana akurasi naik curam lalu mulai melandai (*flat*) atau turun.

### Sifat *Lazy Learner* & Perhitungan Jarak
KNN disebut ***Lazy Learner*** karena tidak membangun model secara eksplisit (tidak ada proses *training* yang berat). Ia hanya menghitung jarak data baru ke seluruh data latih menggunakan ***Euclidean Distance*** (rumus Pythagoras):

$$z = \sqrt{(x' - x_0)^2 + (y' - y_0)^2}$$

### Contoh Kasus Perhitungan Manual KNN
Diketahui 4 data latih dengan atribut $(x, y)$ dan kelas (*Bad* / *Good*):
* $P_1(7, 7) \rightarrow$ **Bad**
* $P_2(7, 4) \rightarrow$ **Bad**
* $P_3(3, 4) \rightarrow$ **Good**
* $P_4(1, 4) \rightarrow$ **Good**

**Pertanyaan:** Data uji $P_5(3, 7)$ masuk ke kelas mana jika menggunakan $K = 3$?

**Perhitungan Jarak ke $P_5(3, 7)$:**
1. Jarak ke $P_1(7, 7) = \sqrt{(7-3)^2 + (7-7)^2} = \sqrt{16} = 4$ *(Bad)*
2. Jarak ke $P_2(7, 4) = \sqrt{(7-3)^2 + (4-7)^2} = \sqrt{16 + 9} = \sqrt{25} = 5$ *(Bad)*
3. Jarak ke $P_3(3, 4) = \sqrt{(3-3)^2 + (4-7)^2} = \sqrt{9} = 3$ *(Good)*
4. Jarak ke $P_4(1, 4) = \sqrt{(1-3)^2 + (4-7)^2} = \sqrt{4 + 9} = \sqrt{13} \approx 3,6$ *(Good)*

**Hasil ($K = 3$):**
Tiga tetangga terdekat adalah $P_3$ (jarak $3$, Good), $P_4$ (jarak $3,6$, Good), dan $P_1$ (jarak $4$, Bad).
Karena mayoritasnya adalah **Good** ($2$ Good vs $1$ Bad), maka $P_5$ diklasifikasikan sebagai **Good**.

---

## 4. Decision Tree (Pohon Keputusan)

### Konsep Dasar
Decision Tree bekerja dengan cara membuat pohon keputusan berdasarkan fitur/parameter yang ada. Contohnya, keputusan membeli suatu barang berdasarkan fitur: *Kebutuhan Primer*, *Sudah Gajian*, dan *Harga Barang*. Beberapa algoritma populer di dalamnya antara lain ID3, C4.5, dan CART.

### Pengukuran dengan Gini Index (*Gini Impurity*)
Untuk menentukan fitur mana yang paling penting untuk dijadikan ***Root Node*** (akar pohon), salah satu caranya adalah menghitung **Gini Index**:

$$\text{Gini} = 1 - \sum P_i^2$$

Fitur dengan nilai **Gini Index terkecil** akan dipilih sebagai *Root Node*.

**Contoh Perhitungan Gini Index (Keputusan Beli / Tidak Beli):**
Misalkan terdapat $7$ data transaksi:
1. **Kebutuhan Primer:**
   * *Iya* ($4$ data: $1$ beli, $3$ tidak): $\text{Gini} = 1 - \left(\frac{1}{4}\right)^2 - \left(\frac{3}{4}\right)^2 = 1 - \frac{1}{16} - \frac{9}{16} = \frac{6}{16} = 0,375$
   * *Tidak* ($3$ data: $2$ beli, $1$ tidak): $\text{Gini} = 1 - \left(\frac{2}{3}\right)^2 - \left(\frac{1}{3}\right)^2 = 1 - \frac{4}{9} - \frac{1}{9} = \frac{4}{9} \approx 0,444$
   * **Total Gini Kebutuhan Primer:** $\left(\frac{4}{7} \times 0,375\right) + \left(\frac{3}{7} \times 0,444\right) \approx 0,40$
2. **Sudah Gajian:**
   * Dilakukan perhitungan serupa $\rightarrow$ **Total Gini $\approx 0,20$** (karena saat belum gajian, tidak pernah beli, sehingga Gini = $0$).
3. **Harga Barang (Data Kontinu):**
   * Karena berupa angka kontinu, data harus didiskritisasi terlebih dahulu (misal dipecah di angka $< \text{Rp}15.000$ dan $\ge \text{Rp}15.000$ berdasarkan nilai tengah/pecahan terbaik) $\rightarrow$ **Total Gini $\approx 0,34$**.

**Kesimpulan:** Karena *Sudah Gajian* memiliki Gini Index terkecil ($0,20$), maka *Sudah Gajian* menjadi ***Root Node***. Proses ini diulang untuk cabang-cabang berikutnya (internal node) hingga semua data terklasifikasi.

### Kelebihan & Kekurangan Decision Tree
* **Kelebihan:** Sangat cepat, murah secara komputasi (*inexpensive*), mudah diinterpretasi pada dataset kecil.
* **Kekurangan:** Sangat rentan terhadap ***Overfitting*** (model sangat bagus pada data latih, tetapi performanya buruk saat menghadapi data baru).

---

## 5. Random Forest

### Konsep Dasar
Random Forest hadir untuk mengatasi kelemahan *overfitting* pada Decision Tree. Cara kerjanya adalah dengan mengambil sampel acak dari data, membangun banyak *Decision Tree* (menjadi sebuah *Forest*), lalu menggabungkan hasil prediksi dari masing-masing pohon menggunakan ***Majority Vote*** (suara terbanyak).

### Contoh Implementasi
* *Pose Estimation* pada game (seperti sensor Kinect) untuk memprediksi posisi tulang/gerakan tubuh pemain secara *real-time*.

### Kelebihan & Kekurangan
* **Kelebihan:** Mampu menangani variabel input dalam jumlah besar, mudah mengidentifikasi fitur yang paling penting, dan sangat efektif meredam ***overfitting***.
* **Kekurangan:** Proses komputasi relatif lebih lambat dibandingkan satu Decision Tree tunggal.

---

## 6. Naive Bayes

### Konsep Dasar
Naive Bayes didasarkan pada teori probabilitas (**Teorema Bayes**), yaitu menghitung peluang terjadinya suatu kelas $A$ jika diketahui kondisi/fitur $B$:

$$P(A|B) = \frac{P(B|A) \cdot P(A)}{P(B)}$$

Jika terdapat banyak fitur ($B, C, D, \dots$), Naive Bayes mengasumsikan bahwa setiap variabel bebas bersifat saling **independen** (tidak saling memengaruhi), sehingga peluang gabungannya cukup dikalikan satu per satu:

$$P(A|B, C, D) \propto P(B|A) \cdot P(C|A) \cdot P(D|A) \cdot P(A)$$

### Contoh Kasus: *Play Tennis*
Diketahui dataset dengan fitur *Outlook*, *Temperature*, *Humidity*, dan *Wind* untuk menentukan kelas *Play Tennis* (*Yes* atau *No*).
Misalkan ada data baru:
* *Outlook* = Sunny
* *Temperature* = Cool
* *Humidity* = High
* *Wind* = Strong

**Langkah Perhitungan:**
1. Hitung peluang masing-masing fitur terhadap kelas **Yes** (dari total $9$ data Yes), lalu kalikan semuanya:
   $$P(\text{Yes}|\text{Data}) \propto \frac{2}{9} \times \frac{3}{9} \times \frac{3}{9} \times \frac{3}{9} \times P(\text{Yes}) \approx 0,0053$$
2. Hitung peluang masing-masing fitur terhadap kelas **No** (dari total $5$ data No), lalu kalikan semuanya:
   $$P(\text{No}|\text{Data}) \propto \frac{3}{5} \times \frac{1}{5} \times \frac{4}{5} \times \frac{3}{5} \times P(\text{No}) \approx 0,0206$$

**Keputusan (MAP - *Maximum A Posteriori*):**
Pilih kelas yang memiliki probabilitas terbesar. Karena $P(\text{No}) > P(\text{Yes})$, maka hasil inferensinya adalah **No** (tidak bermain tenis).

*Catatan: Syarat utama Naive Bayes adalah variabel bebasnya harus independen. Jika antar variabel saling bergantung (misal suhu dan kelembapan), performanya bisa terpengaruh.*

---

## 7. Support Vector Machine (SVM)

### Konsep Dasar
Jika KNN tidak peduli apakah data bisa dipisahkan dengan garis atau tidak, **SVM** justru bertujuan mencari sebuah garis (pada 2 dimensi) atau bidang pemisah (***Hyperplane*** pada 3 dimensi ke atas) terbaik yang dapat memisahkan dua kelompok data.

* Garis pemisah terbaik adalah garis yang memiliki **margin** (jarak ke titik data terdekat dari masing-masing kelas) **maksimum**.
* Persamaan garisnya berbentuk $wx + b$.
* **Pengaruh Parameter $C$:** Mengatur toleransi terhadap data yang melewati batas margin. Jika nilai $C$ terlalu kecil, garis batas bisa menabrak banyak data; jika $C$ diperbesar, margin mengecil sehingga *error* pada data latih berkurang.

---

## 8. Penutup & Informasi Perkuliahan
* **Materi Selanjutnya:** *Clustering* (DBSCAN / *Density-Based*) dan evaluasi performa model (*Performance*).
* **Info Jadwal:** Minggu depan (tanggal 26) bertepatan dengan jadwal Akreditasi Internasional. Jika akreditasi selesai tanggal 25, kuliah tetap masuk seperti biasa; jika belum, akan dilakukan belajar mandiri (dengan materi/video).
* **Administrasi:** Absensi pertemuan minggu ke-10 dan pengumpulan tugas.