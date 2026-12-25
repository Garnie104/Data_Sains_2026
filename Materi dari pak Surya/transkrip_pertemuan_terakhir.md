# Analisis Lengkap, Pemetaan Slide & Transkrip Tersinkronisasi — Pertemuan Terakhir Data Sains (Minggu 14)

> **Status Dokumen:** Transkrip verbatim lengkap tanpa sensor yang telah **diperbaiki typo ASR-nya**, **dipulihkan 90,5 detik pembuka yang sebelumnya hilang** (dari audio internal video MP4), **disinkronkan penuh ke timeline video rekaman (`00:00 – 60:52`)**, serta **dipetakan langsung ke 48 slide PPT (`Week 11 - SMC`)** hasil tangkapan layar video.

---

## Metadata Rekaman & Tautan Berkas

| Atribut | Keterangan |
| :--- | :--- |
| **Video Rekaman Utama** | [Pertemuan terakhir minggu 14 2026.12.17 - 09.38.59.01.mp4](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/Pertemuan%20terakhir%20minggu%2014%202026.12.17%20-%2009.38.59.01.mp4) (`3440×1440`, `30 fps`, durasi **`60:52`** / `3.652,33 detik`) |
| **Subtitle Tersinkronisasi** | [Pertemuan terakhir minggu 14 2026.12.17 - 09.38.59.01.srt](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/Pertemuan%20terakhir%20minggu%2014%202026.12.17%20-%2009.38.59.01.srt) *(otomatis terbaca di VLC / MPV / media player)* |
| **PDF Kumpulan Slide PPT** | [Week 11 - SMC (PPT Pertemuan 14 - Evaluasi Model).pdf](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/Week%2011%20-%20SMC%20(PPT%20Pertemuan%2014%20-%20Evaluasi%20Model).pdf) (`48 halaman` — Slide 2 s.d. 49 dari 49, resolusi `1920×1080`) |
| **Folder Gambar Slide** | [slides_pertemuan_14/](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14) (`48` file PNG bersih `1920×1080`) |
| **Audio Sumber Transkrip Lama** | [dsa_last_audio.mp3](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/dsa_last_audio.mp3) (durasi `59:28` / `3.567,80 detik`) |
| **Offset Sinkronisasi** | **`dsa_last_audio.mp3` dimulai pada `t_video = +01:30,5` (`90,5 detik`)** (korelasi amplop `0,75–0,86` sepanjang rekaman; drift akhir `-0,3 detik` di menit 55). Bagian `00:00 – 01:30,5` dipulihkan langsung dari track audio MP4 (dikuatkan `+18 dB + dynaudnorm`). |
| **Tanggal & Dosen** | Kamis, **17 Desember 2026** — Dr. Surya Michrandi Nasution, S.T., M.T. (Pak Surya) |
| **Judul Deck PPT** | `Week 11 - SMC` (*Evaluasi Performa Model*: Klasifikasi, Regresi, Clustering, Seleksi Model & Ablation Study) |

> **Catatan Slide 1 (Cover):** Rekaman video dimulai langsung saat PowerPoint sudah menampilkan **Slide 2 of 49**. Slide 1 hanya tampak sebagai *thumbnail* kecil di panel kiri PowerPoint, sehingga PDF berisi **48 halaman utuh** (`Slide 2` s.d. `Slide 49`).

---

# BAGIAN I: ANALISIS MENDALAM & PEMETAAN SLIDE PPT

## 1. Peta Lengkap Slide PPT `Week 11 - SMC` terhadap Video MP4

Tanda `*` berarti Pak Surya sempat bolak-balik kembali ke slide tersebut di tengah penjelasan (misalnya kembali ke Slide 4 *Confusion Matrix* saat membahas Presisi & Recall).

| Slide | Timestamp Video | Judul Slide | Ringkasan Isi / Rumus Utama |
| :---: | :---: | :--- | :--- |
| **2/49** | `00:00 – 00:56` | [EVALUASI MODEL UNTUK KLASIFIKASI](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_02_evaluasi_model_klasifikasi.png) | Definisi pengukuran performa & 4 kriteria dasar: Akurasi, Presisi, Recall, F1-Score. |
| **3/49** | `00:57 – 02:05` | [PERBANDINGAN AKURAT DAN PRESISI](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_03_perbandingan_akurat_dan_presisi.png) | Analogi 4 target *bullseye*: presisi+/akurasi-, presisi-/akurasi+, presisi-/akurasi-, presisi+/akurasi+. |
| **4/49** | `02:06 – 03:20*` | [CONFUSION MATRIX](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_04_confusion_matrix.png) | Tabel Actual vs Predicted (TP, FN, FP, TN) beserta definisi *Type I* & *Type II error*. |
| **5/49** | `03:21 – 04:23` | [ILUSTRASI (Pregnancy Test Meme)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_05_ilustrasi_confusion_matrix.png) | Ilustrasi visual TP, TN, FP (*Type I*), dan FN (*Type II*) dengan kasus ibu hamil & bapak-bapak. |
| **6/49** | `04:24 – 06:02` | [AKURASI](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_06_akurasi.png) | Rumus `ACC = (TP+TN)/(TP+TN+FP+FN)`; peringatan jangan pakai akurasi pada *imbalanced class*. |
| **7/49** | `06:03 – 08:59*` | [PRESISI](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_07_presisi.png) | Rumus `Prec = TP/(TP+FP)`; prinsip 'jangan menghukum orang tak bersalah'; kapan tidak memakai presisi. |
| **8/49** | `09:00 – 11:38*` | [RECALL](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_08_recall.png) | Rumus `Rec = TP/(TP+FN)`; prinsip 'ambil sebanyak-banyaknya jangan sampai lolos'; contoh kebocoran air. |
| **9/49** | `11:39 – 12:05` | [INTERPRETASI METRIK RECALL - PRECISION](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_09_interpretasi_recall_precision.png) | 4 kombinasi: *Low/Low*, *High Recall/Low Precision*, *Low Recall/High Precision*, *High/High*. |
| **10/49** | `12:06 – 12:29` | [Low Recall, Low Precision](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_10_low_recall_low_precision.png) | Diagram lingkaran: model buruk, FN dan FP keduanya besar. |
| **11/49** | `12:30 – 12:44` | [High Recall, Low Precision](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_11_high_recall_low_precision.png) | Diagram: mayoritas positif terdeteksi (FN rendah), namun FP tinggi. |
| **12/49** | `12:45 – 12:59` | [Low Recall, High Precision](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_12_low_recall_high_precision.png) | Diagram: banyak positif terlewat (FN besar), tapi prediksi positif hampir selalu benar. |
| **13/49** | `13:00 – 13:41` | [High Recall, High Precision](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_13_high_recall_high_precision.png) | Diagram target ideal: FP & FN rendah, TP & TN tinggi. |
| **14/49** | `13:42 – 14:53*` | [F1-SCORE](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_14_f1_score.png) | Harmonic mean antara presisi & recall: `F1 = 2 × (P·R)/(P+R)`; contoh deteksi plagiarisme. |
| **15/49** | `14:57 – 15:56` | [HARMONIC MEAN](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_15_harmonic_mean.png) | Perbandingan Arithmetic vs Harmonic Mean pada `(P=1, R=0)` → HM=0 dan `(P=0.2, R=0.8)` → HM=0.32. |
| **16/49** | `15:57 – 17:23` | [ARITMATIK VS HARMONIK MEAN](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_16_aritmatik_vs_harmonik_mean.png) | Analogi pembelian topi: Harmonic Mean condong ke populasi terbanyak (`11,80`). |
| **17/49** | `17:24 – 18:20*` | [F-SCORE (Pertanyaan Kasus Fraud)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_17_f_score_kasus_fraud.png) | Pertanyaan: deteksi *fraud* lebih condong ke Precision atau Recall? |
| **18/49** | `18:21 – 19:41` | [F-SCORE (Solusi F2 / F10)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_18_f_score_solusi_f2.png) | Skala `Fβ`: Precision ↔ `F0.5` ↔ `F1` ↔ `F2` ↔ `F10` ↔ Recall (fraud condong ke Recall). |
| **19/49** | `19:42 – 20:20` | [APA BEDA Fβ-SCORE?](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_19_apa_beda_fn_score.png) | Rumus umum `Fβ = (1+β²)·(P·R)/(β²·P+R)` untuk mengatur bobot Precision vs Recall. |
| **20/49** | `20:21 – 21:23` | [Rumus F1, F0.5, dan F2-Score](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_20_rumus_f1_f05_f2_score.png) | Perbandingan bobot `β=1` (seimbang), `β=0.5` (spam), `β=2` (diagnosis penyakit serius / keselamatan). |
| **21/49** | `21:24 – 24:26*` | [AUC-ROC (Definisi & Rumus)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_21_auc_roc_definisi_dan_rumus.png) | Definisi `TPR = TP/(TP+FN)` (sumbu y) dan `FPR = FP/(FP+TN)` (sumbu x) di semua *threshold*. |
| **22/49** | `24:33 – 25:35` | [AUC-ROC (Interpretasi Kurva)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_22_auc_roc_interpretasi_kurva.png) | AUC=1.0 sempurna, AUC=0.5 acak, AUC<0.5 buruk; luas bidang di bawah kurva. |
| **23/49** | `25:36 – 26:05` | [ROC VS AKURASI](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_23_roc_vs_akurasi.png) | ROC-AUC menggambarkan semua *threshold*, akurasi hanya satu *threshold*. |
| **24/49** | `26:06 – 26:26` | [PR-ROC (Precision-Recall Curve)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_24_pr_roc_precision_recall_curve.png) | Plot Precision vs Recall; cocok untuk kelas minoritas yang sangat kecil. |
| **25/49** | `26:27 – 27:53` | [METRIC UNTUK IMBALANCED DATASET](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_25_metrik_untuk_imbalanced_dataset.png) | Diagram keputusan *Machine Learning Mastery*: kapan memilih Accuracy, G-Mean, F1, F0.5, F2, Brier, PR-AUC, ROC-AUC. |
| **26/49** | `27:54 – 31:41` | [CROSS VALIDATION](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_26_cross_validation.png) | Ilustrasi 5-Fold Cross-Validation & rata-rata skor untuk mengurangi varians & *overfitting*. |
| **27/49** | `31:42 – 32:50` | [EVALUASI MODEL UNTUK REGRESI (Pengantar)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_27_evaluasi_model_regresi_pengantar.png) | Target kontinu (bilangan riil): evaluasi berbasis jarak kesalahan (*error*) terhadap garis model. |
| **28/49** | `32:51 – 33:14` | [EVALUASI MODEL UNTUK REGRESI (Daftar Metrik)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_28_evaluasi_model_regresi_daftar_metrik.png) | MAE, RAE, MSE, RSE, RMSE, MAPE, MPE, dan R². |
| **29/49** | `33:15 – 34:11*` | [MEAN ABSOLUTE ERROR (MAE)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_29_mean_absolute_error_mae.png) | Rumus `MAE = (1/n)Σ|yi - ŷi|`; satuan sama dengan data asli, semakin kecil semakin baik. |
| **30/49** | `34:12 – 34:41` | [RELATIVE ABSOLUTE ERROR (RAE)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_30_relative_absolute_error_rae.png) | Rasio kesalahan absolut model dibanding baseline rata-rata. |
| **31/49** | `34:42 – 35:08*` | [MEAN SQUARED ERROR (MSE)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_31_mean_squared_error_mse.png) | Rumus `MSE = (1/n)Σ(yi - ŷi)²`; penalti besar untuk error besar / *outlier*. |
| **32/49** | `35:09 – 35:14` | [RELATIVE SQUARED ERROR (RSE)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_32_relative_squared_error_rse.png) | Rasio kuadrat kesalahan model dibanding baseline rata-rata. |
| **33/49** | `35:15 – 35:47*` | [ROOT MEAN SQUARED ERROR (RMSE)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_33_root_mean_squared_error_rmse.png) | Akar dari MSE; kembali ke satuan asli namun tetap sensitif *outlier*. |
| **34/49** | `36:15 – 36:32` | [MEAN ABSOLUTE PERCENTAGE ERROR (MAPE)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_34_mean_absolute_percentage_error_mape.png) | Rata-rata persentase kesalahan absolut (%). |
| **35/49** | `36:33 – 36:38` | [MEAN PERCENTAGE ERROR (MPE)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_35_mean_percentage_error_mpe.png) | Persentase kesalahan bertanda (bisa menunjukkan bias *over/underestimate*). |
| **36/49** | `36:39 – 37:23` | [R-squared (R²)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_36_r_squared.png) | Proporsi variansi data yang dijelaskan model (mendekati 1 semakin baik). |
| **37/49** | `37:24 – 37:56` | [PERBEDAAN ERROR: Absolut vs Kuadrat](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_37_perbedaan_error_mae_mse_rmse.png) | Perbandingan bobot penalti & sensitivitas *outlier* antara MAE, MSE, dan RMSE. |
| **38/49** | `37:57 – 38:23` | [PERBEDAAN ERROR: Relatif vs Baseline](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_38_perbedaan_error_baseline_rae_rse_r2.png) | RAE/RSE < 1 lebih baik dari rata-rata; R² bisa bernilai negatif. |
| **39/49** | `38:24 – 38:59` | [PERBEDAAN ERROR: MAPE vs MPE](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_39_perbedaan_error_mape_vs_mpe.png) | MPE ≈ 0 belum tentu bagus karena error `+` dan `-` saling meniadakan; bermasalah bila `y = 0`. |
| **40/49** | `39:00 – 39:47*` | [EVALUASI MODEL UNTUK CLUSTERING](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_40_evaluasi_model_clustering.png) | Unsupervised (tanpa label): Silhouette Coefficient, Rand Index, Mutual Information, C-H, Davies-Bouldin, Dunn. |
| **41/49** | `39:48 – 40:20` | [SILHOUETTE COEFFICIENT (Rumus)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_41_silhouette_coefficient_rumus.png) | `s = (b - a) / max(a, b)`, rentang `-1` (salah), `0` (overlap), `+1` (terpisah & padat). |
| **42/49** | `40:21 – 40:56` | [SILHOUETTE COEFFICIENT (Ilustrasi)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_42_silhouette_coefficient_ilustrasi.png) | Ilustrasi jarak intra-klaster `a(i)` dan klaster tetangga terdekat `b(i)`. |
| **43/49** | `40:57 – 41:14` | [SILHOUETTE COEFFICIENT (Ideal vs Worst)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_43_silhouette_coefficient_ideal_worst.png) | Kasus ideal `s(i) = +1` vs kasus terburuk `s(i) = -1`. |
| **44/49** | `41:15 – 41:20` | [CONTOH PERHITUNGAN SILHOUETTE (1)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_44_contoh_perhitungan_silhouette_1.png) | Langkah hitung jarak `a` dan `b` untuk 4 titik (Klaster 1: A,B; Klaster 2: C,D). |
| **45/49** | `41:21 – 41:26` | [CONTOH PERHITUNGAN SILHOUETTE (2)](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_45_contoh_perhitungan_silhouette_2.png) | Nilai akhir: A = 0,80 (terbaik), B = 0,625, C = 0,667, D = 0,545 (terendah). |
| **46/49** | `41:27 – 43:53*` | [SELEKSI MODEL](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_46_seleksi_model.png) | Alur *Raw Data → Pre-processing → Candidate Models → Chosen Model → Application (Deployment)*. |
| **47/49** | `43:54 – 45:05` | [MEMBANDINGKAN MODEL](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_47_membandingkan_model.png) | Tabel uji komparasi Model 1 (`6/10 = 60%`) vs Model 2 (`5/10 = 50%`) pada data uji yang sama. |
| **48/49** | `45:06 – 47:47*` | [ABLATION STUDY](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_48_ablation_study.png) | Eksperimen menghapus/mengganti komponen (jumlah fitur, jumlah model ensemble) untuk mengukur dampak performa. |
| **49/49** | `47:48 – 51:11` | [KESIMPULAN](file:///c:/Users/daffa/Documents/semester%207/Data%20Sains%20Kecelakaan/Materi%20dari%20pak%20Surya/slides_pertemuan_14/slide_49_kesimpulan.png) | 5 poin penutup: metrik sesuai metode, Cross-Validation, bandingkan model, *deploy* model terpilih, selesai. |

## 2. Rangkuman Materi Teknis Inti (Sinkron Slide + Penjelasan Dosen)

### A. Evaluasi Model Klasifikasi (Slide 2–26)
1. **Akurat vs. Presisi (*Bullseye* — Slide 3):** Target ideal adalah **akurat + presisi** (tepat di tengah dan mengumpul rapat).
2. **Confusion Matrix (Slide 4–5):** Menyajikan `TP`, `TN`, `FP` (*Type I Error*), dan `FN` (*Type II Error*).
3. **Akurasi (Slide 6):** `ACC = (TP + TN) / (TP + TN + FP + FN)`. **Peringatan keras:** jangan mengandalkan akurasi saja jika distribusi kelas tidak seimbang (*imbalanced class*).
4. **Presisi vs. Recall (Slide 7–13):**
   - **Presisi** (`TP / (TP + FP)`): fokus *jangan menghukum orang tak bersalah* (meminimalkan `FP`, contoh: filter *spam* email agar email penting tidak masuk spam).
   - **Recall / Sensitivity** (`TP / (TP + FN)`): fokus *ambil sebanyak-banyaknya jangan sampai ada yang lolos* (meminimalkan `FN`, contoh: deteksi *fraud*, kebocoran air, diagnosis penyakit serius, kecelakaan **Fatal**).
5. **Harmonic Mean & Keluarga $F_\beta$-Score (Slide 14–20):**
   - `F_β = (1 + β²) · (Presisi · Recall) / (β² · Presisi + Recall)` (menggunakan *harmonic mean* agar nilai ekstrem rendah ikut menjatuhkan skor akhir, berbeda dengan *arithmetic mean*).
   - `F0.5` (`β = 0.5`): bobot **Presisi > Recall** (cocok untuk *spam*).
   - `F1` (`β = 1`): bobot **Presisi = Recall** (seimbang).
   - `F2` (`β = 2`, atau bahkan `F10`): bobot **Recall > Presisi** (cocok untuk kasus kritis/fatal seperti *fraud*, penyakit berat, dan kelas **Fatal `1,43%`** pada dataset UK Road Safety 2025!).
6. **Metrik Lanjutan: MCC, ROC-AUC & PR-AUC (Slide 21–24):**
   - **MCC (*Matthews Correlation Coefficient*):** disebut Pak Surya sebagai alternatif kuat pada data tabular.
   - **ROC-AUC:** memplot `TPR` (= Recall) vs `FPR = FP / (FP + TN)` pada seluruh *threshold* (`AUC = 1,0` sempurna / hati-hati *overfitting*, `0,5` tebakan acak, `< 0,5` buruk).
   - **PR-AUC (*Precision-Recall Curve*):** lebih informatif saat kelas minoritas sangat kecil.
7. **Panduan Memilih Metrik untuk *Imbalanced Dataset* (Slide 25):**
   - Output *class labels* & *false negative* lebih mahal $\to$ **`F2-Score`** (seimbang $\to$ `F1`, *false positive* lebih mahal $\to$ `F0.5`).
   - Output *probabilities* & kelas positif lebih penting $\to$ **`PR-AUC`** (sama penting $\to$ `ROC-AUC`, butuh kalibrasi probabilitas $\to$ `Brier Score`).
8. **K-Fold Cross-Validation (Slide 26):**
   - Contoh **5-Fold CV**: bagi data jadi 5 bagian, latih di 4 bagian & uji di 1 bagian secara bergantian sebanyak 5 kali, lalu rata-ratakan seluruh metriknya.
   - Tujuannya untuk mengurangi varians dan meredam ***overfitting*** (peringatan: akurasi latih 95–100% rentan *overfitting*).

### B. Evaluasi Regresi & Clustering (Slide 27–45)
- **Regresi (target kontinu):** berbasis error — `MAE`, `RAE`, `MSE`, `RSE`, `RMSE`, `MAPE`, `MPE`, dan `R²` (semakin kecil error semakin baik; semakin mendekati 1 `R²` semakin baik). **Dilarang** dipakai untuk mengukur klasifikasi.
- **Clustering (*unsupervised*, tanpa label):** berbasis jarak/kepadatan — **Silhouette Coefficient** (`-1` salah klaster, `0` *overlap*, `+1` padat & terpisah), `Rand Index`, `Mutual Information`, `Calinski-Harabasz (C-H) Index`, `Davies-Bouldin Index`, dan `Dunn Index`. **Dilarang** dipakai untuk mengukur klasifikasi.

### C. Seleksi Model, Ensemble Learning & *Ablation Study* (Slide 46–49)
1. **Komparasi Multi-Model (Slide 46–47):** Uji beberapa kandidat model pada data latih/uji & skema CV yang sama, pilih yang terbaik berbasis metrik yang relevan dengan *business understanding* (bukan alasan *"paling gampang"*).
2. **Ensemble Learning & *Ablation Study* (Slide 48 — penekanan baru Pak Surya):**
   - Menguji dampak menambah/mengurangi komponen secara sistematis: variasi jumlah fitur (misal Top-5, 6, 7, 8, 9, 10) atau variasi jumlah model ensemble.
   - Tujuannya memberi bukti kuantitatif mengapa konfigurasi yang dipilih benar-benar yang paling optimal.
3. **Deployment (Slide 46 & 49):** Setelah 1 model terbaik terpilih, model siap di-*deploy* ke aplikasi (Web/Mobile/Desktop).

## 3. Catatan Klarifikasi Selip Ucap (*Slip of the Tongue*) Lisan vs. Rumus Baku Slide

Agar tim tidak keliru saat menulis laporan atau menjawab tanya-jawab Tubes 2, berikut beberapa selip ucap lisan singkat Pak Surya dibandingkan definisi resmi pada slide PPT beliau sendiri:

| Menit Video | Ucapan Lisan Dosen | Definisi Baku di Slide PPT |
| :---: | :--- | :--- |
| `02:33 – 02:52` | Sempat tertukar menyebut istilah **FN** dan **FP** saat menunjuk tabel (*"aktual negatif, tebakan positif = FN"* dan *"tebakan negatif, aktual positif = FP"*). | **Slide 4:** `Actual Negative, Predicted Positive` = **FP (*Type I error*)**; `Actual Positive, Predicted Negative` = **FN (*Type II error*)**. |
| `06:15 – 06:40` | Sempat menyebut pembagi Presisi sebagai *"seluruh data yang aktualnya positif"*. | **Slide 7:** `Prec = TP / (TP + FP)` — pembaginya adalah **seluruh data yang *diprediksi* positif** (bukan aktual positif). |
| `09:00 – 09:20` | Sempat menyebut pembagi Recall sebagai *"prediksi positif"* dan menulis `TP per FN`. | **Slide 8:** `Rec = TP / (TP + FN)` — pembaginya adalah **seluruh data yang *sebenarnya (aktual)* positif**. |
| `15:25 – 15:40` | Sempat terbalik sedikit saat membaca *recall/precision* pada teks slide. | **Slide 19–20:** `F0.5` memberi bobot lebih besar ke **Presisi**; `F2` memberi bobot lebih besar ke **Recall**. |
| `19:55 – 20:10` | Saat menyebut rumus `Fβ`, urutan kali/baginya sedikit terpeleset. | **Slide 19:** `Fβ = (1 + β²) · (Presisi · Recall) / (β² · Presisi + Recall)`. |
| `34:15 – 34:35` | Saat menyebut *"MSE memberikan penalti besar, outlier makin dibuang"*. | **Slide 31 & 37:** MSE tidak membuang *outlier*, melainkan **memberi penalti kuadrat yang jauh lebih besar** sehingga sangat sensitif terhadap *outlier*. |
| `36:45 – 36:55` | Sempat menyebut *"range-nya semuanya 0–1; 1 sempurna error-nya, 0 tidak ada error"*. | **Slide 29–36:** `MAE/MSE/RMSE` tidak dibatasi 0–1 (target = `0`); **`R²`** mendekati `1` berarti model makin baik (bisa negatif jika lebih buruk dari rata-rata). |
| `40:30 – 40:45` | Sempat menyebut *"bisa di-tweak ke `Diebold-Mariano`"* (referensi paper *Bang Cheta*). | **Diebold-Mariano** adalah uji statistik untuk membandingkan signifikansi error dua model *forecasting/time series*, bukan metrik klasifikasi tunggal. |

## 4. Jadwal Kritis & Arahan Tubes 1 / Tubes 2 (`Video 57:02 – 60:52`)

| Agenda / Tanggal | Keterangan dari Pak Surya |
| :--- | :--- |
| **Pertemuan 13** | Tidak perlu diganti — seluruh mahasiswa diabsen hadir agar fokus mengerjakan Tubes. |
| **Minggu depan (*Flexible Week*)** | Tidak ada kelas tatap muka; paralel mencicil Tubes 2 sebelum Tahun Baru. |
| **28–30 Desember 2026** | Batas pengumpulan laporan (Pak Surya memberi kelonggaran hingga **30 Desember** sebelum malam Tahun Baru 31 Des). |
| **4–9 Januari 2027** | Rentang UAS & jendela utama **presentasi Tubes 2** (mulai **4–8 Januari**). |
| **10–16 Januari 2027** | Pak Surya **tidak ada di tempat**. |
| **18–22 Januari 2027** | Slot cadangan presentasi Tubes 2 & batas akhir *submit* nilai. |

---

# BAGIAN II: TRANSKRIP LENGKAP TANPA SENSOR (TERSINKRONISASI KE VIDEO `00:00 – 60:52`)

> **Petunjuk Penggunaan:** Seluruh timestamp di bawah adalah **timestamp asli video MP4 (`Pertemuan terakhir minggu 14 2026.12.17 - 09.38.59.01.mp4`)**. Segmen `00:00 – 01:30` dipulihkan langsung dari audio video MP4; segmen `01:30 – 60:52` disinkronkan dari `dsa_last_audio.mp3` (offset `+90,5s` hingga `+90,2s`) dan dibersihkan dari typo ASR.


### Sesi 1 — Slide 2/49: Evaluasi Model untuk Klasifikasi (`Video 00:00 – 00:56`)

**[00:00 – 00:06]** Kemudian untuk satu sudut pandang yang lain, kita mengukurnya pakai presisi. Presisi ini hanya memprediksi yang benarnya saja.

**[00:06 – 00:16]** Jadi semua data aktual yang benar itu diukur: berapa benar tebakan benarnya, berapa tebakan salahnya. Nah, itu untuk mengukur si presisi.

**[00:16 – 00:29]** Kemudian untuk recall — nah, recall sama presisi ini sebenarnya sebelas-dua belas, ya kebalikan sedikit lah. Jadi dia mengukur kemampuan model untuk menemukan semua kasus positifnya saja.

**[00:29 – 00:42]** Nah, untuk menentukan F1-Score, F1-Score itu sebetulnya sederhananya dia itu adalah rata-rata, tapi bukan rata-rata satu tambah dua — sori, A tambah B bagi dua, bukan itu.

**[00:42 – 00:52]** Bukan sesederhana A + B dibagi 2, tapi dia bentuknya adalah harmonic mean antara data presisi sama data recall.

**[00:52 – 01:06]** Nah, kita lihat sekarang: akurat dan presisi. Kalau ini ada bullseye gitu ya, ada bullseye. Untuk yang sebelah kiri, yang pertama nih,


### Slide 3/49: Perbandingan Akurat dan Presisi (`Video 00:57 – 02:05`)

**[01:06 – 01:14]** itu presisinya ya betul, tapi tidak akurat. Karena dia tidak bisa menebak benar-benar, salah-salah gitu ya.

**[01:14 – 01:26]** Tapi dia ngumpul datanya, jadi dia presisi. Akurat itu, dia minta akurat, dia akan akurat di tengah — akurat di dalam ringnya, yang dalam area kuningnya itu.

**[01:26 – 01:30]** Kita lihat yang nomor dua: dia menyebar, tapi semuanya ada di dalam bullseye.

**[01:32 – 01:36]** Jadi dia kita sebut, oke dia akurat, tapi dia nggak presisi.

**[01:36 – 01:37]** Kenapa? Nggak ngumpul datanya.

**[01:38 – 01:43]** Nah, untuk yang nomor tiga, ini yang terlihat bahwa dia tidak akurat dan tidak presisi.

**[01:43 – 01:48]** Kenapa? Ada yang keluar, ngumpulnya nggak padat gitu ya.

**[01:48 – 01:52]** Nah, sedangkan yang terakhir, nomor empat, dia presisi dan dia akurat.

**[01:52 – 01:54]** Ngumpul semua di tengah, tepat gitu ya.

**[01:55 – 01:57]** Nah, ini dia yang kita cari sebetulnya.

**[01:57 – 01:59]** Kalau bisa, kita mendapatkan

**[01:59 – 02:02]** Akurasinya tinggi, presisinya juga tinggi

**[02:02 – 02:04]** Itu yang kita pengenkan

**[02:04 – 02:06]** Gimana cara nentuinnya?


### Slide 4/49: Confusion Matrix (`Video 02:06 – 03:20`)

**[02:06 – 02:08]** Kita menggunakan yang namanya Confusion Matrix

**[02:08 – 02:11]** Nah, kalau untuk klasifikasi

**[02:11 – 02:13]** Kita bisa menentukan bahwa

**[02:13 – 02:15]** Ini data aslinya betul

**[02:15 – 02:17]** Saya tebaknya betul atau salah

**[02:17 – 02:20]** Nah, kita bisa bikin tabel seperti ini

**[02:23 – 02:26]** Jadi, mana aktual, mana predicted

**[02:26 – 02:32]** Kita bisa lihat kalau aktualnya positif, tebakannya positif, maka kita sebut dia dengan true positive.

**[02:33 – 02:38]** Kalau aktualnya negatif, tebakannya positif, jadi false negative.

**[02:38 – 02:41]** Dia salah, tapi hasil-hasilnya itu negatif.

**[02:42 – 02:52]** Nah, ketika dia tebakannya itu negatif, aktualnya dia positif, maka dia bilang saya itu salah tebak, aslinya itu positif.

**[02:52 – 02:54]** Maka disebut dengan false positive.

**[02:54 – 02:58]** Nah ketika kedua-duanya salah, dia benar.

**[02:59 – 03:02]** Nebaknya benar, tapi sebenarnya jawabannya itu salah.

**[03:03 – 03:04]** Tebakannya tepat, jawabannya salah.

**[03:05 – 03:07]** Maka disebut dengan true negative.

**[03:07 – 03:09]** Salah gak true negative? Tidak.

**[03:09 – 03:12]** Karena dia menebak yang tepat.

**[03:13 – 03:14]** Jadi dibilang enggak, ya enggak.

**[03:14 – 03:15]** Iya, iya, iya.

**[03:16 – 03:17]** Nah kira-kira seperti itu.

**[03:17 – 03:18]** Nah mungkin ini ilustrasi nih.

**[03:19 – 03:22]** Ini ada ibu-ibu hamil ceritanya.


### Slide 5/49: Ilustrasi Confusion Matrix (`Video 03:21 – 04:23`)

**[03:22 – 03:25]** kata dokternya you are pregnant

**[03:25 – 03:27]** perutnya udah

**[03:27 – 03:28]** hamil, udah keliatan nih

**[03:28 – 03:30]** ketika dokternya bilang you are pregnant

**[03:30 – 03:32]** itu betul, keadaan itu betul

**[03:32 – 03:35]** tapi ketika si dokternya bilang

**[03:35 – 03:36]** kamu gak hamil

**[03:36 – 03:39]** tapi sebenarnya perutnya udah membesar

**[03:39 – 03:40]** nah itu

**[03:40 – 03:42]** mencirikan bahwa oh salah

**[03:42 – 03:43]** berarti

**[03:43 – 03:45]** itu salah

**[03:45 – 03:48]** berarti itu satu

**[03:48 – 03:50]** tadi false negative

**[03:50 – 03:52]** kemudian yang digambar kedua

**[03:52 – 03:54]** ada bapak-bapak

**[03:54 – 03:56]** dia bilang you're pregnant

**[03:56 – 03:58]** kata dokternya, kan bapak laki-laki

**[03:58 – 04:00]** gak mungkin pregnant, jadi

**[04:00 – 04:02]** dia error, dia salah

**[04:02 – 04:03]** gitu ya

**[04:03 – 04:06]** jadi ini juga jadi permasalahan

**[04:06 – 04:08]** tapi ketika

**[04:08 – 04:10]** si dokternya bilang you're not pregnant

**[04:10 – 04:12]** ya emang bener

**[04:12 – 04:14]** laki-laki gak mungkin hamil

**[04:14 – 04:15]** ceritanya gitu kan

**[04:15 – 04:17]** sehingga ya sudah ini tepat

**[04:17 – 04:20]** jadi sebenarnya ilustrasinya

**[04:20 – 04:22]** Itu arahkan ke confusion matrix.

**[04:23 – 04:24]** Nah, kita lihat akurasi.


### Slide 6/49: Akurasi & Bahaya Imbalanced Class (`Video 04:24 – 06:02`)

**[04:24 – 04:26]** Akurasi rumusnya by default itu adalah

**[04:26 – 04:29]** semua yang ditebak dengan benar,

**[04:30 – 04:31]** true positive dan true negative,

**[04:31 – 04:32]** dibagi semua data.

**[04:33 – 04:35]** Misalnya data kita ada 100,

**[04:35 – 04:37]** maka pembagi kita ada 100.

**[04:38 – 04:40]** Yang di atas itu hanya yang dibutuhkan saja.

**[04:40 – 04:43]** Jadi hanya true positive dan true negative saja.

**[04:47 – 04:49]** Targetnya adalah mengukur seberapa baik

**[04:49 – 04:52]** model dapat memprediksi kelas dari suatu instance.

**[04:52 – 04:55]** jadi targetnya saya bisa nebak dengan tepat

**[04:55 – 04:56]** udah itu aja

**[04:56 – 04:59]** nah tapi masalahnya

**[04:59 – 05:01]** kita lihat yang di bagian bawah

**[05:01 – 05:02]** contoh use case nya

**[05:02 – 05:05]** pada sistem deteksi spam email

**[05:05 – 05:06]** itu gak bisa cuman sekedar

**[05:06 – 05:08]** oke saya tepat

**[05:08 – 05:11]** kenapa? karena spam dibilang spam

**[05:11 – 05:13]** not spam dibilang not spam

**[05:13 – 05:16]** itu agak rancu

**[05:16 – 05:17]** kenapa? karena

**[05:17 – 05:19]** yang not spam itu harusnya

**[05:19 – 05:20]** jauh lebih banyak daripada

**[05:20 – 05:22]** yang spam. Sehingga

**[05:22 – 05:24]** itu bisa jadi salah.

**[05:25 – 05:26]** Statementnya, jangan pakai akurasi

**[05:26 – 05:28]** jika distribusi kelas tidak seimbang.

**[05:29 – 05:31]** Bukan jangan dipakai,

**[05:31 – 05:33]** boleh dipakai di state.

**[05:33 – 05:34]** Tapi perlu diingat bahwa

**[05:34 – 05:37]** nilai akurasi itu nggak sebagus itu

**[05:37 – 05:39]** untuk mengukur distribusi kelas yang

**[05:39 – 05:41]** tidak seimbang. Sehingga

**[05:41 – 05:43]** tadi kita butuh yang dua lagi.

**[05:43 – 05:44]** Recall dan presisi.

**[05:45 – 05:47]** Karena akurasi tidak memperhitungkan

**[05:47 – 05:49]** imbalance kelas. Dia hanya menghitung

**[05:49 – 05:51]** iya dibilang iya, tidak dibilang tidak.

**[05:52 – 05:53]** Hanya sebatas itu saja.

**[05:57 – 06:01]** Tidak bisa memberikan gambaran akurat tentang model.

**[06:01 – 06:03]** Kemudian kita mengukur presisi.


### Slide 7/49: Presisi (`Video 06:03 – 08:59`, *sempat kembali ke Slide 4 di 06:15*)

**[06:04 – 06:05]** Mengukur presisi ini,

**[06:06 – 06:07]** dia tadi seperti yang saya bilang,

**[06:07 – 06:10]** dia hanya memperhitungkan nilai positifnya saja.

**[06:10 – 06:12]** Yang ditebak positifnya saja.

**[06:13 – 06:14]** Sorry, bukan yang ditebak positif.

**[06:15 – 06:17]** Yang outputnya positif.

**[06:17 – 06:18]** Aktualnya positif.

**[06:18 – 06:20]** Dia hanya berdasarkan data ini saja.

**[06:20 – 06:27]** Kalau akurasi dia menghitung data ini semua, kalau di presisi dia menghitung data ini saja, satu kolom ini saja.

**[06:28 – 06:33]** Sehingga pembaginya adalah yang benar di antara yang betul-betul benar.

**[06:34 – 06:36]** Jadi begitu cara menghitungnya di presisi.

**[06:37 – 06:42]** Tembakan yang true positive, benar bilang benar, dibagi seluruh data yang benar.

**[06:44 – 06:48]** Contoh use case bisa dipakai pada saat penipuan online.

**[06:48 – 06:50]** contohnya, presisi dapat digunakan untuk mengukur

**[06:50 – 06:52]** seberapa baik model, dapat memprediksi

**[06:52 – 06:54]** transaksi yang sebenarnya penipuan

**[06:54 – 06:56]** dengan benar. Jadi

**[06:56 – 06:58]** sejujurnya

**[06:58 – 07:00]** kita mengukur

**[07:00 – 07:02]** akurasi presisi recall F1

**[07:02 – 07:04]** diadu tabelnya.

**[07:04 – 07:06]** nah, sebenarnya

**[07:06 – 07:08]** yang kita cari itu

**[07:08 – 07:10]** bukan hanya sebatas akurasi

**[07:10 – 07:12]** paling tinggi, tapi balik lagi

**[07:12 – 07:14]** waktu kita di pertemuan pertama

**[07:14 – 07:15]** statementnya adalah

**[07:15 – 07:20]** bisnis understanding kita apa, target kita mau apa.

**[07:20 – 07:23]** Kalau kita targetnya mau ngukur spam email,

**[07:24 – 07:26]** misalnya contoh, jangan pakai akurasi.

**[07:26 – 07:30]** Kenapa? Karena kejadian spam email itu kecil sebetulnya,

**[07:30 – 07:31]** tapi cukup mematikan.

**[07:32 – 07:35]** Misal, atau misalnya credit card fraud.

**[07:37 – 07:41]** Kejadiannya minim, tapi sekali kejadian parah.

**[07:41 – 07:43]** Nah ini yang harus disesuaikan.

**[07:43 – 07:45]** Sesuaikan, berarti kita gak bisa mengukur akurasi saja.

**[07:46 – 07:49]** Yang kita fokuskan, kita akan mengukur misalnya presisi atau recall.

**[07:49 – 07:50]** Salah satu dari itu.

**[07:51 – 07:53]** Nah, jangan pakai presisi.

**[07:54 – 07:55]** Ini dulu deh, prinsip.

**[07:55 – 07:57]** Jangan sampai menghukum orang yang tidak bersalah.

**[08:05 – 08:08]** Tidak apa-apa, beberapa fraud tidak berhasil terdeteksi.

**[08:08 – 08:09]** Ini konsepnya kalau di prinsip.

**[08:10 – 08:13]** Jangan sampai deteksi yang salah dulu.

**[08:13 – 08:20]** Jangan pakai presisi jika tujuan dari model klasifikasi untuk memprediksi instance negatif dengan tepat.

**[08:21 – 08:26]** Atau ingin sebanyak-banyaknya mendeteksi instance positif walaupun risiko tidak tepatnya sedikit.

**[08:28 – 08:34]** Kemudian tidak menggunakan presisi sebagai metrik evaluasi tadi ya, untuk kasus-kasus tertentu seperti itu.

**[08:34 – 08:37]** Karena presisi tidak memperhitungkan nilai false negatif.

**[08:37 – 08:39]** nah, jadi dia

**[08:39 – 08:41]** karena dia tidak mengukur false negative

**[08:41 – 08:43]** aktualnya negatif, tapi ditebak

**[08:43 – 08:45]** positif, nah ini jadi bermasalah

**[08:45 – 08:47]** gitu ya, sehingga

**[08:47 – 08:49]** untuk kasus dataset kalian yang

**[08:49 – 08:51]** harusnya mengukur hal-hal seperti

**[08:51 – 08:53]** ini, presisi itu bukan

**[08:53 – 08:55]** metrik utama, gitu ya, bukan

**[08:55 – 08:57]** metrik utama yang harus dibahas

**[08:57 – 08:59]** oke, next ketiga recall

**[08:59 – 09:01]** ya, kalau recall ini


### Slide 8/49: Recall (`Video 09:00 – 11:38`, *sempat kembali ke Slide 4 di 09:06*)

**[09:01 – 09:03]** TP / (TP + FN)

**[09:03 – 09:05]** TP / (TP + FN), kesini dia

**[09:05 – 09:07]** dia sama perhitungan

**[09:07 – 09:20]** berapa yang benar-benar ditebak benar berdasarkan hasil prediksi yang positif.

**[09:24 – 09:29]** Digunakan ketika kita ingin mengetahui seberapa baik model dapat mendeteksi instance positif.

**[09:30 – 09:37]** Sistem deteksi kebocoran air, sensitivitas model dapat digunakan untuk mengukur seberapa baik model

**[09:37 – 09:40]** dapat mendeteksi kebocoran air dengan tepat.

**[09:41 – 09:43]** Konsepnya, fokusnya itu adalah

**[09:43 – 09:45]** ambil sebanyak-banyaknya,

**[09:45 – 09:46]** jangan sampai ada yang lolos.

**[09:46 – 09:47]** Salah nggak apa-apa.

**[09:48 – 09:50]** Kalau tadi, nggak boleh menghukum orang yang tidak salah.

**[09:51 – 09:53]** Kalau sekarang, salah nggak apa-apa.

**[09:53 – 09:57]** Daripada ketika salah tembak,

**[09:58 – 09:59]** akibatnya fatal.

**[10:02 – 10:05]** Kemudian, jangan pakai recall

**[10:05 – 10:07]** kalau ternyata kita memprediksi

**[10:07 – 10:09]** positif dengan tepat. Targetnya

**[10:09 – 10:11]** adalah memprediksi, mengukur hasil

**[10:11 – 10:12]** prediksi positif dengan tepat.

**[10:13 – 10:15]** Jadi kelihatan ya

**[10:15 – 10:16]** sebenarnya ketika kita mau

**[10:16 – 10:19]** let's say tadi di presisi

**[10:19 – 10:21]** kita membahasnya spam. Kalau spam

**[10:21 – 10:23]** tiba-tiba masuk ke email kita yang

**[10:23 – 10:25]** not spam, kayaknya

**[10:25 – 10:26]** masih gak apa-apa kan?

**[10:27 – 10:29]** Jadi yaudah, ternyata

**[10:29 – 10:31]** ketika kita menerima spam, kita tinggal report

**[10:31 – 10:32]** bahwa oh ini tuh spam.

**[10:32 – 10:34]** Gak bisa dipakai. Ini tuh

**[10:34 – 10:37]** spam. Nah, tapi

**[10:37 – 10:39]** ketika kita membahasnya recall, kartu kredit

**[10:39 – 10:41]** tadi, kartu kreditnya

**[10:41 – 10:43]** jangan sampai ini

**[10:43 – 10:45]** fraud. Kalau fraud, duit orang

**[10:45 – 10:47]** hilang. Sehingga

**[10:47 – 10:48]** ya pastikan,

**[10:49 – 10:50]** yang penting di-block dulu aja.

**[10:51 – 10:52]** Saya pernah kejadian itu. Mau

**[10:52 – 10:55]** bayar paper 6 juta apa ya, pakai

**[10:55 – 10:56]** kartu kredit, di-block.

**[10:56 – 10:58]** Di-reject. Kenapa?

**[10:58 – 11:00]** Ternyata dia default denied.

**[11:01 – 11:02]** Nah, dia memprediksi bahwa

**[11:02 – 11:05]** transaksi dari IT yang saya gunakan

**[11:05 – 11:07]** saat ini, itu transaksi

**[11:07 – 11:09]** fraud nih, area-areanya spam nih

**[11:09 – 11:10]** gitu ya

**[11:10 – 11:14]** transaksinya

**[11:14 – 11:15]** fraud nih, gitu ya

**[11:15 – 11:19]** sehingga by default di reject dulu

**[11:19 – 11:21]** gitu ya, nah daripada

**[11:21 – 11:23]** ternyata itu bener-bener kejadian

**[11:23 – 11:25]** bocor

**[11:25 – 11:27]** yang tanggung jawab siapa? bank tanggung jawab

**[11:27 – 11:29]** nasabahnya dirugikan, repot

**[11:29 – 11:30]** nah gitu ya

**[11:30 – 11:33]** jadi, udah saya mau pakai

**[11:33 – 11:34]** recall aja untuk mengukur itu

**[11:34 – 11:37]** Oke, yang keempat

**[11:37 – 11:42]** Oke, ini kombinasinya tadi ya


### Slide 9–13/49: Kombinasi & Interpretasi Recall vs Precision (`Video 11:39 – 13:41`)

**[11:42 – 11:45]** Kombinasi tadi yang recall dan precision

**[11:45 – 11:47]** Karena sebenarnya kalau dilihat-lihat

**[11:47 – 11:49]** Dia agak bertolak belakang

**[11:49 – 11:51]** Agak bertolak belakang

**[11:51 – 11:53]** Recall dan precision sering dihitung bersamaan

**[11:53 – 11:55]** Untuk menggambarkan performance model

**[11:55 – 11:57]** Kombinasi yang mungkin untuk keduanya

**[11:57 – 11:59]** Low recall, low precision

**[11:59 – 12:01]** High recall, low precision

**[12:01 – 12:02]** Low recall, high precision

**[12:02 – 12:03]** High recall, high precision

**[12:03 – 12:04]** Kita lihat

**[12:04 – 12:07]** Low recall, low precision

**[12:07 – 12:10]** Artinya apa? Modelnya gak berjalan dengan baik

**[12:10 – 12:15]** Baik false negative atau false positive itu besar nilainya

**[12:15 – 12:16]** Sehingga true-nya kecil

**[12:16 – 12:24]** Sehingga model yang kita kembangkan ketika kita ketemu recallnya rendah, precisionnya rendah

**[12:24 – 12:26]** Sebenarnya jujurnya jelek

**[12:26 – 12:30]** Nah, kemudian high recall, low precision

**[12:30 – 12:33]** Sebagian besar data positif dapat dikenali dengan baik

**[12:33 – 12:35]** FN-nya rendah terlihat

**[12:35 – 12:38]** Tetapi banyak data negatif dikenali sebagai

**[12:38 – 12:39]** false positive

**[12:39 – 12:43]** Jadi ranahnya akan seperti ini

**[12:43 – 12:45]** Kemudian yang ketiganya

**[12:45 – 12:48]** Itu adalah low recall, high precision

**[12:48 – 12:52]** Banyak data teridentifikasi negatif

**[12:52 – 12:53]** False negative-nya besar

**[12:53 – 12:56]** Bagian besar data teridentifikasi positif

**[12:56 – 12:57]** Memang benar positif

**[12:57 – 12:59]** Yang terakhir

**[12:59 – 13:01]** High precision, high recall

**[13:01 – 13:03]** Ini target kita sebetulnya

**[13:03 – 13:08]** saya beberapa kali punya pengalaman mengukur

**[13:08 – 13:12]** hasil recall dan presisi itu sama

**[13:12 – 13:15]** hasil presisi dan recall itu sama

**[13:15 – 13:18]** ya sebetulnya 11-12

**[13:18 – 13:21]** ketika hasil data tebak-tebakannya itu pas

**[13:21 – 13:26]** ya mau dijungkir balikin juga akan mendapatkan presisi dan recall yang sama

**[13:26 – 13:28]** kalau udah begitu yaudah mau gimana

**[13:28 – 13:29]** sudah di tweak

**[13:29 – 13:33]** paling kita men-tweaknya pakai yang makro

**[13:33 – 13:35]** weighted, paling diarahinnya ke sana

**[13:35 – 13:36]** kalau dari sisi coding-an

**[13:36 – 13:40]** oke, metrik yang keempat

**[13:40 – 13:42]** F1 score, tadi di state


### Slide 14–16/49: F1-Score & Harmonic Mean vs Arithmetic Mean (`Video 13:42 – 17:23`)

**[13:42 – 13:44]** sebetulnya dia itu rata-rata

**[13:44 – 13:45]** tapi bukan rata-rata

**[13:45 – 13:48]** aritmetik, jadi ada dua, ada aritmetik

**[13:48 – 13:49]** ada

**[13:49 – 13:52]** satunya nih, harmonik

**[13:52 – 13:53]** gitu ya

**[13:53 – 13:55]** kalau aritmetik

**[13:55 – 13:57]** A tambah B bagi dua, selesai

**[13:57 – 13:59]** tapi kalau harmonik

**[13:59 – 14:01]** harmonik caranya begini

**[14:01 – 14:07]** Dari A dikali B ditambah A dibagi A tambah B dikali 2.

**[14:08 – 14:11]** Ini akan dapat ini namanya harmonic mean namanya.

**[14:13 – 14:18]** Berguna jika ingin mendapatkan performa seimbang antara presisi dan recall.

**[14:18 – 14:26]** Jadi untuk menentukan yang mana yang antara presisi dan recall maka saya tengahnya tahu di titik berapa.

**[14:26 – 14:30]** jadi sebetulnya yang paling oke itu

**[14:30 – 14:32]** kita mengukurnya di F1 score

**[14:32 – 14:33]** sebetulnya

**[14:33 – 14:35]** tapi untuk mendapatkan F1-Score

**[14:35 – 14:38]** kita bisa mendapatkan dulu recall dan precisionnya

**[14:38 – 14:41]** pada sistem deteksi plagiarisme

**[14:41 – 14:43]** F1 score dapat digunakan

**[14:43 – 14:44]** untuk mengukur seberapa baik model

**[14:44 – 14:47]** dapat memprediksi dokumen yang sebenarnya plagiat

**[14:47 – 14:48]** dengan tepat

**[14:48 – 14:52]** serta seberapa baik model yang dapat mendeteksi dokumen plagiat yang ada

**[14:52 – 14:53]** nah

**[14:53 – 14:56]** ini ilustrasinya Harmonic Mean

**[14:56 – 15:00]** Kalau arithmetic mean, X tambah Y bagi 2

**[15:00 – 15:01]** Tadi ya, di tengah

**[15:01 – 15:03]** Persis di tengah, X sama Y bagi 2

**[15:03 – 15:05]** Nah, kalau di harmonic mean

**[15:05 – 15:07]** Ternyata dia semacam

**[15:07 – 15:09]** Memberikan keseimbangan antara

**[15:09 – 15:11]** Oh, precision sama recall

**[15:11 – 15:12]** Gimana komposisinya

**[15:12 – 15:14]** Oh, recallnya lebih besar daripada precision

**[15:14 – 15:17]** Kalau secara average, kita lihat

**[15:17 – 15:19]** Yang di bawah nih ya

**[15:19 – 15:21]** Precision

**[15:21 – 15:23]** Sehat yang atas dulu deh, precision 1

**[15:23 – 15:25]** Recallnya 0, averagenya 0,5

**[15:25 – 15:26]** (1 + 0) / 2

**[15:26 – 15:27]** 0,5

**[15:27 – 15:29]** Harmonik minnya 0

**[15:29 – 15:30]** Kenapa?

**[15:30 – 15:31]** Yang diatas dikali

**[15:31 – 15:33]** Jadi 1 dikali 0

**[15:33 – 15:34]** 0

**[15:34 – 15:35]** 0 dibagi berapapun 0

**[15:35 – 15:37]** Tapi kalau kita lihat yang di bawah

**[15:37 – 15:39]** Precisionnya 0,2

**[15:39 – 15:41]** Recallnya 0,8

**[15:41 – 15:42]** Secara aritmetiknya

**[15:42 – 15:44]** Memang dia di 0,5

**[15:44 – 15:46]** Tapi secara harmonic mean-nya

**[15:46 – 15:47]** dia nggak di 0,5 (melainkan 0,32).

**[15:47 – 15:49]** dia tidak di 0,5, melainkan tertarik ke nilai yang lebih kecil (harmonic mean).

**[15:52 – 15:53]** Oke

**[15:53 – 15:55]** Lihat lagi nih

**[15:55 – 15:59]** Arithmetic Mean

**[15:59 – 16:00]** Yang sebelah kiri

**[16:00 – 16:02]** Ini ada

**[16:02 – 16:03]** Beli 3 topi

**[16:03 – 16:06]** Harganya 10, 17, sama 12

**[16:06 – 16:08]** Rata-rata harga topi adalah

**[16:08 – 16:11]** 10 + 17

**[16:11 – 16:12]** Tambah 12

**[16:12 – 16:13]** 39 dibagi 3

**[16:13 – 16:15]** 13 satunya

**[16:15 – 16:16]** Rata-ratanya 13

**[16:16 – 16:20]** Kemudian kalau beli 5 topi

**[16:20 – 16:23]** Harganya 8, 18, sama 16

**[16:23 – 16:25]** Ditambahin jadi

**[16:25 – 16:26]** 42 ujungnya

**[16:26 – 16:27]** 3

**[16:27 – 16:30]** 3 berapa itu

**[16:30 – 16:37]** kok saya ngeblank

**[16:37 – 16:38]** nah

**[16:38 – 16:41]** 26 26 tambah 16

**[16:41 – 16:43]** 42

**[16:43 – 16:44]** 42 bagi 3

**[16:44 – 16:47]** 42 bagi 3 = 14 (karena 7 × 2 = 14 kan).

**[16:47 – 16:49]** dapet itu rata-rata

**[16:49 – 16:50]** aritmetiknya

**[16:50 – 16:53]** tapi ketika kita tambahnya harmonic mean

**[16:53 – 16:54]** gak seperti itu

**[16:54 – 16:57]** jadi harmonic mean-nya nanti dia akan cenderung

**[16:57 – 16:58]** kita akan

**[16:58 – 17:00]** kita banyak belinya ada di

**[17:00 – 17:02]** yang 10 nih

**[17:02 – 17:04]** yang 10 kan banyak kan kan

**[17:04 – 17:05]** sehingga yang 17 nya 1

**[17:05 – 17:07]** yang 12 nya 1, 10 nya banyak

**[17:07 – 17:10]** sehingga dia akan mengarahkan rata-ratanya

**[17:10 – 17:12]** itu sebenarnya akan ngumpul di harga 10

**[17:12 – 17:15]** ya itu yang terlihat di 11,80.

**[17:15 – 17:16]** dia akan ngumpul

**[17:16 – 17:17]** di bagian sisi yang

**[17:17 – 17:19]** populasi paling banyak

**[17:19 – 17:22]** oke, kita lihat lagi

**[17:22 – 17:23]** nah

**[17:23 – 17:27]** ini, saya introduksi dulu


### Slide 17–20/49: Fβ-Score (F0.5, F1, F2, F10) (`Video 17:24 – 21:23`)

**[17:27 – 17:29]** ternyata yang kita tahu selama ini

**[17:29 – 17:30]** itu hanya F1 score

**[17:30 – 17:32]** F1

**[17:32 – 17:34]** Artinya apa? Seimbang

**[17:34 – 17:37]** Antara recall dan presisi

**[17:37 – 17:38]** Itu sama

**[17:38 – 17:41]** Nah ternyata ada yang namanya

**[17:41 – 17:42]** F0,5

**[17:42 – 17:44]** F1 dan F2

**[17:44 – 17:46]** F0,5

**[17:46 – 17:48]** F1 dan F2

**[17:48 – 17:50]** Ternyata F itu

**[17:50 – 17:52]** Digunakan untuk melihat bahwa

**[17:52 – 17:54]** Kita tuh sebenarnya mau

**[17:54 – 17:56]** Condong mengukur yang mana sih

**[17:56 – 17:58]** Let's say misal

**[17:58 – 18:00]** Saya mau

**[18:00 – 18:02]** mengukur cenderungnya ke presisi.

**[18:03 – 18:04]** Saya mau lebih penting

**[18:04 – 18:06]** presisi daripada recall, maka

**[18:06 – 18:08]** saya akan mengukur F-nya 0,5

**[18:08 – 18:09]** bukan 1.

**[18:11 – 18:12]** Tapi kalau misalnya saya

**[18:12 – 18:14]** mau mengukur recall-nya lebih penting,

**[18:14 – 18:16]** maka saya akan geser ke F2.

**[18:17 – 18:18]** Akan diarahkan seperti itu.

**[18:19 – 18:20]** Gitu ya.

**[18:20 – 18:22]** Oke, contoh. Jika ingin

**[18:22 – 18:24]** mendeteksi transaksi fraud, metrik apa

**[18:24 – 18:26]** yang lebih optimal? F1 score

**[18:26 – 18:27]** optimal? Optimal.

**[18:28 – 18:30]** Tapi akan lebih optimal lagi

**[18:30 – 18:37]** kalau ternyata kita tadi ya recall itu cenderung tangkap dulu urusan itu salah belakangan.

**[18:37 – 18:39]** Tapi kalau presisi jangan sampai ada yang salah.

**[18:40 – 18:45]** Karena kita cenderungnya mau mengukur di transaksi fraud itu,

**[18:45 – 18:48]** cenderungnya mau mengukur jangan sampai terjadi yang salah,

**[18:49 – 18:51]** salah tebak gak apa-apa, tapi jangan sampai merugikan orang.

**[18:52 – 18:56]** Maka akan diarahkan ke recall.

**[18:56 – 19:00]** Sehingga yang kita ukur adalah F2 skornya.

**[19:00 – 19:04]** Bahkan seingat saya sih ada yang F10 lebih gede lagi gitu ya.

**[19:05 – 19:09]** Artinya apa? Kita memberikan bobot ke recall itu lebih besar daripada ke precision.

**[19:11 – 19:12]** Nah, tahu dari mana ini semua?

**[19:13 – 19:14]** Tahu dari business understanding.

**[19:15 – 19:17]** Kita understandingnya pakai klasifikasi, Pak.

**[19:17 – 19:18]** Target kami pakai klasifikasi.

**[19:19 – 19:20]** Oke, klasifikasi.

**[19:20 – 19:24]** Lalu dari klasifikasi, mau diapain?

**[19:26 – 19:30]** Oh, dari klasifikasi ternyata kita cenderung akan mengukur precision.

**[19:30 – 19:33]** maka mungkin hitung F1,

**[19:33 – 19:35]** tapi lebih baik lagi akan mengukur

**[19:35 – 19:36]** F0,5

**[19:36 – 19:40]** coba dilakukan nanti seperti itu

**[19:40 – 19:42]** apa beda FN skornya

**[19:42 – 19:45]** F1, F05, F2, dan FN

**[19:45 – 19:47]** variasi metrik berbasis harmonic mean

**[19:47 – 19:49]** menyimbangkan presisi dan recall

**[19:49 – 19:52]** dan evaluasi model klasifikasi

**[19:52 – 19:53]** perbedaan utama

**[19:53 – 19:55]** terletak pada bobot yang diberikan

**[19:55 – 19:56]** ini betanya ini

**[19:56 – 19:58]** ditaruh di betanya

**[19:58 – 20:07]** Jadi rumusnya by default tadi recall kali precision dibagi sama recall plus precision.

**[20:09 – 20:11]** Dikali dua tadi ya.

**[20:11 – 20:17]** Nah kalau untuk di FN, bentuknya FN score, ini harus penyesuaian.

**[20:17 – 20:18]** Masukin unsur beta.

**[20:19 – 20:24]** Ketika mau mengukur F1, betanya itu sebenarnya 1.

**[20:24 – 20:25]** Makanya jadi dua nilainya.

**[20:27 – 20:28]** Satu kali presisi.

**[20:28 – 20:32]** kemudian untuk ngukur 0,5

**[20:32 – 20:33]** yang betanya 0,5

**[20:33 – 20:36]** lebih memberikan bobot presisi

**[20:36 – 20:37]** dibandingkan recall

**[20:37 – 20:41]** cocok digunakan

**[20:41 – 20:43]** dimana kesalahan positif palsu

**[20:43 – 20:45]** lebih kritis daripada kesalahan negatif palsu

**[20:45 – 20:46]** deteksi spam

**[20:46 – 20:47]** gunakanlah 0,5

**[20:47 – 20:50]** tapi deteksi fraud, deteksi serangan

**[20:50 – 20:52]** kasih dia recall

**[20:52 – 20:54]** recall-nya lebih berat

**[20:54 – 20:57]** kasih bobotnya

**[20:57 – 20:59]** recall daripada presisi

**[20:59 – 21:03]** Sehingga nanti yang lebih mempengaruhi itu adalah recallnya

**[21:03 – 21:06]** Sehingga nilainya ini akan berbeda ketiganya

**[21:06 – 21:10]** Nah tentunya setelah ini digunakan

**[21:10 – 21:15]** Oh Pak ternyata kasus saya itu deteksi sesuatu yang penting recallnya Pak

**[21:15 – 21:18]** Maka yang diarahkan itu adalah ke arah sini

**[21:18 – 21:20]** Sebenarnya arahnya akan ke situ

**[21:20 – 21:22]** Oke

**[21:22 – 21:25]** Nah ini nih


### Slide 21–24/49: MCC, Paper Referensi, AUC-ROC & PR-ROC (`Video 21:24 – 26:26`)

**[21:25 – 21:31]** Jadi by default secara kalau data set kita itu bentuknya tabular

**[21:31 – 21:34]** By default yang diukur itu 4 tadi

**[21:34 – 21:36]** Tapi sejujurnya

**[21:36 – 21:38]** Gak terbatas di 4 tadi

**[21:38 – 21:39]** Gitu ya

**[21:39 – 21:41]** Ada waktu itu saya pakai

**[21:41 – 21:43]** Matrix

**[21:43 – 21:47]** Matthews Correlation Coefficient (MCC)

**[21:47 – 21:48]** Kemarin banget gitu ya

**[21:48 – 21:49]** Baru saya

**[21:49 – 21:52]** Membaca papernya

**[21:52 – 21:53]** Bang Cheta gitu ya,

**[21:53 – 21:55]** Baru submit kemarin nih

**[21:55 – 21:57]** Dia membahasnya pakai

**[21:57 – 21:59]** Bentar saya buka

**[21:59 – 22:00]** Ini

**[22:00 – 22:05]** [Membuka paper di laptop] Ini bukan...

**[22:05 – 22:13]** Oke, di 'apa-man' ya... [mencari file PDF paper]

**[22:13 – 22:25]** Wah kemarin aneh pokoknya namanya ada

**[22:25 – 22:37]** Kok hilang kayak ininya

**[22:37 – 22:56]** Apa ya kemarin ya, saya baca

**[22:56 – 22:58]** Wah baru tau juga sih setelah

**[22:58 – 22:59]** Setelah baca paper ternyata

**[22:59 – 23:01]** Ada nih, metode ini gitu ya

**[23:01 – 23:09]** Aneh aja kemarin tuh...

**[23:09 – 23:14]** Saya baca ininya aja deh —

**[23:14 – 23:24]** Letter-nya — ah letter-nya juga nyari

**[23:24 – 23:37]** Diebold-Mariano

**[23:37 – 23:39]** Itu baru liat juga

**[23:39 – 23:41]** Jadi sebenernya kalau kita judulnya

**[23:41 – 23:43]** mau mengukur, banyak

**[23:43 – 23:45]** sebenarnya, ini bisa kita cari nanti

**[23:45 – 23:47]** gitu ya, nah cuman

**[23:47 – 23:49]** biasanya nih setelah muncul

**[23:49 – 23:51]** masanya object detection

**[23:51 – 23:53]** ini muncul nih, AUC, ROC

**[23:53 – 23:55]** area under receiver

**[23:55 – 23:57]** operating characteristic

**[23:57 – 23:59]** curve, by default sebenarnya

**[23:59 – 24:01]** dia mengukur akurasi juga

**[24:01 – 24:03]** sebenarnya ya, jadi dia mengukur

**[24:03 – 24:04]** TPR sama FPR

**[24:04 – 24:09]** true positive rate sama false positive rate

**[24:09 – 24:12]** By default ini tuh sebenarnya gak jauh-jauh dari

**[24:12 – 24:14]** Persamaan yang di atas tadi sih

**[24:14 – 24:16]** Cuman puter-puter aja nih

**[24:16 – 24:18]** Ini kira-kira sama dengan recall sih

**[24:18 – 24:20]** Coba kita

**[24:20 – 24:23]** Kita intip sedikit sama gak dengan recall

**[24:23 – 24:24]** TP / (TP + FN)

**[24:24 – 24:25]** Tuh sama

**[24:25 – 24:28]** Jadi TPR itu sebenarnya sama dengan recall

**[24:28 – 24:30]** Cuman trennya kepake

**[24:30 – 24:32]** Pada saat sudah ada ini

**[24:32 – 24:34]** Bisa bikin grafik begini

**[24:34 – 24:35]** Ada FPR

**[24:35 – 24:36]** Ada TPR

**[24:36 – 24:37]** ada FPR

**[24:37 – 24:40]** kalau TPR itu yang di dalam

**[24:40 – 24:41]** rata-rata visit

**[24:41 – 24:45]** nah targetnya itu adalah

**[24:45 – 24:47]** AUC, area under curve

**[24:47 – 24:49]** berarti yang kotak biru ini

**[24:49 – 24:51]** itu sempurna, targetnya begini

**[24:51 – 24:52]** tapi gak mungkin

**[24:52 – 24:54]** jadi gak mungkin

**[24:54 – 24:57]** sesempurna itu, kalau sesempurna itu

**[24:57 – 24:58]** berarti overfitting dia udah jelas

**[24:58 – 25:00]** targetnya

**[25:00 – 25:02]** ya gak satu juga

**[25:02 – 25:04]** 0,sekian juga it's okay

**[25:04 – 25:08]** jadi dia bisa memisahkan model

**[25:08 – 25:10]** positif sama negatif secara sempurna

**[25:10 – 25:11]** nah

**[25:11 – 25:14]** kalau 0,5 model tidak lebih baik

**[25:14 – 25:15]** dari tebak-tebakan acak

**[25:15 – 25:17]** jadi kalau 0,5 berarti dia garis tengah

**[25:17 – 25:19]** melintang

**[25:19 – 25:23]** kalau di bawah 0,5 berarti jelek

**[25:23 – 25:26]** berarti dia jelek

**[25:26 – 25:31]** jadi yang diukur itu adalah

**[25:31 – 25:32]** luas bidang yang di bawah curve

**[25:32 – 25:34]** yang di kotak ini

**[25:34 – 25:36]** bedanya apa

**[25:36 – 25:37]** dua ini

**[25:37 – 25:41]** mengapa perlu ROC-AUC tidak cukup

**[25:41 – 25:42]** menggunakan akurasi

**[25:42 – 25:44]** ROC-AUC menggambarkan secara

**[25:44 – 25:47]** lengkap visualisasinya

**[25:47 – 25:48]** untuk semua threshold

**[25:48 – 25:50]** akurasi hanya

**[25:50 – 25:53]** merepresentasikan

**[25:53 – 25:54]** performance-nya aja pada satu

**[25:54 – 25:56]** threshold tertentu

**[25:56 – 25:58]** tapi ketika kita pakai ROC

**[25:58 – 26:01]** lebih memperlihatkan

**[26:01 – 26:02]** visualisasinya tuh

**[26:02 – 26:05]** Oh begini loh kira-kira pengukurannya

**[26:05 – 26:06]** Nah

**[26:06 – 26:08]** Ini ada lagi tadi

**[26:08 – 26:09]** AUC ya

**[26:09 – 26:12]** Kalau ini presisi-recall

**[26:12 – 26:15]** Jadi dibikin perbandingannya presisi sama recall-nya berapa

**[26:15 – 26:16]** Pada saat titik satu

**[26:16 – 26:19]** Recallnya scan berapa garisnya

**[26:19 – 26:21]** Diploting

**[26:21 – 26:22]** Dua tadi diploting

**[26:22 – 26:23]** Diaduk

**[26:23 – 26:25]** Nah

**[26:25 – 26:29]** Sehingga kita sebetulnya bisa mengarahkan


### Slide 25/49: Metric untuk Imbalanced Dataset (`Video 26:27 – 27:53`)

**[26:29 – 26:30]** Seperti ini

**[26:30 – 26:32]** ini bisa kepake

**[26:32 – 26:33]** nanti tugas besar kedua

**[26:33 – 26:35]** bisa dipake juga

**[26:35 – 26:36]** buat DTA bisa

**[26:36 – 26:37]** tapi kita harus bisa

**[26:37 – 26:38]** lihat juga

**[26:38 – 26:39]** oke pak

**[26:39 – 26:40]** saya deteksi

**[26:40 – 26:41]** misalnya

**[26:41 – 26:42]** yang security deh

**[26:42 – 26:43]** saya mendeteksi

**[26:43 – 26:44]** IDS/IPS, Pak

**[26:44 – 26:46]** Intrusion Prevention

**[26:46 – 26:47]** sama detection

**[26:47 – 26:49]** berarti sebenarnya

**[26:49 – 26:50]** lebih penting apa ya

**[26:50 – 26:52]** oh labeling pak

**[26:52 – 26:53]** berarti saya akan

**[26:53 – 26:54]** ngambil ke

**[26:54 – 26:55]** kiri

**[26:55 – 26:56]** class label

**[26:56 – 26:57]** misalnya gitu ya

**[26:57 – 26:58]** wah ternyata

**[26:58 – 26:59]** salah

**[26:59 – 27:00]** apa

**[27:00 – 27:01]** kelasnya

**[27:01 – 27:02]** sama-sama penting

**[27:02 – 27:03]** atau enggak, oh ternyata

**[27:03 – 27:05]** tidak lebih penting sebelahnya

**[27:05 – 27:08]** berarti ambil yang kanan

**[27:08 – 27:10]** baru habis itu dicek nih

**[27:10 – 27:11]** F1 score, F05

**[27:11 – 27:12]** atau F2, diukur

**[27:12 – 27:15]** yang mana yang sesuai dengan pertanyaan saya

**[27:15 – 27:18]** jadi

**[27:18 – 27:19]** mau diukur semua boleh

**[27:19 – 27:22]** tapi, kalau saya misalnya akan bertanya

**[27:22 – 27:23]** mas, kenapa

**[27:23 – 27:25]** kamu mengukurnya F1

**[27:25 – 27:27]** padahal recall itu lebih penting daripada

**[27:27 – 27:29]** precision, kenapa kamu tidak mengukur

**[27:29 – 27:30]** F2

**[27:30 – 27:32]** Kalau mengukurnya F2

**[27:32 – 27:35]** Ya F1 sebenarnya juga gak salah-salah banget

**[27:35 – 27:37]** Tapi akan lebih tepat lagi

**[27:37 – 27:40]** Jika menggunakan F2

**[27:40 – 27:43]** Akan lebih spesifik

**[27:43 – 27:45]** Oke

**[27:45 – 27:46]** Nah

**[27:46 – 27:48]** Satu hal yang jangan dilupakan

**[27:48 – 27:49]** Setelah kita mengolah ini semua

**[27:49 – 27:51]** Mengolah ini semua

**[27:51 – 27:52]** Hal ini adalah yang penting

**[27:52 – 27:55]** Salah satunya itu adalah cross validation


### Slide 26/49: Cross-Validation & Overfitting/Underfitting (`Video 27:54 – 31:41`)

**[27:55 – 27:57]** Cross validation itu intinya apa sih

**[27:57 – 27:58]** Jadi gini

**[27:58 – 28:02]** Saya punya 5 contoh soal

**[28:02 – 28:05]** 5 contoh soal

**[28:05 – 28:07]** Quiz misalnya gitu ya

**[28:07 – 28:09]** Jadi untuk

**[28:09 – 28:11]** Mencapai quiz tadi

**[28:11 – 28:13]** Saya akan random menggunakan

**[28:13 – 28:16]** Bukan random, saya akan menggunakan

**[28:16 – 28:17]** Soal jenis kelima

**[28:17 – 28:19]** Untuk di quizkan

**[28:19 – 28:20]** 1 sampai 4

**[28:20 – 28:23]** Saya berikan kesempatan kalian untuk belajar

**[28:23 – 28:24]** Sehingga

**[28:24 – 28:27]** Kalian bisa mengukur keberhasilan kalian

**[28:27 – 28:29]** Berdasarkan 4 jenis soal tadi

**[28:29 – 28:31]** Belajar dari 4 jenis soal tadi

**[28:31 – 28:33]** Diukur pakai soal yang kelima

**[28:33 – 28:37]** Yang kedua, itu sudah dilakukan kan.

**[28:38 – 28:39]** Wah Pak, nilai saya ternyata 80 Pak.

**[28:40 – 28:41]** Oke, 80 sudah dapat.

**[28:42 – 28:45]** Kemudian saya bilang, kita kuis ulang ya.

**[28:45 – 28:46]** Oke Pak, ribut.

**[28:47 – 28:50]** Tapi sekarang saya akan memberikan soal yang keempat.

**[28:52 – 28:56]** Kalian gak tahu soal, kita pura-pura gak tahu dulu nih.

**[28:57 – 28:58]** Kita pura-pura gak tahu dulu.

**[28:59 – 29:01]** Kalian belajar pakai soal 1, 2, 3, dan 5.

**[29:02 – 29:05]** Nanti diuji pakai yang keempat.

**[29:05 – 29:07]** Wah, ternyata dari 80 jadi 89.

**[29:08 – 29:09]** Gitu ya.

**[29:09 – 29:11]** Oh, berbeda nih akurasinya.

**[29:11 – 29:12]** Oke, dapat.

**[29:12 – 29:14]** Nanti kemudian di term ketiganya,

**[29:15 – 29:16]** saya ulang lagi.

**[29:16 – 29:17]** Kita ujian lagi ya.

**[29:17 – 29:19]** Saya kasih soalnya pakai soal yang ketiga.

**[29:20 – 29:21]** Yang dibelajarin 1, 2, 4, 5.

**[29:22 – 29:24]** Oke, dapat 70.

**[29:24 – 29:25]** Wah, ada turun nilainya.

**[29:26 – 29:27]** Nanti diuji lagi pakai yang kedua.

**[29:27 – 29:29]** Belajar lagi 1, 3, 4, 5.

**[29:30 – 29:31]** Wah, 90.

**[29:31 – 29:32]** Terus belajar lagi pakai 1.

**[29:33 – 29:34]** Sorry, ujiannya pakai 1.

**[29:34 – 29:35]** Belajarnya 2-5

**[29:35 – 29:36]** Wah dapet 100

**[29:36 – 29:38]** Dari semuanya

**[29:38 – 29:40]** Dibagi menjadi rata-rata

**[29:40 – 29:41]** Dapet itu adalah

**[29:41 – 29:42]** Akurasi

**[29:42 – 29:43]** Presisi

**[29:43 – 29:44]** Recall

**[29:44 – 29:45]** F1

**[29:45 – 29:46]** FN scorenya segala macam

**[29:46 – 29:47]** Secara rata-rata

**[29:47 – 29:48]** Setelah mendapatkan

**[29:48 – 29:49]** Cross validation

**[29:49 – 29:51]** Jadi di bolak-balik

**[29:51 – 29:52]** Rata-rata saya

**[29:52 – 29:54]** Menggunakan

**[29:54 – 29:55]** 5-fold cross-validation

**[29:55 – 29:56]** 5

**[29:56 – 29:57]** Misal contohnya 5

**[29:57 – 29:58]** Dapet rata-ratanya

**[29:58 – 29:59]** Oh skor saya

**[29:59 – 30:00]** 86,4

**[30:00 – 30:01]** Oh dapet A

**[30:01 – 30:02]** Selesai

**[30:02 – 30:04]** Boleh gak lebih?

**[30:04 – 30:07]** Yang repot kitanya

**[30:07 – 30:10]** Setelah saya melakukan 20-fold

**[30:10 – 30:12]** Berarti ada 20 kali

**[30:12 – 30:13]** Training dan testing

**[30:13 – 30:16]** Boleh, gak salah

**[30:16 – 30:17]** Cuma takes time biasanya

**[30:17 – 30:19]** Nah tujuannya apa?

**[30:19 – 30:20]** Reduce overfitting

**[30:20 – 30:24]** Kenapa? Overfitting itu terjadi ketika kita belajar

**[30:24 – 30:25]** Kita belajar

**[30:25 – 30:28]** Kita tepat semua ujiannya di soal yang itu

**[30:28 – 30:30]** Masalahnya adalah

**[30:30 – 30:32]** Yang diujikan harusnya ada soal-soal

**[30:32 – 30:34]** Yang dipelajari kemarin

**[30:34 – 30:36]** nah kalau tiba-tiba nih

**[30:36 – 30:38]** di tengah, di ujiannya itu

**[30:38 – 30:40]** sorry, pada saat ujian

**[30:40 – 30:43]** ganti dosen, tipe soalnya beda

**[30:43 – 30:44]** ya kan jadi bermasalah

**[30:44 – 30:45]** pak saya kan gak belajarin itu

**[30:45 – 30:47]** kami tidak mempelajari itu

**[30:47 – 30:50]** ya kalau ujian di kelas mah

**[30:50 – 30:52]** ini ya, kalau

**[30:52 – 30:54]** kalau di kelas mah

**[30:54 – 30:56]** yaudah gak apa-apaan, kita skip

**[30:56 – 30:58]** misalnya gitu, kalau di mesin gak bisa

**[30:58 – 31:00]** wah salah tebak, salah

**[31:00 – 31:02]** nah itu terjadi overfitting

**[31:02 – 31:04]** jadi yang akurasinya tinggi-tinggi banget

**[31:04 – 31:06]** 98, 99, 100

**[31:06 – 31:08]** 95 atas lah

**[31:08 – 31:11]** itu rentan untuk terjadi overfitting

**[31:11 – 31:13]** rentan terjadi overfitting

**[31:13 – 31:14]** intinya apa?

**[31:14 – 31:15]** overfitting itu dia hanya belajar

**[31:15 – 31:18]** dia hanya bisa menjawab yang dia tahu aja

**[31:18 – 31:20]** di luar itu salah

**[31:20 – 31:24]** kalau underfitting apa?

**[31:25 – 31:26]** overfitting kan

**[31:26 – 31:27]** dia bagus tapi gitu

**[31:27 – 31:29]** dapat data baru berantakan

**[31:29 – 31:31]** kalau underfitting dia gak belajar

**[31:31 – 31:33]** ujiannya juga jelek

**[31:33 – 31:35]** nah

**[31:35 – 31:38]** ini tugasnya itu untuk meredam itu

**[31:38 – 31:40]** untuk meredam si

**[31:40 – 31:41]** overfitting

**[31:41 – 31:44]** oke next tahap yang kedua


### Sesi 2 — Slide 27–33/49: Evaluasi Regresi (MAE, RAE, MSE, RSE, RMSE) (`Video 31:42 – 36:14`)

**[31:44 – 31:46]** untuk mengukur regresi

**[31:46 – 31:48]** regresi ingat

**[31:48 – 31:50]** kalau di

**[31:50 – 31:52]** klasifikasi yang diukur adalah

**[31:52 – 31:54]** akurasinya

**[31:54 – 31:56]** akurasi precision recall

**[31:56 – 31:58]** F1, FN

**[31:58 – 31:59]** terus ROC, PR

**[31:59 – 32:02]** PR-ROC, terus kemudian

**[32:02 – 32:03]** lakukan cross-validation, segala macam

**[32:03 – 32:05]** dan lain-lain

**[32:05 – 32:07]** kalau di

**[32:07 – 32:10]** regresi, yang diukur adalah error

**[32:10 – 32:12]** kenapa yang diukur error?

**[32:12 – 32:14]** karena kita mencoba menarik garis

**[32:14 – 32:16]** mau itu linear atau non-linear

**[32:16 – 32:18]** atau polynomial, itu ditarik

**[32:18 – 32:20]** garisnya, kemudian

**[32:20 – 32:22]** berdasarkan hasil data yang dimiliki

**[32:22 – 32:24]** jarak kesalahannya berapa

**[32:24 – 32:26]** jarak kesalahan ini

**[32:26 – 32:28]** berapa ini yang akan kita ukur

**[32:28 – 32:31]** Sehingga ketika ada data baru

**[32:31 – 32:33]** Miringnya berapa

**[32:33 – 32:35]** Bener gak? Tepat gak di garis ini?

**[32:37 – 32:38]** Tentunya ngukurnya tadi

**[32:38 – 32:39]** Pake data uji

**[32:39 – 32:42]** Data training membuat di garis ini

**[32:42 – 32:44]** Terus data ujinya dilempar

**[32:44 – 32:47]** Data ujinya dilempar ke sini

**[32:47 – 32:50]** Habis itu dapatlah error kita berapa

**[32:50 – 32:52]** Yang diukur? Banyak

**[32:52 – 32:53]** Banyak

**[32:53 – 32:56]** Tapi tentunya tidak semuanya

**[32:56 – 32:58]** Boleh milih

**[32:58 – 33:07]** Boleh milih, ada MAE, ada RAE, ada MSE, RSE, RMSE ini kemarin udah dibahas sebagiannya

**[33:07 – 33:13]** Kemudian MAPE, MPE, sama R², gitu ya, banyak

**[33:13 – 33:21]** MAE, Mean Absolute Error, memberikan gambaran tentang seberapa besar kesalahan prediksi model dalam unit yang sama dengan data asli

**[33:21 – 33:27]** Mungkin besaran rata-rata dalam serangkaian prediksi tanpa mempertimbangkan arahnya

**[33:27 – 33:29]** Jadi dia nggak peduli, mau ke atas, mau ke bawah, dia nggak peduli.

**[33:30 – 33:31]** Mau positif, mau negatif, nggak peduli.

**[33:32 – 33:34]** Semakin kecil nilai MAE, semakin baik modelnya.

**[33:35 – 33:37]** Targetnya adalah mengecilkan MAE.

**[33:38 – 33:42]** Jadi kalau yang tadi, menaikkan akurasi, menaikkan presisi recall F1,

**[33:43 – 33:45]** kalau yang di sini, menurunkan error.

**[33:46 – 33:49]** Ini rasanya rumus ini sudah keluar di Komdat/Kodekom.

**[33:49 – 33:53]** Kebetulan saya ngajarin Komdat/Kodekom, jadi ternyata ada MAE, ada MSE, gitu-gitu ya.

**[33:53 – 33:58]** Jadi data asli dikurang data prediksi, mau berapa pun nilainya diabsolutkan,

**[33:59 – 34:05]** dikumpulin semua selisih errornya, semua data uji dikumpulin errornya berapa,

**[34:05 – 34:06]** kemudian dirata-ratakan.

**[34:08 – 34:16]** Kemudian RAE, rasio antara jumlah selisih absolut kesalahan model dengan jumlah kesalahan absolut

**[34:16 – 34:21]** jika model hanya menggunakan rata-rata data sebagai prediksi,

**[34:21 – 34:24]** memberikan gambaran tentang seberapa baik model dibandingkan dengan model

**[34:24 – 34:27]** yang hanya mengandalkan nilai rata-rata sebagai prediksi.

**[34:28 – 34:31]** Kira-kira sama seperti tadi, cuman tidak dibagi.

**[34:31 – 34:38]** Kalau ini mendapatkan komposisi rasionya saja.

**[34:39 – 34:43]** Kemudian, Mean Squared Error dikuadratkan.

**[34:44 – 34:49]** Ini tugasnya itu memberikan penalty yang lebih besar, outlier makin dibuang.

**[34:49 – 34:52]** yang ada outlier

**[34:52 – 34:54]** misalnya ternyata kita punya garis

**[34:54 – 34:56]** ada pencilan yang jauh jaraknya

**[34:56 – 34:57]** itu semakin dibuang

**[34:57 – 35:00]** semakin ditandain

**[35:00 – 35:02]** oh ini outlier nih, jangan sampai salah

**[35:02 – 35:05]** nah tugasnya

**[35:05 – 35:06]** cuma seperti itu

**[35:06 – 35:08]** kemudian ada

**[35:08 – 35:11]** RSE relatif sama

**[35:11 – 35:13]** kayak tadi, ada perbandingan

**[35:13 – 35:14]** rasionya saja

**[35:14 – 35:16]** kemudian RMSE, tadi sudah

**[35:16 – 35:19]** dilempar, si MSE sudah dilempar jauh

**[35:19 – 35:20]** errornya yang outlier dibuang,

**[35:21 – 35:22]** sekarang diredam.

**[35:24 – 35:26]** Ini sangat sensitif terhadap outlier,

**[35:26 – 35:28]** memberikan penalti besar terhadap kesalahan yang besar.

**[35:30 – 35:31]** Rumusnya seperti ini.

**[35:32 – 35:33]** Sama seperti error.

**[35:33 – 35:34]** Jadi MSE,

**[35:35 – 35:36]** MAE,

**[35:36 – 35:37]** Mean Absolute Error.

**[35:37 – 35:38]** Errornya diukur,

**[35:38 – 35:39]** E-nya,

**[35:39 – 35:40]** errornya diukur,

**[35:40 – 35:41]** diselisihkan,

**[35:41 – 35:42]** A, Absolute,

**[35:42 – 35:43]** dibutlakkan,

**[35:44 – 35:45]** M, MAE,

**[35:45 – 35:47]** M,

**[35:48 – 35:49]** rata-rata.

**[35:50 – 35:56]** Errornya diabsolutkan, kemudian dirata-ratakan dari seluruh data.

**[35:57 – 36:03]** Terus kemudian MSE, errornya dikuadratkan, lalu dibagi rata-rata.

**[36:04 – 36:11]** Root Mean Squared Error, RMSE, errornya dikuadratkan, dirata-rata, diakarkan.

**[36:14 – 36:17]** MAPE, Mean Absolute Percentage Error, ini pernah saya bahas.


### Slide 34–39/49: MAPE, MPE, R² & Perbandingan Error (`Video 36:15 – 38:59`)

**[36:17 – 36:21]** Errornya dibikin persen

**[36:21 – 36:22]** Berapa persen semuanya

**[36:22 – 36:25]** Error tadi, tapi diabsolutkan

**[36:25 – 36:27]** Baru dirata-rata

**[36:27 – 36:32]** Kemudian ini MPE

**[36:32 – 36:34]** Kurang lebih sebenarnya sama, tapi tidak absolut

**[36:34 – 36:36]** Kalau yang tadi absolut

**[36:36 – 36:37]** Kalau yang ini tidak

**[36:37 – 36:40]** R², mengukur proporsi variasi

**[36:40 – 36:42]** Range-nya semuanya

**[36:42 – 36:44]** Range-nya semuanya adalah 0-1

**[36:44 – 36:47]** Jadi targetnya itu

**[36:47 – 36:49]** 1 itu sempurna errornya

**[36:49 – 36:51]** sorry, kalau yang error itu

**[36:51 – 36:53]** sempurna errornya

**[36:53 – 36:55]** kalau yang 0 tidak ada error

**[36:55 – 36:56]** tapi kalau di R²

**[36:56 – 36:59]** semakin besar nilainya, semakin baik

**[36:59 – 37:01]** variasi datanya semakin

**[37:01 – 37:03]** sempurna, bisa kelihatan

**[37:03 – 37:05]** sehingga MAE, MAPE

**[37:05 – 37:07]** MSE, MPE, RSE

**[37:07 – 37:09]** RAE, RMSE

**[37:09 – 37:11]** dan lain-lain, targetnya adalah menurunkan

**[37:11 – 37:13]** error, untuk yang di R²

**[37:13 – 37:15]** menaikkan R-nya

**[37:15 – 37:17]** lambangnya

**[37:17 – 37:19]** R²

**[37:19 – 37:22]** targetnya semakin tinggi

**[37:22 – 37:24]** perbedaannya apa?

**[37:24 – 37:26]** kita lihat, absolute dan kwadrat

**[37:26 – 37:27]** MAE

**[37:27 – 37:29]** versus MSE, R², RMSE

**[37:29 – 37:31]** MAE memberikan bobot sebanding, errornya

**[37:31 – 37:33]** 10, dihitung 10 kali

**[37:33 – 37:34]** error 1

**[37:34 – 37:38]** MSE memberikan hukuman yang lebih berat

**[37:38 – 37:40]** pada error besar, error 10

**[37:40 – 37:42]** dihitung 100 kali, errornya 1

**[37:42 – 37:44]** akibatnya apa? lebih sensitif

**[37:44 – 37:45]** terhadap outlier

**[37:45 – 37:48]** RMSE sama sensitifnya

**[37:48 – 37:50]** dengan RMSE, tapi satuannya lebih kecil

**[37:50 – 37:51]** karena kembali

**[37:51 – 37:54]** RMSE selalu lebih besar dari

**[37:54 – 37:55]** daripada MAE

**[37:55 – 37:58]** kemudian relatif terhadap

**[37:58 – 38:01]** baseline, RAE, RSE, dan R²

**[38:01 – 38:02]** pembandingnya adalah model

**[38:02 – 38:04]** paling sederhana, yaitu

**[38:04 – 38:05]** selalu mendebak rata-rata

**[38:05 – 38:08]** RAE atau RSE kurang dari satu

**[38:08 – 38:09]** berarti model lebih baik

**[38:09 – 38:12]** dari tebakan rata-rata

**[38:12 – 38:13]** satu lebih buruk

**[38:13 – 38:16]** R² bisa negatif

**[38:16 – 38:18]** Bisa minus

**[38:18 – 38:20]** Oke

**[38:20 – 38:22]** Yang ketiga perbedaannya adalah

**[38:22 – 38:23]** MAPE dan MPE

**[38:23 – 38:24]** MAPE pakai mutlak

**[38:24 – 38:25]** Yang MPE tidak

**[38:25 – 38:28]** MPE mendekati nilai 0

**[38:28 – 38:30]** Belum tentu bagus

**[38:30 – 38:31]** Karena error positif dan negatif

**[38:31 – 38:32]** Bisa saling menghapus

**[38:32 – 38:35]** Kalau di MAPE karena diaabsolutkan

**[38:35 – 38:36]** Error tetap error

**[38:36 – 38:38]** Mau dia errornya ke atas

**[38:38 – 38:39]** Mau errornya ke bawah

**[38:39 – 38:40]** Dia tetap

**[38:40 – 38:41]** Jadi makanya jarang juga

**[38:41 – 38:42]** Sebenarnya menggunakan MPE

**[38:42 – 38:45]** karena bisa jadi menolkan

**[38:45 – 38:46]** yang satu errornya satu

**[38:46 – 38:48]** yang nomor dua errornya min satu

**[38:48 – 38:50]** error rata-rata berapa?

**[38:50 – 38:51]** 0

**[38:51 – 38:52]** gitu ya

**[38:52 – 38:53]** habis ya

**[38:53 – 38:54]** oke

**[38:54 – 38:58]** kemudian lanjut lagi ke

**[38:58 – 38:59]** clustering


### Sesi 3 — Slide 40–45/49: Evaluasi Clustering & Silhouette Coefficient (`Video 39:00 – 41:26`)

**[39:00 – 39:02]** gak terlalu banyak lah

**[39:02 – 39:04]** saya bahasnya juga jarang banget

**[39:04 – 39:05]** megang di clustering

**[39:05 – 39:06]** gitu ya

**[39:06 – 39:07]** tapi

**[39:07 – 39:08]** ini cukup terkenal

**[39:08 – 39:09]** bukan cukup terkenal

**[39:09 – 39:10]** memang rata-rata

**[39:10 – 39:11]** ini yang digunakan nih

**[39:11 – 39:12]** silhouette coefficient

**[39:12 – 39:13]** ya

**[39:13 – 39:14]** balik lagi

**[39:14 – 39:15]** ke atas dulu

**[39:15 – 39:17]** Termasuk unsupervised, tidak berlabel.

**[39:17 – 39:23]** Sehingga kita gak bisa mengukur dibandingkan data prediksi, dibandingkan dengan data yang aktual.

**[39:23 – 39:25]** Gak bisa kita ukur begitu.

**[39:25 – 39:27]** Kenapa? Karena yang ini kita gak punya label.

**[39:28 – 39:33]** Tujuan mengelompokkan data yang mirip sedekat mungkin dan memisahkan data yang tidak mirip sejauh mungkin.

**[39:34 – 39:36]** Contoh pengukuran informasi, silhouette coefficient.

**[39:37 – 39:38]** Yang paling sering dipakai itu.

**[39:39 – 39:41]** Rand Index, Mutual Information juga suka dipakai.

**[39:41 – 39:45]** Kemudian CH Index, Davies-Bouldin Index, Dunn Index.

**[39:45 – 39:47]** Kita lihat

**[39:47 – 39:49]** Silhouette coefficient

**[39:49 – 39:51]** B dikurang A dibagi

**[39:51 – 39:52]** Maximum A dan B

**[39:52 – 39:55]** A adalah jarak rata-rata sebuah sampel

**[39:55 – 39:57]** Dengan sampel lainnya di klaster yang sama

**[39:57 – 39:59]** B jarak sebuah sampel

**[39:59 – 40:00]** Lainnya

**[40:00 – 40:03]** Di klaster tetangga terdekat

**[40:03 – 40:05]** Nilainya berada di range

**[40:05 – 40:06]** Minus 1 sampai 1

**[40:06 – 40:08]** Minus 1

**[40:08 – 40:10]** Menginikasikan klasternya salah

**[40:10 – 40:12]** 0 dia adanya overlapping

**[40:12 – 40:14]** Kalau 1 dia terpisah

**[40:14 – 40:15]** Dengan byte

**[40:15 – 40:17]** dan dia klasternya padat

**[40:17 – 40:19]** ini ilustrasinya

**[40:19 – 40:24]** saya ada di titik yang hijau

**[40:24 – 40:25]** saya akan mengukur A nya

**[40:25 – 40:26]** saya akan melihat

**[40:26 – 40:28]** oh klaster saya itu di

**[40:28 – 40:30]** 1, 2, 3, 4, 5 yang ungu

**[40:30 – 40:32]** saya dapat nih

**[40:32 – 40:33]** oh rata-rata saya di jarak di berapa

**[40:33 – 40:36]** terus kemudian saya mengukur lagi

**[40:36 – 40:38]** di B saya jaraknya berapa

**[40:38 – 40:40]** nah saya harus memastikan

**[40:40 – 40:42]** bahwa saya itu lebih dekat ke A

**[40:42 – 40:44]** daripada dekat ke B

**[40:44 – 40:49]** Harus lebih kecil jaraknya

**[40:49 – 40:51]** Kalau jaraknya dia jauh

**[40:51 – 40:53]** Berarti dia salah kamar

**[40:53 – 40:56]** Ilustrasinya begitu kira-kira

**[40:56 – 40:57]** Oke

**[40:57 – 40:59]** For any point E

**[40:59 – 41:02]** BI dikurang AI dibagi maksimumnya berapa

**[41:02 – 41:03]** Sehingga dia akan melihat

**[41:03 – 41:04]** Silhouette indexnya

**[41:04 – 41:06]** Saya itu lebih dekat ke bawah

**[41:06 – 41:08]** Gak sampai minus

**[41:08 – 41:11]** Kalau minus berarti kan B nya lebih jauh

**[41:11 – 41:13]** Idealnya targetnya adalah

**[41:13 – 41:14]** Silhouette indexnya 1

**[41:14 – 41:17]** oke, ini caranya contoh

**[41:17 – 41:18]** kita skip saja

**[41:18 – 41:20]** kita bisa juga lebih cepat

**[41:20 – 41:22]** ya, kasih contoh

**[41:22 – 41:25]** nanti bisa dihitung lagi

**[41:25 – 41:27]** nah, at least tadi ya


### Sesi 4 — Slide 46–47/49: Seleksi Model & Membandingkan Model (`Video 41:27 – 45:05`)

**[41:27 – 41:30]** sudah tiga jenis pengukuran

**[41:30 – 41:31]** performansi

**[41:31 – 41:33]** yang pertama tadi ada

**[41:33 – 41:34]** untuk klasifikasi ada

**[41:34 – 41:37]** akurasi, pesisi, recall, FN

**[41:37 – 41:40]** terus untuk diregresi

**[41:40 – 41:42]** bisa mengukur MAPE, MI, MSE

**[41:42 – 41:44]** dan seterusnya, sampai R²

**[41:44 – 41:45]** yang ketiga

**[41:45 – 41:48]** di clustering, itu beda lagi

**[41:48 – 41:50]** cara ngukurnya. Jadi,

**[41:50 – 41:51]** jangan sampai nanti

**[41:51 – 41:54]** ketika kalian mengukur

**[41:54 – 41:55]** sebuah penelitian,

**[41:56 – 41:57]** saya tadi TAG,

**[41:57 – 41:59]** jangan sampai

**[41:59 – 42:02]** ngukur, kamu ngapain mas?

**[42:02 – 42:03]** Saya melakukan klasifikasi.

**[42:04 – 42:06]** Kamu ngukurin apa? Errornya apa?

**[42:09 – 42:10]** Itu kurang tepat.

**[42:11 – 42:12]** Walaupun sebenarnya

**[42:12 – 42:14]** tidak akurat itu sebenarnya kan error ya.

**[42:14 – 42:16]** Salah tebak itu kan error sebenarnya.

**[42:17 – 42:18]** Sebenarnya kan begitu.

**[42:18 – 42:20]** Tapi gak bisa seperti itu statementnya.

**[42:20 – 42:22]** Biarlah yang regresi tetap disebut error.

**[42:23 – 42:24]** Biarlah yang

**[42:24 – 42:26]** klasifikasi disebutnya

**[42:26 – 42:28]** true positive atau akurasi.

**[42:30 – 42:32]** Jangan sampai nanti klastering

**[42:32 – 42:34]** membahas akurasi.

**[42:35 – 42:36]** Bukan akurasi yang diukur

**[42:36 – 42:38]** tapi silhouette index

**[42:38 – 42:39]** dan yang lain-lainnya tadi.

**[42:40 – 42:41]** Silhouette coefficient, Rand Index,

**[42:42 – 42:43]** mutual information, dan lain-lain ini.

**[42:43 – 42:45]** Targetnya jangan sampai salah hitung.

**[42:45 – 42:47]** Kenapa? Karena setiap

**[42:47 – 42:50]** cara, setiap metode

**[42:50 – 42:51]** itu punya

**[42:51 – 42:55]** metode pengukuran yang berbeda-beda

**[42:55 – 42:57]** nah setelah diukur

**[42:57 – 42:58]** performance-nya dapat

**[42:58 – 43:01]** ini yang saya tekankan berkali-kali

**[43:01 – 43:03]** lakukan perbandingan

**[43:03 – 43:04]** model

**[43:04 – 43:07]** ada model 1, model 2, model 3

**[43:07 – 43:09]** dibagi, dicek, isinya mana

**[43:09 – 43:11]** yang paling oke

**[43:11 – 43:15]** ini yang tugas kalian nanti itu ada

**[43:15 – 43:16]** di sini, yang banyaknya itu di sini

**[43:16 – 43:19]** sehingga nanti bisa ketemu pak, ternyata

**[43:19 – 43:21]** setelah saya melakukan cross-validation,

**[43:22 – 43:23]** saya melakukan klasifikasi

**[43:23 – 43:24]** menggunakan

**[43:24 – 43:26]** lima model,

**[43:26 – 43:29]** seluruhnya cross-validation, ternyata model dua

**[43:29 – 43:30]** yang paling baik, Pak, dari seluruhnya.

**[43:31 – 43:33]** Oke, in the end, kamu pakai model dua.

**[43:34 – 43:35]** Dalam kasus

**[43:35 – 43:37]** kamu, data setmu seperti itu,

**[43:38 – 43:39]** model dua yang paling bagus,

**[43:39 – 43:41]** maka model dua adalah yang

**[43:41 – 43:43]** di-choose model. Baru di-choose modelnya

**[43:43 – 43:44]** dipasang di deployment.

**[43:46 – 43:47]** Ini dia tugas besar kedua

**[43:47 – 43:49]** di sini kitarananya.

**[43:49 – 43:51]** oke

**[43:51 – 43:53]** membandingkan model, coba kita lihat

**[43:53 – 43:56]** pak, saya sudah menggunakan

**[43:56 – 43:58]** dua model pak, saya ngetes 10 kali

**[43:58 – 44:00]** yang model 1

**[44:00 – 44:02]** model 1 itu

**[44:02 – 44:03]** dari

**[44:03 – 44:07]** 10 kali uji, 1, 2, 3, 4, 5, 6

**[44:07 – 44:08]** 6 kali dia valid pak

**[44:08 – 44:10]** sehingga akurasi saya

**[44:10 – 44:12]** sampai pak 60

**[44:12 – 44:13]** 60%

**[44:13 – 44:16]** sedangkan saya pakai model yang kedua

**[44:16 – 44:18]** konfigurasinya

**[44:18 – 44:20]** berbeda nih, saya pakai model kedua

**[44:20 – 44:22]** dengan data uji yang sama, data training yang sama

**[44:22 – 44:25]** saya hanya mendapatkan 5 kali

**[44:25 – 44:28]** yang valid, saya dapat

**[44:28 – 44:30]** perbandingannya, kalau saya pakai model 1

**[44:30 – 44:32]** akurasi saya 60, kalau saya pakai

**[44:32 – 44:34]** model 2 akurasi saya 50

**[44:34 – 44:36]** jawabannya adalah, kalau berdasarkan

**[44:36 – 44:38]** akurasi, saya akan menggunakan

**[44:38 – 44:41]** model 1, balik lagi

**[44:41 – 44:42]** bisnis intelijennya apa?

**[44:42 – 44:44]** bisnis understandingnya tadi apa?

**[44:45 – 44:46]** kalau cuma sekedar akurasi, it's okay

**[44:46 – 44:48]** ya sudah, berdasarkan akurasi

**[44:48 – 44:50]** kamu menentukan kesimpulanmu

**[44:50 – 44:54]** Tapi kalau berdasarkan tadi, misalnya credit card fraud,

**[44:55 – 44:57]** berdasarkan data itu, maka kamu harus memikirkan,

**[44:57 – 44:59]** oh recallnya lebih penting.

**[44:59 – 45:01]** Bandingin recall satu dibandingin sama recall dua.

**[45:02 – 45:03]** Oke?

**[45:03 – 45:05]** Kemudian, ini lagi tren nih, satu nih.

**[45:05 – 45:07]** Ini baru saya tambahin hari ini nih.


### Slide 48/49: Ablation Study & Ensemble Learning (`Video 45:06 – 47:47`)

**[45:08 – 45:09]** Ah, saya tambahin.

**[45:09 – 45:10]** Ablation study.

**[45:10 – 45:11]** Ini lagi ngetren banget nih.

**[45:12 – 45:16]** Suka di paper, saya kemarin dalam dua hari tiga paper.

**[45:16 – 45:19]** Saya submit, saya olah secara PC.

**[45:19 – 45:20]** Permintaannya gak jauh-jauh dari sini.

**[45:20 – 45:22]** lakukan Ablation Study.

**[45:22 – 45:23]** Apa sih Ablation Study?

**[45:24 – 45:27]** Misal, saya punya 19 fitur.

**[45:28 – 45:31]** Kan saya udah lakukan fitur selection ya.

**[45:31 – 45:34]** Mau pakai heatmap, mau pakai fitur importance, terserah.

**[45:35 – 45:38]** Sehingga saya punya keputusan bahwa saya pakai 5.

**[45:38 – 45:41]** Saya pakai 5 fitur saja yang bagus-bagusnya saja.

**[45:42 – 45:44]** Pertanyaannya, lakukan Ablation Study.

**[45:45 – 45:46]** Gimana kalau 6?

**[45:46 – 45:47]** Gimana kalau 4?

**[45:48 – 45:49]** Gimana kalau 3?

**[45:49 – 45:50]** Efeknya yang mana yang bagus?

**[45:50 – 45:53]** sehingga disini kita harus menguji

**[45:53 – 45:55]** kalau kita menguji cuma pakai 3

**[45:55 – 45:57]** data kita seperti apa

**[45:57 – 45:59]** kita pakai 4 data kita seperti apa

**[45:59 – 46:01]** pakai 5 gimana

**[46:01 – 46:05]** dari 3 pengujian tadi

**[46:05 – 46:06]** 3 training

**[46:06 – 46:07]** 3 model tadi

**[46:07 – 46:09]** itu kita bisa lihat pak

**[46:09 – 46:11]** ternyata berdasarkan

**[46:11 – 46:13]** fitur importance kita bisa ambil 5

**[46:13 – 46:15]** tapi ternyata gitu saya tambahin 6

**[46:15 – 46:17]** akurasinya lebih bagus pak

**[46:17 – 46:20]** sehingga kita bisa menang

**[46:20 – 46:22]** disitu, kita bisa

**[46:22 – 46:24]** punya statement bahwa 6 itu adalah

**[46:24 – 46:26]** yang terbaik, 6 model itu

**[46:26 – 46:28]** penggunaan 6 fitur itu

**[46:28 – 46:29]** adalah yang terbaik

**[46:29 – 46:31]** gitu, ablation study

**[46:31 – 46:34]** kemudian bisa jadi

**[46:34 – 46:36]** Pak, kami menggunakan ensemble learning

**[46:36 – 46:37]** Pak, pernah dengar ensemble learning

**[46:37 – 46:40]** kita menggabungkan beberapa metode menjadi

**[46:40 – 46:42]** satu, ada

**[46:42 – 46:43]** di paper yang saya bahas di

**[46:43 – 46:45]** 2024 akhir

**[46:45 – 46:47]** saya lihat 2024 akhir

**[46:47 – 46:49]** traffic prediction

**[46:49 – 46:51]** enhancement apa

**[46:51 – 46:53]** saya memvote dari 29 model

**[46:53 – 46:55]** saya udah bahas ini, 29 model

**[46:55 – 46:57]** saya vote yang mana yang terbaik

**[46:57 – 46:59]** terus kemudian saya vote lagi yang mana yang terbaik

**[46:59 – 47:01]** dua kali

**[47:01 – 47:03]** ensemble

**[47:03 – 47:04]** yang pertama

**[47:04 – 47:08]** kualifikasi, yang kedua ensemble

**[47:08 – 47:09]** nah

**[47:09 – 47:11]** saya pakai 6

**[47:11 – 47:14]** di paper itu memang gak ditanya, kebetulan waktu itu

**[47:14 – 47:15]** gak ada cerita tentang

**[47:15 – 47:18]** ablation study, disini

**[47:18 – 47:20]** sekarang udah trendnya ablation study, akan ditanya

**[47:20 – 47:22]** Mas, kenapa kamu pakai 6 machine learning?

**[47:23 – 47:24]** Coba 5, apa yang terjadi?

**[47:24 – 47:26]** Apakah akurasi final mau akan meningkat?

**[47:26 – 47:27]** Atau seperti apa?

**[47:28 – 47:31]** Nah, ini yang harus kita lakukan.

**[47:31 – 47:34]** Sebelum kita menentukan ini, model yang kita pakai,

**[47:34 – 47:36]** kita harus menentukan, meyakinkan bahwa

**[47:36 – 47:38]** hasil Ablation Study kita itu adalah

**[47:38 – 47:41]** apa yang kita usulkan adalah yang terbaik.

**[47:43 – 47:45]** Ini penting nih, kalau kata saya ini sekarang lagi penting.

**[47:47 – 47:48]** Oke, in the end.


### Slide 49/49: Kesimpulan & Penutup Materi (`Video 47:48 – 51:11`)

**[47:48 – 47:49]** Kesimpulan.

**[47:49 – 47:54]** Setiap pendekatan Machine Learning dapat digunakan pada data set yang berbeda

**[47:54 – 47:58]** Sehingga memiliki metode pengukuran yang berbeda-beda

**[47:59 – 48:00]** Bisa berbeda

**[48:01 – 48:03]** Kemudian lakukan cross-validation

**[48:03 – 48:10]** Saya, kalau diklasifikasi kita jelas bisa melakukan cross-validation

**[48:10 – 48:12]** Kalau di regresi, kalau time series

**[48:12 – 48:16]** Kayaknya bentuknya bukan cross-validation yang dilipat-lipat

**[48:16 – 48:18]** Dicocok-cocokin

**[48:18 – 48:20]** karena biasanya kalau regresi kan

**[48:20 – 48:21]** arahnya bisa jadi time series ya

**[48:21 – 48:24]** jadi itu bisa jadi kayak timingnya

**[48:24 – 48:26]** windownya yang digeser-geser

**[48:26 – 48:28]** misal data kita dari

**[48:28 – 48:30]** tahun 2000 sampai

**[48:30 – 48:32]** 2010, misal

**[48:32 – 48:34]** saya bikin trainingnya ada 2006

**[48:34 – 48:35]** untuk mengprediksi 2007

**[48:35 – 48:38]** yang berikutnya saya trainingnya 2001

**[48:38 – 48:40]** sampai 2007

**[48:40 – 48:42]** saya bikin 2006

**[48:42 – 48:44]** 2006

**[48:44 – 48:45]** ya digeser setahun lagi

**[48:45 – 48:48]** digeser setahun, digeser setahun, dapatlah error ntar-rata

**[48:48 – 48:50]** itu bisa, begitu juga bisa

**[48:50 – 48:54]** seleksi model dapat dilakukan dengan

**[48:54 – 48:55]** membandingkan

**[48:55 – 48:59]** performansi dari setiap model yang diimplementasi

**[48:59 – 49:02]** seleksi model, jadi jangan

**[49:02 – 49:05]** ambil kesimpulan, apalagi di TA

**[49:05 – 49:06]** Pak, kami mau

**[49:06 – 49:08]** menggunakan decision tree, kenapa?

**[49:08 – 49:10]** paling gampang, gak bisa

**[49:10 – 49:12]** itu gak bisa, tapi

**[49:12 – 49:14]** Pak, kenapa pakai decision tree?

**[49:14 – 49:16]** setelah kami melakukan pengujian

**[49:16 – 49:19]** decision tree memberikan performance yang paling

**[49:19 – 49:20]** bagus untuk data set ini

**[49:20 – 49:23]** maka itu adalah

**[49:23 – 49:24]** konklusi finalnya

**[49:24 – 49:29]** setelah terpilih, maka siap

**[49:29 – 49:30]** untuk deploy

**[49:30 – 49:34]** oke, kira-kira

**[49:34 – 49:36]** seperti itu saja, selesai

**[49:36 – 49:41]** gitu ya, kira-kira ya

**[49:41 – 49:44]** pas, kira-kira

**[49:44 – 49:46]** materinya satu jam, sedikit saya cepatkan

**[49:46 – 49:47]** karena saya mau

**[49:47 – 49:49]** ke bawah lagi memantau

**[49:49 – 49:52]** capstone design

**[49:52 – 50:08]** Oke, kemarin saya lihat ada yang mau presentasi ya.


### Sesi 5 — Pengumuman Jadwal Presentasi & Presensi Kelas (`Video 50:00 – 57:02`)

**[50:09 – 50:13]** Hari ini saya punya jadwal kira-kira habis makan siang sedikit gitu ya.

**[50:13 – 50:18]** Ini setengah 11, gak lama lagi nanti saya mau ke bawah.

**[50:19 – 50:20]** Bisa jadi setengah 12 saya balik ke atas.

**[50:21 – 50:26]** Ya mungkin sekitar jam 12.45 mungkin bisa gitu ya.

**[50:28 – 50:31]** 12.45 boleh nanti ke sini kalau ada yang mau.

**[50:31 – 50:34]** Atau tadi ada yang minta untuk besok

**[50:34 – 50:36]** Silakan standby saja.

**[50:36 – 50:38]** Kalau untuk besok silahkan standby

**[50:38 – 50:40]** Oke

**[50:40 – 50:45]** Ini saya presensi dulu

**[50:45 – 50:46]** Data-data hadir

**[50:46 – 50:49]** Hari ini

**[50:49 – 50:52]** 17 Desember

**[50:52 – 51:28]** Mengisi presensi/BAP Data Sains dan Analisis

**[51:28 – 51:32]** Oke pertemuan ke-14

**[51:32 – 51:38]** Sesuaikan materinya ke-14

**[51:38 – 51:39]** Evaluasi

**[51:39 – 51:40]** Udah sama lagi

**[51:40 – 51:44]** Oke

**[51:44 – 51:46]** Rafi Ibrahim ada

**[51:46 – 51:52]** Tolong dikasih tau ya siapa yang ikut capstone di bawah ya

**[51:52 – 51:53]** Saya gak hafal semuanya

**[51:53 – 51:56]** Oke, Ferdi Jova ada

**[51:56 – 51:57]** Hadir, Pak

**[51:57 – 52:00]** Oke

**[52:00 – 52:02]** Vernando Pramudia ada

**[52:02 – 52:05]** Hadir, Pak

**[52:05 – 52:08]** Marsha Islami

**[52:08 – 52:10]** Capstone rasanya ya

**[52:10 – 52:11]** Hadir, Pak

**[52:11 – 52:13]** Di bawah ya, Marsha ya

**[52:13 – 52:15]** Ya, di bawah, Pak

**[52:15 – 52:16]** Oke

**[52:16 – 52:18]** Rafi Ibrahim ada di bawah, enggak

**[52:18 – 52:22]** Kenapa, Pak

**[52:22 – 52:23]** Rafi Ibrahim

**[52:23 – 52:27]** Rafi Ibrahim ya ada di bawah juga Pak

**[52:27 – 52:28]** Ada di bawah juga

**[52:28 – 52:29]** Oke

**[52:29 – 52:30]** Nabila Meizahra

**[52:30 – 52:32]** Hadir Pak

**[52:32 – 52:36]** Faisal Basir

**[52:36 – 52:39]** Hadir Pak

**[52:39 – 52:43]** Fahmi Husaini Umbara

**[52:43 – 52:46]** Hadir

**[52:48 – 52:52]** Heziran hadir

**[52:52 – 52:53]** Hadir Pak

**[52:53 – 52:55]** Maheswara hadir

**[52:55 – 52:58]** Hadir Pak

**[52:58 – 52:59]** Prisilia

**[52:59 – 53:01]** Hadir Pak

**[53:01 – 53:04]** Reza Herdiana Putra

**[53:04 – 53:07]** Hadir Pak

**[53:07 – 53:11]** Irhan Fadil Hatidi

**[53:11 – 53:14]** Hadir Pak

**[53:14 – 53:15]** Oke

**[53:15 – 53:17]** Divya Tanjung

**[53:17 – 53:19]** Hadir Pak

**[53:19 – 53:23]** Nawal Maula Putri

**[53:23 – 53:25]** Hadir Pak

**[53:25 – 53:27]** Oke

**[53:27 – 53:31]** Muhammad Saifullah Zidane Dinar

**[53:31 – 53:32]** Hadir Pak

**[53:32 – 53:35]** Raditya Satria

**[53:35 – 53:37]** Satrama

**[53:37 – 53:38]** Hadir Pak

**[53:38 – 53:42]** Najuan Muhammad

**[53:42 – 53:45]** Hadir Pak

**[53:45 – 53:47]** Salosa Amri Pamungkas

**[53:47 – 53:49]** Faiz, ada Faiz?

**[53:59 – 54:00]** Gak ada Faiz

**[54:00 – 54:03]** Firdaus Arief Ramadhani

**[54:03 – 54:05]** Hadir Pak

**[54:05 – 54:11]** Muhammad Fatihuddin Albanjari

**[54:11 – 54:14]** Hadir Pak

**[54:14 – 54:16]** Sheikh Hatami

**[54:16 – 54:22]** Hadir Pak, hadir

**[54:22 – 54:23]** Oke

**[54:23 – 54:25]** Dari Amar Zaki

**[54:25 – 54:27]** Satu di Faiz Pak

**[54:27 – 54:32]** Ronald Christian Dwi Karis

**[54:32 – 54:33]** Hadir Pak

**[54:33 – 54:36]** Dimas Judanto Syaputra

**[54:36 – 54:38]** Hadir Pak

**[54:38 – 54:42]** Muhammad Amar Zaki

**[54:42 – 54:43]** Hadir Pak

**[54:43 – 54:50]** Fandy Rifky Melani Saputra

**[54:50 – 54:52]** Hadir Pak

**[54:52 – 54:54]** Zacky Yusup Hakim

**[54:54 – 54:56]** Hadir Pak

**[54:56 – 55:00]** Noval Cahya Ramadana

**[55:00 – 55:02]** Hadir Pak

**[55:02 – 55:04]** Atah

**[55:04 – 55:06]** Hadir Pak

**[55:06 – 55:10]** Muhammad Agil Saefudin

**[55:10 – 55:14]** Hadir Pak

**[55:14 – 55:15]** Agil, ada Agil

**[55:15 – 55:16]** Hadir Pak

**[55:16 – 55:18]** M. Marcheliano Taji Suryana

**[55:18 – 55:22]** Hadir Pak

**[55:22 – 55:23]** Hadir

**[55:23 – 55:25]** Hasmi Muhammad Bakir

**[55:25 – 55:28]** Hadir Pak

**[55:28 – 55:31]** Rahmat Hamdi Siregar

**[55:31 – 55:34]** Hadir Pak

**[55:34 – 55:36]** Al Qorni

**[55:36 – 55:42]** Daffa Hermansyah

**[55:42 – 55:44]** Hadir Pak

**[55:44 – 55:47]** Imade Marcelo

**[55:47 – 55:49]** Hadir Pak

**[55:49 – 55:50]** Ni Wayan Sachi

**[55:50 – 55:54]** Hadir Pak

**[55:54 – 55:57]** Khalif Rifandi ada

**[55:57 – 55:58]** Hadir Pak

**[55:58 – 55:59]** Khaled

**[55:59 – 56:01]** Hadir Pak

**[56:01 – 56:04]** Satriwa Arjuna

**[56:04 – 56:05]** Hadir Pak

**[56:05 – 56:09]** Zidan, Faizan, Ramadan

**[56:09 – 56:11]** Hadir Pak

**[56:11 – 56:15]** Dedy Vanhoutand Manullang

**[56:15 – 56:17]** Hadir Pak

**[56:17 – 56:19]** Oke, Nafis Rafti

**[56:19 – 56:25]** Gak ada, Nafis Rafti

**[56:25 – 56:29]** Yuliani, Rafli Fasha

**[56:29 – 56:32]** Tio Ramansyah

**[56:32 – 56:33]** Hadir Pak

**[56:33 – 56:35]** Mana Tio ada?

**[56:36 – 56:37]** Hadir Pak

**[56:37 – 56:38]** Oke

**[56:41 – 56:43]** Saya sudah submit BAP.

**[56:43 – 56:45]** Yes, siapa?

**[56:46 – 56:48]** Faiz Rohadi hadir Pak

**[56:48 – 56:49]** mic-nya lagi gak bisa

**[56:49 – 56:50]** masa?

**[56:52 – 56:53]** gak ada di mic-nya kok Pak

**[56:53 – 56:54]** Faiz Rohadi

**[56:54 – 56:56]** mana gak ada

**[56:56 – 56:58]** itu Pak tuh

**[56:58 – 57:01]** oke udah

**[57:01 – 57:02]** udah saya hadirkan


### Sesi 6 — Arahan Akhir Tubes 1, Tubes 2, Jadwal UAS & Penutup (`Video 57:02 – 60:52`)

**[57:02 – 57:03]** oke

**[57:03 – 57:05]** secara materi

**[57:05 – 57:06]** sudah selesai semua

**[57:06 – 57:08]** Perkuliahan Data Science

**[57:08 – 57:09]** gitu ya

**[57:09 – 57:11]** jadi saya juga mohon maaf

**[57:11 – 57:12]** kalau hari pertemuan terakhir

**[57:12 – 57:13]** saya tidak

**[57:13 – 57:14]** masuk ke kelas

**[57:14 – 57:15]** gitu ya

**[57:15 – 57:16]** tapi insya Allah

**[57:16 – 57:19]** materinya sudah komplit semua

**[57:19 – 57:20]** silakan dimaksimalkan

**[57:20 – 57:22]** dari apa yang bisa

**[57:22 – 57:23]** yang sudah saya sampaikan

**[57:23 – 57:25]** silakan dimaksimalkan

**[57:25 – 57:26]** untuk mengerjakan tugas besar 2

**[57:26 – 57:30]** kemudian untuk pertemuan 13

**[57:30 – 57:31]** tidak perlu diganti

**[57:31 – 57:33]** akan saya hadirkan saja semuanya

**[57:33 – 57:35]** saya gunakan untuk silakan

**[57:35 – 57:36]** mengerjakan tugas besarnya ya

**[57:36 – 57:39]** kemudian sebagai informasi

**[57:39 – 57:40]** sekitar tanggal

**[57:40 – 57:44]** kita tuh uas tanggal

**[57:44 – 57:48]** tanggal berapa kita uas itu

**[57:48 – 57:51]** Januari 2027

**[57:51 – 57:53]** tanggal 4 ya, kalau saya tanggal 4 sampai tanggal 9

**[57:53 – 57:55]** oke, ini

**[57:55 – 57:57]** masih banyak yang belum berhasil

**[57:57 – 58:00]** mencocokkan jadwal dengan saya untuk presentasi

**[58:00 – 58:01]** nah ini tolong sekalian

**[58:01 – 58:03]** coba dicari terus

**[58:03 – 58:05]** jadwalnya, sampai saya bisa

**[58:05 – 58:07]** gitu ya, kita sama-sama bisa, kalian presentasi

**[58:07 – 58:08]** saya juga hadir disini

**[58:08 – 58:11]** tapi sayangnya, saya nanti

**[58:11 – 58:13]** hanya ada standby disini

**[58:13 – 58:16]** dari tanggal 4 sampai tanggal

**[58:16 – 58:17]** 9

**[58:17 – 58:25]** Seingin saya sih masih ada waktu nanti untuk sampai nilai di tanggal 18 sampai tanggal 21-22 gitu ya

**[58:25 – 58:26]** Untuk sampai nilai terakhir

**[58:26 – 58:31]** Jadi minggu depan kan Flexible Week

**[58:31 – 58:37]** Tanggal 28 itu satu minggu setelah Flexible Week

**[58:37 – 58:40]** Itu masa pengumpulan Tubes 2 ya

**[58:40 – 58:46]** Nah jadi saya mengharapkan di minggu ini

**[58:46 – 58:48]** Minggu ini

**[58:48 – 58:51]** Di tanggal 28-an itu juga boleh gitu ya

**[58:51 – 58:54]** Nanti sambil paralel sebelum tahun baruan itu

**[58:54 – 58:55]** Terus dicicil ya

**[58:55 – 58:57]** Karena saya sudah tidak ada masuk ke kelas sama sekali

**[58:57 – 59:00]** Begitu juga di proposal

**[59:00 – 59:01]** Saya sudah tidak masuk kelas lagi

**[59:01 – 59:05]** Ini saya minta untuk persiapan:

**[59:05 – 59:09]** Presentasi tugas besar 1

**[59:09 – 59:10]** Sudah selesai di minggu 28

**[59:10 – 59:12]** Semuanya gitu ya

**[59:12 – 59:14]** Minggu tanggal 28-an itu sudah selesai semua

**[59:14 – 59:15]** Kemudian di tanggal 4

**[59:15 – 59:17]** langsung rally di Tubes 2

**[59:17 – 59:20]** jadi deadline pengumpulan Tubes 1 [catatan: merujuk lisan saat membahas Tubes 1 & 2 paralel]

**[59:20 – 59:21]** di tanggal 28

**[59:21 – 59:24]** saya kasih tanggal 30 deh

**[59:24 – 59:26]** dari 31-nya siap-siap

**[59:26 – 59:27]** bakar-bakar sate kan kalian

**[59:27 – 59:30]** baruan, tapi 30-nya

**[59:30 – 59:31]** silahkan diselesaikan dulu

**[59:31 – 59:33]** laporannya dikumpulkan

**[59:33 – 59:37]** kemudian presentasi Tubes 2

**[59:37 – 59:39]** bisa mulai tanggal 4 sampai tanggal 8

**[59:39 – 59:41]** terus kemudian di tanggal 10

**[59:41 – 59:43]** sampai 16 saya tidak ada di tempat

**[59:43 – 59:45]** nanti bisa lagi

**[59:45 – 59:47]** harusnya di tanggal 18 sampai tanggal 20an itu.

**[59:48 – 59:49]** Untuk presentasi Tubes 2.

**[59:50 – 59:53]** Oke, mungkin segitu saja yang bisa saya sampaikan.

**[59:54 – 59:59]** Pertemuan 15 itu nanti akan digantikan dengan jatahnya presentasi.

**[59:59 – 60:00]** 16 juga seperti itu kira-kira.

**[60:02 – 60:04]** Kira-kira itu saja yang bisa saya sampaikan.

**[60:05 – 60:10]** Lebih dan kurangnya saya mohon maaf jika ada kesalahan

**[60:10 – 60:12]** di sisi penjadwalan, delivery materi,

**[60:12 – 60:15]** Di sisi sulitnya menemui saya untuk presentasi

**[60:15 – 60:16]** Saya disclaimer di semua

**[60:16 – 60:17]** Mohon maaf

**[60:17 – 60:20]** Sampai jumpa lagi

**[60:20 – 60:21]** Mungkin di

**[60:21 – 60:24]** Kuliahan semester depan

**[60:24 – 60:25]** Tidak ada saya yang mengajar

**[60:25 – 60:27]** Selain data science untuk mata kuliah pilihan

**[60:27 – 60:29]** Mungkin di sidang TA

**[60:29 – 60:32]** Oke kira-kira seperti itu saja

**[60:32 – 60:34]** Yang bisa saya sampaikan hari ini

**[60:34 – 60:37]** Terima kasih atas kehadiran rekan-rekan semua

**[60:37 – 60:38]** Sampai jumpa lagi

**[60:38 – 60:41]** Di perkuliahan yang lainnya

**[60:41 – 60:42]** Assalamualaikum warahmatullahi wabarakatuh

**[60:42 – 60:46]** Terima kasih Pak

**[60:46 – 60:47]** Yaudah

**[60:47 – 60:48]** Sama-sama

---

*Status: Selesai & tersinkronisasi penuh ke video MP4 (`00:00 – 60:48`) — 1474 segmen, 6,358 kata, 48 slide PPT (`Slide 2–49/49`) terpetakan ke PDF & PNG.*
