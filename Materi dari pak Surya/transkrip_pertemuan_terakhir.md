# Transkrip Lengkap Tanpa Sensor — Pertemuan Terakhir Data Sains

> **Catatan:** Transkrip verbatim otomatis (*uncensored*) yang dihasilkan secara lokal menggunakan `faster-whisper`.

## Metadata Rekaman

| Atribut | Keterangan |
| :--- | :--- |
| **File Sumber** | `C:\Users\LENOVO\Documents\Data Sains\Materi dari pak Surya\dsa_last_audio.mp3` |
| **Ukuran File** | `20.42 MB` (`21,407,373 byte`) |
| **Durasi Audio** | `59:28` (`3567.80 detik`) |
| **Model** | `large-v3-turbo` (`cpu`, `int8`, `beam_size=1`, `vad_filter=True`) |
| **Bahasa** | `id` (probabilitas `1.000`) |
| **Waktu Mulai Transkripsi** | `2026-12-23 18:34:27` |

---

## Transkrip Lengkap

**[00:00 – 00:01]** Semuanya ada di dalam Bullseye.

**[00:02 – 00:06]** Jadi dia kita sebut, oke dia akurat, tapi dia nggak presisi.

**[00:06 – 00:07]** Kenapa? Nggak ngumpul datanya.

**[00:08 – 00:13]** Nah, untuk yang nomor tiga, ini yang terlihat bahwa dia tidak akurat dan tidak presisi.

**[00:13 – 00:18]** Kenapa? Ada yang keluar, ngumpulnya nggak padat gitu ya.

**[00:18 – 00:22]** Nah, sedangkan yang terakhir, nomor empat, dia presisi dan dia akurat.

**[00:22 – 00:24]** Ngumpul semua di tengah, tepat gitu ya.

**[00:25 – 00:27]** Nah, ini dia yang kita cari sebetulnya.

**[00:27 – 00:29]** Kalau bisa, kita mendapatkan

**[00:29 – 00:32]** Akurasinya tinggi, presisinya juga tinggi

**[00:32 – 00:34]** Itu yang kita pengenkan

**[00:34 – 00:36]** Gimana cara nentuinnya?

**[00:36 – 00:38]** Kita menggunakan yang namanya Confusion Matrix

**[00:38 – 00:41]** Nah, kalau untuk klasifikasi

**[00:41 – 00:43]** Kita bisa menentukan bahwa

**[00:43 – 00:45]** Ini data aslinya betul

**[00:45 – 00:47]** Saya tebaknya betul atau salah

**[00:47 – 00:50]** Nah, kita bisa bikin tabel seperti ini

**[00:50 – 00:53]** Nah, kita bisa bikin tabel seperti ini

**[00:53 – 00:56]** Jadi, mana aktual, mana predicted

**[00:56 – 01:02]** Kita bisa lihat kalau aktualnya positif, tebakannya positif, maka kita sebut dia dengan true positive.

**[01:03 – 01:08]** Kalau aktualnya negatif, tebakannya positif, jadi false negative.

**[01:08 – 01:11]** Dia salah, tapi hasil-hasilnya itu negatif.

**[01:12 – 01:22]** Nah, ketika dia tebakannya itu negatif, aktualnya dia positif, maka dia bilang saya itu salah tebak, aslinya itu positif.

**[01:22 – 01:24]** Maka disebut dengan false positive.

**[01:24 – 01:28]** Nah ketika kedua-duanya salah, dia benar.

**[01:29 – 01:32]** Nebaknya benar, tapi sebenarnya jawabannya itu salah.

**[01:33 – 01:34]** Tebakannya tepat, jawabannya salah.

**[01:35 – 01:37]** Maka disebut dengan true negative.

**[01:37 – 01:39]** Salah gak true negative? Tidak.

**[01:39 – 01:42]** Karena dia menebak yang tepat.

**[01:43 – 01:44]** Jadi dibilang enggak, ya enggak.

**[01:44 – 01:45]** Iya, iya, iya.

**[01:46 – 01:47]** Nah kira-kira seperti itu.

**[01:47 – 01:48]** Nah mungkin ini ilustrasi nih.

**[01:49 – 01:52]** Ini ada ibu-ibu hamil ceritanya.

**[01:52 – 01:55]** kata dokternya you are pregnant

**[01:55 – 01:57]** perutnya udah

**[01:57 – 01:58]** hamil, udah keliatan nih

**[01:58 – 02:00]** ketika dokternya bilang you are pregnant

**[02:00 – 02:02]** itu betul, keadaan itu betul

**[02:02 – 02:05]** tapi ketika si dokternya bilang

**[02:05 – 02:06]** kamu gak hamil

**[02:06 – 02:09]** tapi sebenarnya perutnya udah membesar

**[02:09 – 02:10]** nah itu

**[02:10 – 02:12]** mencirikan bahwa oh salah

**[02:12 – 02:13]** berarti

**[02:13 – 02:15]** itu salah

**[02:15 – 02:18]** berarti itu satu

**[02:18 – 02:20]** tadi false negative

**[02:20 – 02:22]** kemudian yang digambar kedua

**[02:22 – 02:24]** ada bapak-bapak

**[02:24 – 02:26]** dia bilang you're pregnant

**[02:26 – 02:28]** kata dokternya, kan bapak laki-laki

**[02:28 – 02:30]** gak mungkin pregnant, jadi

**[02:30 – 02:32]** dia error, dia salah

**[02:32 – 02:33]** gitu ya

**[02:33 – 02:36]** jadi ini juga jadi permasalahan

**[02:36 – 02:38]** tapi ketika

**[02:38 – 02:40]** si dokternya bilang you're not pregnant

**[02:40 – 02:42]** ya emang bener

**[02:42 – 02:44]** laki-laki gak mungkin hamil

**[02:44 – 02:45]** ceritanya gitu kan

**[02:45 – 02:47]** sehingga ya sudah ini tepat

**[02:47 – 02:50]** jadi sebenarnya ilustrasinya

**[02:50 – 02:52]** Itu arahkan ke confusion matrix.

**[02:53 – 02:54]** Nah, kita lihat akurasi.

**[02:54 – 02:56]** Akurasi rumusnya by default itu adalah

**[02:56 – 02:59]** semua yang ditebak dengan benar,

**[03:00 – 03:01]** true positive dan true negative,

**[03:01 – 03:02]** dibagi semua data.

**[03:03 – 03:05]** Misalnya data kita ada 100,

**[03:05 – 03:07]** maka pembagi kita ada 100.

**[03:08 – 03:10]** Yang di atas itu hanya yang dibutuhkan saja.

**[03:10 – 03:13]** Jadi hanya true positive dan true negative saja.

**[03:17 – 03:19]** Targetnya adalah mengumpul seberapa baik

**[03:19 – 03:22]** modal dapat memprediksi kelas dari suatu instance.

**[03:22 – 03:25]** jadi targetnya saya bisa nebak dengan tepat

**[03:25 – 03:26]** udah itu aja

**[03:26 – 03:29]** nah tapi masalahnya

**[03:29 – 03:31]** kita lihat yang di bagian bawah

**[03:31 – 03:32]** contoh use case nya

**[03:32 – 03:35]** pada sistem deteksi spam email

**[03:35 – 03:36]** itu gak bisa cuman sekedar

**[03:36 – 03:38]** oke saya tepat

**[03:38 – 03:41]** kenapa? karena spam dibilang spam

**[03:41 – 03:43]** not spam dibilang not spam

**[03:43 – 03:46]** itu agak rancu

**[03:46 – 03:47]** kenapa? karena

**[03:47 – 03:49]** yang not spam itu harusnya

**[03:49 – 03:50]** jauh lebih banyak daripada

**[03:50 – 03:52]** yang spam. Sehingga

**[03:52 – 03:54]** itu bisa jadi salah.

**[03:55 – 03:56]** Statementnya, jangan pakai akurasi

**[03:56 – 03:58]** jika distribusi kelas tidak seimbang.

**[03:59 – 04:01]** Bukan jangan dipakai,

**[04:01 – 04:03]** boleh dipakai di state.

**[04:03 – 04:04]** Tapi perlu diingat bahwa

**[04:04 – 04:07]** nilai akurasi itu nggak sebagus itu

**[04:07 – 04:09]** untuk mengukur distribusi kelas yang

**[04:09 – 04:11]** tidak seimbang. Sehingga

**[04:11 – 04:13]** tadi kita butuh yang dua lagi.

**[04:13 – 04:14]** Recall dan resisi.

**[04:15 – 04:17]** Karena akurasi tidak memperhitungkan

**[04:17 – 04:19]** imbalance kelas. Dia hanya menghitung

**[04:19 – 04:21]** iya dibilang iya, tidak dibilang tidak.

**[04:22 – 04:23]** Hanya sebatas itu saja.

**[04:27 – 04:31]** Tidak bisa memberikan gambaran akurat tentang model.

**[04:31 – 04:33]** Kemudian kita mengukur presisi.

**[04:34 – 04:35]** Mengukur presisi ini,

**[04:36 – 04:37]** dia tadi seperti yang saya bilang,

**[04:37 – 04:40]** dia hanya memperhitungkan nilai positifnya saja.

**[04:40 – 04:42]** Yang ditebak positifnya saja.

**[04:43 – 04:44]** Sorry, bukan yang ditebak positif.

**[04:45 – 04:47]** Yang outputnya positif.

**[04:47 – 04:48]** Aktualnya positif.

**[04:48 – 04:50]** Dia hanya berdasarkan data ini saja.

**[04:50 – 04:57]** Kalau akurasi dia menghitung data ini semua, kalau di presisi dia menghitung data ini saja, satu kolom ini saja.

**[04:58 – 05:03]** Sehingga pembaginya adalah yang benar di antara yang betul-betul benar.

**[05:04 – 05:06]** Jadi begitu cara menghitungnya di presisi.

**[05:07 – 05:12]** Tembakan yang true positive, benar bilang benar, dibagi seluruh data yang benar.

**[05:14 – 05:18]** Contoh use case bisa dipakai pada saat penipuan online.

**[05:18 – 05:20]** contohnya, presisi dapat digunakan untuk mengukur

**[05:20 – 05:22]** seberapa baik model, dapat memprediksi

**[05:22 – 05:24]** transaksi yang sebenarnya penipuan

**[05:24 – 05:26]** dengan benar. Jadi

**[05:26 – 05:28]** sejujurnya

**[05:28 – 05:30]** kita mengukur

**[05:30 – 05:32]** akurasi presisi recall F1

**[05:32 – 05:34]** di adu tabelnya

**[05:34 – 05:36]** nah, sebenarnya

**[05:36 – 05:38]** yang kita cari itu

**[05:38 – 05:40]** bukan hanya sebatas akurasi

**[05:40 – 05:42]** paling tinggi, tapi balik lagi

**[05:42 – 05:44]** waktu kita di pertemuan pertama

**[05:44 – 05:45]** statementnya adalah

**[05:45 – 05:50]** bisnis understanding kita apa, target kita mau apa.

**[05:50 – 05:53]** Kalau kita targetnya mau ngukur spam email,

**[05:54 – 05:56]** misalnya contoh, jangan pakai akurasi.

**[05:56 – 06:00]** Kenapa? Karena kejadian spam email itu kecil sebetulnya,

**[06:00 – 06:01]** tapi cukup mematikan.

**[06:02 – 06:05]** Misal, atau misalnya credit card fraud.

**[06:07 – 06:11]** Kejadiannya minim, tapi sekali kejadian parah.

**[06:11 – 06:13]** Nah ini yang harus disesuaikan.

**[06:13 – 06:15]** Sesuaikan, berarti kita gak bisa mengukur akurasi saja.

**[06:16 – 06:19]** Yang kita fokuskan, kita akan mengukur misalnya presisi atau recall.

**[06:19 – 06:20]** Salah satu dari itu.

**[06:21 – 06:23]** Nah, jangan pakai presisi.

**[06:24 – 06:25]** Ini dulu deh, prinsip.

**[06:25 – 06:27]** Jangan sampai menghukum orang yang tidak bersalah.

**[06:29 – 06:31]** Jangan sampai menghukum orang yang tidak bersalah.

**[06:35 – 06:38]** Tidak apa-apa, beberapa fraud tidak berhasil terdeteksi.

**[06:38 – 06:39]** Ini konsepnya kalau di prinsip.

**[06:40 – 06:43]** Jangan sampai deteksi yang salah dulu.

**[06:43 – 06:50]** Jangan pakai presisi jika tujuan dari model klasifikasi untuk memprediksi instans negatif dengan tepat.

**[06:51 – 06:56]** Atau ingin sebanyak-banyaknya mendeteksi instans positif walaupun risiko tidak tepatnya sedikit.

**[06:58 – 07:04]** Kemudian tidak menggunakan presisi sebagai metrik evaluasi tadi ya, untuk kasus-kasus tertentu seperti itu.

**[07:04 – 07:07]** Karena presisi tidak memperhitungkan nilai false negatif.

**[07:07 – 07:09]** nah, jadi dia

**[07:09 – 07:11]** karena dia tidak mengukur pos negatif

**[07:11 – 07:13]** aktualnya negatif, tapi ditebak

**[07:13 – 07:15]** positif, nah ini jadi bermasalah

**[07:15 – 07:17]** gitu ya, sehingga

**[07:17 – 07:19]** untuk kasus dataset kalian yang

**[07:19 – 07:21]** harusnya mengukur hal-hal seperti

**[07:21 – 07:23]** ini, presisi itu bukan

**[07:23 – 07:25]** metrik utama, gitu ya, bukan

**[07:25 – 07:27]** metrik utama yang harus dibahas

**[07:27 – 07:29]** oke, next ketiga recall

**[07:29 – 07:31]** ya, kalau recall ini

**[07:31 – 07:33]** TP per FN

**[07:33 – 07:35]** TP per FN, kesini dia

**[07:35 – 07:37]** dia sama perhitungan

**[07:37 – 07:50]** berapa yang benar-benar ditebak benar berdasarkan hasil prediksi yang positif.

**[07:54 – 07:59]** Digunakan ketika kita ingin mengetahui seberapa baik model dapat mendeteksi instant positif.

**[08:00 – 08:07]** Sistem deteksi kebocoran air, sensitivitas model dapat digunakan untuk mengukur seberapa baik model

**[08:07 – 08:10]** dapat mendeteksi kebocoran air dengan tepat.

**[08:11 – 08:13]** Konsepnya, fokusnya itu adalah

**[08:13 – 08:15]** ambil sebanyak-banyaknya,

**[08:15 – 08:16]** jangan sampai ada yang lolos.

**[08:16 – 08:17]** Salah nggak apa-apa.

**[08:18 – 08:20]** Kalau tadi, nggak boleh menghukum orang yang tidak salah.

**[08:21 – 08:23]** Kalau sekarang, salah nggak apa-apa.

**[08:23 – 08:27]** Daripada ketika salah tembak,

**[08:28 – 08:29]** akibatnya fatal.

**[08:32 – 08:35]** Kemudian, jangan pakai recall

**[08:35 – 08:37]** kalau ternyata kita memprediksi

**[08:37 – 08:39]** positif dengan tepat. Targetnya

**[08:39 – 08:41]** adalah memprediksi, mengukur hasil

**[08:41 – 08:42]** prediksi positif dengan tepat.

**[08:43 – 08:45]** Jadi kelihatan ya

**[08:45 – 08:46]** sebenarnya ketika kita mau

**[08:46 – 08:49]** let's say tadi di presisi

**[08:49 – 08:51]** kita membahasnya spam. Kalau spam

**[08:51 – 08:53]** tiba-tiba masuk ke email kita yang

**[08:53 – 08:55]** not spam, kayaknya

**[08:55 – 08:56]** masih gak apa-apa kan?

**[08:57 – 08:59]** Jadi yaudah, ternyata

**[08:59 – 09:01]** ketika kita menerima spam, kita tinggal report

**[09:01 – 09:02]** bahwa oh ini tuh spam.

**[09:02 – 09:04]** Gak bisa dipakai. Ini tuh

**[09:04 – 09:07]** spam. Nah, tapi

**[09:07 – 09:09]** ketika kita membahasnya recall, kartu kredit

**[09:09 – 09:11]** tadi, kartu kreditnya

**[09:11 – 09:13]** jangan sampai ini

**[09:13 – 09:15]** fraud. Kalau fraud, duit orang

**[09:15 – 09:17]** hilang. Sehingga

**[09:17 – 09:18]** ya pastikan,

**[09:19 – 09:20]** yang penting di-block dulu aja.

**[09:21 – 09:22]** Saya pernah kejadian itu. Mau

**[09:22 – 09:25]** bayar paper 6 juta apa ya, pakai

**[09:25 – 09:26]** kartu kredit, di-block.

**[09:26 – 09:28]** Di-reject. Kenapa?

**[09:28 – 09:30]** Ternyata dia default denied.

**[09:31 – 09:32]** Nah, dia memprediksi bahwa

**[09:32 – 09:35]** transaksi dari IT yang saya gunakan

**[09:35 – 09:37]** saat ini, itu transaksi

**[09:37 – 09:39]** fraud nih, area-areanya spam nih

**[09:39 – 09:39]** gitu ya

**[09:39 – 09:44]** transaksinya

**[09:44 – 09:45]** fraud nih, gitu ya

**[09:45 – 09:49]** sehingga by default di reject dulu

**[09:49 – 09:51]** gitu ya, nah daripada

**[09:51 – 09:53]** ternyata itu bener-bener kejadian

**[09:53 – 09:55]** bocor

**[09:55 – 09:57]** yang tanggung jawab siapa? bank tanggung jawab

**[09:57 – 09:59]** nasabahnya dirugikan, repot

**[09:59 – 10:00]** nah gitu ya

**[10:00 – 10:03]** jadi, udah saya mau pakai

**[10:03 – 10:04]** recall aja untuk mengukur itu

**[10:04 – 10:07]** Oke, yang keempat

**[10:07 – 10:12]** Oke, ini kombinasinya tadi ya

**[10:12 – 10:15]** Kombinasi tadi yang recall dan precision

**[10:15 – 10:17]** Karena sebenarnya kalau dilihat-lihat

**[10:17 – 10:19]** Dia agak bertolak belakang

**[10:19 – 10:21]** Agak bertolak belakang

**[10:21 – 10:23]** Recall dan precision sering dihitung bersamaan

**[10:23 – 10:25]** Untuk menggambarkan performance model

**[10:25 – 10:27]** Kombinasi yang mungkin untuk keduanya

**[10:27 – 10:29]** Low recall, low precision

**[10:29 – 10:31]** High recall, low precision

**[10:31 – 10:32]** Low recall, high precision

**[10:32 – 10:33]** High recall, high precision

**[10:33 – 10:34]** Kita lihat

**[10:34 – 10:37]** Low recall, low precision

**[10:37 – 10:40]** Artinya apa? Modelnya gak berjalan dengan baik

**[10:40 – 10:45]** Baik false negative atau false positive itu besar nilainya

**[10:45 – 10:46]** Sehingga true-nya kecil

**[10:46 – 10:54]** Sehingga model yang kita kembangkan ketika kita ketemu recallnya rendah, precisionnya rendah

**[10:54 – 10:56]** Sebenarnya jujurnya jelek

**[10:56 – 11:00]** Nah, kemudian high recall, low precision

**[11:00 – 11:03]** Sebagian besar data positif dapat dikenali dengan baik

**[11:03 – 11:05]** FN-nya rendah terlihat

**[11:05 – 11:08]** Tetapi banyak data negatif dikenali sebagai

**[11:08 – 11:09]** Post-positif

**[11:09 – 11:13]** Jadi ranahnya akan seperti ini

**[11:13 – 11:15]** Kemudian yang ketiganya

**[11:15 – 11:18]** Itu adalah low recall, high precision

**[11:18 – 11:22]** Banyak data teridentifikasi negatif

**[11:22 – 11:23]** Post-negatifnya besar

**[11:23 – 11:26]** Bagian besar data teridentifikasi positif

**[11:26 – 11:27]** Memang benar positif

**[11:27 – 11:29]** Yang terakhir

**[11:29 – 11:31]** High precision, high recall

**[11:31 – 11:33]** Ini target kita sebetulnya

**[11:33 – 11:38]** saya beberapa kali punya pengalaman mengukur

**[11:38 – 11:42]** hasil recall dan presisi itu sama

**[11:42 – 11:45]** hasil presisi dan recall itu sama

**[11:45 – 11:48]** ya sebetulnya 11-12

**[11:48 – 11:51]** ketika hasil data tebak-tebakannya itu pas

**[11:51 – 11:56]** ya mau dijungkir balikin juga akan mendapatkan presisi dan recall yang sama

**[11:56 – 11:58]** kalau udah begitu yaudah mau gimana

**[11:58 – 11:59]** sudah di tweak

**[11:59 – 12:03]** paling kita men-tweaknya pakai yang makro

**[12:03 – 12:05]** weighted, paling diarahinnya ke sana

**[12:05 – 12:06]** kalau dari scodingan

**[12:06 – 12:10]** oke, metrik yang keempat

**[12:10 – 12:12]** F1 score, tadi di state

**[12:12 – 12:14]** sebetulnya dia itu rata-rata

**[12:14 – 12:15]** tapi bukan rata-rata

**[12:15 – 12:18]** aritmetik, jadi ada dua, ada aritmetik

**[12:18 – 12:18]** ada

**[12:18 – 12:22]** satunya nih, harmonik

**[12:22 – 12:23]** gitu ya

**[12:23 – 12:25]** kalau aritmetik

**[12:25 – 12:27]** A tambah B bagi dua, selesai

**[12:27 – 12:29]** tapi kalau harmonik

**[12:29 – 12:31]** harmonik caranya begini

**[12:31 – 12:37]** Dari A dikali B ditambah A dibagi A tambah B dikali 2.

**[12:38 – 12:41]** Ini akan dapat ini namanya harmonik min namanya.

**[12:43 – 12:48]** Berguna jika ingin mendapatkan performa seimbang antara presisi dan decoll.

**[12:48 – 12:56]** Jadi untuk menentukan yang mana yang antara presisi dan decoll maka saya tengahnya tahu di titik berapa.

**[12:56 – 13:00]** jadi sebetulnya yang paling oke itu

**[13:00 – 13:02]** kita mengukurnya di F1 score

**[13:02 – 13:03]** sebetulnya

**[13:03 – 13:05]** tapi untuk mendapatkan F1 score

**[13:05 – 13:08]** kita bisa mendapatkan dulu recall dan precisionnya

**[13:08 – 13:11]** pada sistem deteksi plagiarisme

**[13:11 – 13:13]** F1 score dapat digunakan

**[13:13 – 13:14]** untuk mengukur seberapa baik model

**[13:14 – 13:17]** dapat memprediksi dokumen yang sebenarnya plagiat

**[13:17 – 13:18]** dengan tepat

**[13:18 – 13:22]** serta seberapa baik model yang dapat mendeteksi dokumen plagiat yang ada

**[13:22 – 13:23]** nah

**[13:23 – 13:26]** ini ilustrasinya Harmonic Mint

**[13:26 – 13:30]** Kalau aritmetik min, X tambah Y bagi 2

**[13:30 – 13:31]** Tadi ya, di tengah

**[13:31 – 13:33]** Persis di tengah, X sama Y bagi 2

**[13:33 – 13:35]** Nah, kalau di harmonik min

**[13:35 – 13:37]** Ternyata dia semacam

**[13:37 – 13:39]** Memberikan keseimbangan antara

**[13:39 – 13:41]** Oh, precision sama recall

**[13:41 – 13:42]** Gimana komposisinya

**[13:42 – 13:44]** Oh, recallnya lebih besar daripada precision

**[13:44 – 13:47]** Kalau secara average, kita lihat

**[13:47 – 13:49]** Yang di bawah nih ya

**[13:49 – 13:51]** Precision

**[13:51 – 13:53]** Sehat yang atas dulu deh, precision 1

**[13:53 – 13:55]** Recallnya 0, averagenya 0,5

**[13:55 – 13:56]** 1 tambah 0 bagi 2

**[13:56 – 13:57]** 0,5

**[13:57 – 13:59]** Harmonik minnya 0

**[13:59 – 13:59]** Kenapa?

**[14:00 – 14:01]** Yang diatas dikali

**[14:01 – 14:03]** Jadi 1 dikali 0

**[14:03 – 14:03]** 0

**[14:03 – 14:05]** 0 dibagi berapapun 0

**[14:05 – 14:07]** Tapi kalau kita lihat yang di bawah

**[14:07 – 14:09]** Precisionnya 0,2

**[14:09 – 14:11]** Recallnya 0,8

**[14:11 – 14:12]** Secara aritmetiknya

**[14:12 – 14:14]** Memang dia di 0,5

**[14:14 – 14:16]** Tapi secara harmonik minnya

**[14:16 – 14:17]** Dia gak di 0,5

**[14:17 – 14:19]** Tapi dia itu rata-rata

**[14:19 – 14:22]** Tapi dia itu rata-rata

**[14:22 – 14:23]** Oke

**[14:23 – 14:25]** Lihat lagi nih

**[14:25 – 14:29]** Aritmetik Min

**[14:29 – 14:29]** Yang sebelah kiri

**[14:29 – 14:32]** Ini ada

**[14:32 – 14:33]** Beli 3 topi

**[14:33 – 14:36]** Harganya 10, 17, sama 12

**[14:36 – 14:38]** Rata-rata harga topi adalah

**[14:38 – 14:41]** 10 tambah 17

**[14:41 – 14:42]** Tambah 12

**[14:42 – 14:43]** 39 dibagi 3

**[14:43 – 14:45]** 13 satunya

**[14:45 – 14:46]** Rata-ratanya 13

**[14:46 – 14:50]** Kemudian kalau beli 5 topi

**[14:50 – 14:53]** Harganya 8, 18, sama 16

**[14:53 – 14:55]** Ditambahin jadi

**[14:55 – 14:56]** 4 2 ujungnya

**[14:56 – 14:57]** 3

**[14:57 – 15:00]** 3 berapa itu

**[15:00 – 15:07]** kok saya ngeblank

**[15:07 – 15:08]** nah

**[15:08 – 15:11]** 26 26 tambah 16

**[15:11 – 15:13]** 4 2

**[15:13 – 15:14]** 4 2 bagi 3

**[15:14 – 15:17]** 4 2 bagi 3 14 7 kali 2 kan

**[15:17 – 15:19]** dapet itu rata-rata

**[15:19 – 15:20]** aritmetiknya

**[15:20 – 15:23]** tapi ketika kita tambahnya harmonik min

**[15:23 – 15:24]** gak seperti itu

**[15:24 – 15:27]** jadi harmonik minnya nanti dia akan cenderung

**[15:27 – 15:28]** kita akan

**[15:28 – 15:30]** kita banyak belinya ada di

**[15:30 – 15:32]** yang 10 nih

**[15:32 – 15:34]** yang 10 kan banyak kan kan

**[15:34 – 15:35]** sehingga yang 17 nya 1

**[15:35 – 15:37]** yang 12 nya 1, 10 nya banyak

**[15:37 – 15:40]** sehingga dia akan mengarahkan rata-ratanya

**[15:40 – 15:42]** itu sebenarnya akan ngumpul di harga 10

**[15:42 – 15:45]** ya itu yang terlihat di 11,8

**[15:45 – 15:46]** dia akan ngumpul

**[15:46 – 15:47]** di bagian sisi yang

**[15:47 – 15:49]** populasi paling banyak

**[15:49 – 15:52]** oke, kita lihat lagi

**[15:52 – 15:53]** nah

**[15:53 – 15:57]** ini, saya introduksi dulu

**[15:57 – 15:59]** ternyata yang kita tahu selama ini

**[15:59 – 16:00]** itu hanya F1 score

**[16:00 – 16:02]** F1

**[16:02 – 16:04]** Artinya apa? Seimbang

**[16:04 – 16:07]** Antara recall dan presisi

**[16:07 – 16:08]** Itu sama

**[16:08 – 16:11]** Nah ternyata ada yang namanya

**[16:11 – 16:12]** F0,5

**[16:12 – 16:14]** F1 dan F2

**[16:14 – 16:16]** F0,5

**[16:16 – 16:18]** F1 dan F2

**[16:18 – 16:20]** Ternyata F itu

**[16:20 – 16:22]** Digunakan untuk melihat bahwa

**[16:22 – 16:24]** Kita tuh sebenarnya mau

**[16:24 – 16:26]** Condong mengukur yang mana sih

**[16:26 – 16:28]** Let's say misal

**[16:28 – 16:30]** Saya mau

**[16:30 – 16:32]** mengukur cenderungnya ke presisi.

**[16:33 – 16:34]** Saya mau lebih penting

**[16:34 – 16:36]** presisi daripada recall, maka

**[16:36 – 16:38]** saya akan mengukur F-nya 0,5

**[16:38 – 16:39]** bukan 1.

**[16:41 – 16:42]** Tapi kalau misalnya saya

**[16:42 – 16:44]** mau mengukur recall-nya lebih penting,

**[16:44 – 16:46]** maka saya akan geser ke F2.

**[16:47 – 16:48]** Akan diarahkan seperti itu.

**[16:49 – 16:49]** Gitu ya.

**[16:50 – 16:52]** Oke, contoh. Jika ingin

**[16:52 – 16:54]** mendeteksi transaksi front, metrik apa

**[16:54 – 16:56]** yang lebih optimal? F1 score

**[16:56 – 16:57]** optimal? Optimal.

**[16:58 – 17:00]** Tapi akan lebih optimal lagi

**[17:00 – 17:07]** kalau ternyata kita tadi ya recall itu cenderung tangkap dulu urusan itu salah belakangan.

**[17:07 – 17:09]** Tapi kalau presisi jangan sampai ada yang salah.

**[17:10 – 17:15]** Karena kita cenderungnya mau mengukur di transaksi fraud itu,

**[17:15 – 17:18]** cenderungnya mau mengukur jangan sampai terjadi yang salah,

**[17:19 – 17:21]** salah tebak gak apa-apa, tapi jangan sampai merugikan orang.

**[17:22 – 17:26]** Maka akan diarahkan ke recall.

**[17:26 – 17:30]** Sehingga yang kita ukur adalah F2 skornya.

**[17:30 – 17:34]** Bahkan seingat saya sih ada yang F10 lebih gede lagi gitu ya.

**[17:35 – 17:39]** Artinya apa? Kita memberikan bobot ke recall itu lebih besar daripada ke precision.

**[17:41 – 17:42]** Nah, tahu dari mana ini semua?

**[17:43 – 17:44]** Tahu dari business understanding.

**[17:45 – 17:47]** Kita understandingnya pakai klasifikasi, Pak.

**[17:47 – 17:48]** Target kami pakai klasifikasi.

**[17:49 – 17:50]** Oke, klasifikasi.

**[17:50 – 17:54]** Lalu dari klasifikasi, mau diapain?

**[17:56 – 18:00]** Oh, dari klasifikasi ternyata kita cenderung akan mengukur precision.

**[18:00 – 18:03]** maka King hitung F1

**[18:03 – 18:05]** tapi lebih baik lagi akan mengukur

**[18:05 – 18:06]** F0,5

**[18:06 – 18:10]** coba dilakukan nanti seperti itu

**[18:10 – 18:12]** apa beda FN skornya

**[18:12 – 18:15]** F1, F05, F2, dan FN

**[18:15 – 18:17]** variasi metrik berbasis harmonik min

**[18:17 – 18:19]** menyimbangkan presiden Nicole

**[18:19 – 18:22]** dan evaluasi model klasifikasi

**[18:22 – 18:23]** perbedaan utama

**[18:23 – 18:25]** terletak pada bobot yang diberikan

**[18:25 – 18:26]** ini betanya ini

**[18:26 – 18:28]** ditaruh di betanya

**[18:28 – 18:37]** Jadi rumusnya by default tadi recall kali precision dibagi sama recall plus precision.

**[18:39 – 18:41]** Dikali dua tadi ya.

**[18:41 – 18:47]** Nah kalau untuk di FN, bentuknya FN score, ini harus penyesuaian.

**[18:47 – 18:48]** Masukin unsur beta.

**[18:49 – 18:54]** Ketika mau mengukur F1, betanya itu sebenarnya 1.

**[18:54 – 18:55]** Makanya jadi dua nilainya.

**[18:57 – 18:58]** Satu kali presisi.

**[18:58 – 19:02]** kemudian untuk ngukur 0,5

**[19:02 – 19:03]** yang betanya 0,5

**[19:03 – 19:06]** lebih memberikan bobot presisi

**[19:06 – 19:07]** dibandingkan recall

**[19:07 – 19:11]** cocok digunakan

**[19:11 – 19:13]** dimana kesalahan positif palsu

**[19:13 – 19:15]** lebih kritis daripada kesalahan negatif palsu

**[19:15 – 19:16]** deteksi spam

**[19:16 – 19:17]** gunakanlah 0,5

**[19:17 – 19:20]** tapi deteksi fraud, deteksi serangan

**[19:20 – 19:22]** kasih dia recall

**[19:22 – 19:24]** presisinya lebih berat

**[19:24 – 19:27]** kasih bobotnya

**[19:27 – 19:29]** recall daripada presisi

**[19:29 – 19:33]** Sehingga nanti yang lebih mempengaruhi itu adalah recallnya

**[19:33 – 19:36]** Sehingga nilainya ini akan berbeda ketiganya

**[19:36 – 19:40]** Nah tentunya setelah ini digunakan

**[19:40 – 19:45]** Oh Pak ternyata kasus saya itu deteksi sesuatu yang penting recallnya Pak

**[19:45 – 19:48]** Maka yang diarahkan itu adalah ke arah sini

**[19:48 – 19:50]** Sebenarnya arahnya akan ke situ

**[19:50 – 19:52]** Oke

**[19:52 – 19:55]** Nah ini nih

**[19:55 – 20:01]** Jadi by default secara kalau data set kita itu bentuknya tabular

**[20:01 – 20:04]** By default yang diukur itu 4 tadi

**[20:04 – 20:06]** Tapi sejujurnya

**[20:06 – 20:08]** Gak terbatas di 4 tadi

**[20:08 – 20:09]** Gitu ya

**[20:09 – 20:11]** Ada waktu itu saya pakai

**[20:11 – 20:13]** Matrix

**[20:13 – 20:17]** Matthew Coefficient Corillians MCC

**[20:17 – 20:18]** Kemarin banget gitu ya

**[20:18 – 20:19]** Baru saya

**[20:19 – 20:22]** Membaca papernya

**[20:22 – 20:23]** Bang Ceta gitu ya

**[20:23 – 20:25]** Baru submit kemarin nih

**[20:25 – 20:27]** Dia membahasnya pakai

**[20:27 – 20:29]** Bentar saya buka

**[20:29 – 20:30]** Ini

**[20:30 – 20:35]** Ini bukan

**[20:35 – 20:43]** Oke, tidak apa man ya

**[20:43 – 20:55]** Wah kemarin aneh pokoknya namanya ada

**[20:55 – 21:07]** Kok hilang kayak ininya

**[21:07 – 21:26]** Apa ya kemarin ya, saya baca

**[21:26 – 21:28]** Wah baru tau juga sih setelah

**[21:28 – 21:29]** Setelah baca paper ternyata

**[21:29 – 21:31]** Ada nih, metode ini gitu ya

**[21:31 – 21:39]** Aneh aja kemarin tuh

**[21:39 – 21:44]** Saya baca ininya aja deh

**[21:44 – 21:54]** Laternya, ah laternya juga nyari

**[21:54 – 22:07]** Di Bolt Mariano

**[22:07 – 22:09]** Itu baru liat juga

**[22:09 – 22:11]** Jadi sebenernya kalau kita judulnya

**[22:11 – 22:13]** mau mengukur, banyak

**[22:13 – 22:15]** sebenarnya, ini bisa kita cari nanti

**[22:15 – 22:17]** gitu ya, nah cuman

**[22:17 – 22:19]** biasanya nih setelah muncul

**[22:19 – 22:21]** masanya object detection

**[22:21 – 22:23]** ini muncul nih, AUC, ROC

**[22:23 – 22:25]** area under receiver

**[22:25 – 22:27]** operating characteristic

**[22:27 – 22:29]** curve, by default sebenarnya

**[22:29 – 22:31]** dia mengukur akurasi juga

**[22:31 – 22:33]** sebenarnya ya, jadi dia mengukur

**[22:33 – 22:34]** TPR sama FPR

**[22:34 – 22:39]** true positive rate sama false positive rate

**[22:39 – 22:42]** By default ini tuh sebenarnya gak jauh-jauh dari

**[22:42 – 22:44]** Persamaan yang di atas tadi sih

**[22:44 – 22:46]** Cuman puter-puter aja nih

**[22:46 – 22:48]** Ini kira-kira sama dengan recall sih

**[22:48 – 22:50]** Coba kita

**[22:50 – 22:53]** Kita intip sedikit sama gak dengan recall

**[22:53 – 22:54]** Hub TPFN

**[22:54 – 22:55]** Tuh sama

**[22:55 – 22:58]** Jadi TPR itu sebenarnya sama dengan recall

**[22:58 – 23:00]** Cuman trennya kepake

**[23:00 – 23:02]** Pada saat sudah ada ini

**[23:02 – 23:04]** Bisa bikin grafik begini

**[23:04 – 23:05]** Ada FPR

**[23:05 – 23:06]** Ada TPR

**[23:06 – 23:07]** ada FPR

**[23:07 – 23:10]** kalau TPR itu yang di dalam

**[23:10 – 23:11]** rata-rata visit

**[23:11 – 23:15]** nah targetnya itu adalah

**[23:15 – 23:17]** AUC, area under curve

**[23:17 – 23:19]** berarti yang kotak biru ini

**[23:19 – 23:21]** itu sempurna, targetnya begini

**[23:21 – 23:22]** tapi gak mungkin

**[23:22 – 23:24]** jadi gak mungkin

**[23:24 – 23:27]** sesempurna itu, kalau sesempurna itu

**[23:27 – 23:28]** berarti over fitting dia udah jelas

**[23:28 – 23:30]** targetnya

**[23:30 – 23:32]** ya gak satu juga

**[23:32 – 23:34]** 0, sekian juga it's okay

**[23:34 – 23:38]** jadi dia bisa memisahkan model

**[23:38 – 23:40]** positif sama negatif secara sempurna

**[23:40 – 23:41]** nah

**[23:41 – 23:44]** kalau 0,5 model tidak lebih baik

**[23:44 – 23:45]** dari tebak-tebakan acak

**[23:45 – 23:47]** jadi kalau 0,5 berarti dia garis tengah

**[23:47 – 23:49]** melintang

**[23:49 – 23:53]** kalau di bawah 0,5 berarti jelek

**[23:53 – 23:56]** berarti dia jelek

**[23:56 – 24:01]** jadi yang diukur itu adalah

**[24:01 – 24:02]** luas bidang yang di bawah curve

**[24:02 – 24:04]** yang di kotak ini

**[24:04 – 24:06]** bedanya apa

**[24:06 – 24:07]** dua ini

**[24:07 – 24:11]** mengapa perlu ROC-AUC tidak cukup

**[24:11 – 24:12]** menggunakan akurasi

**[24:12 – 24:14]** ROC-AUC menggambarkan secara

**[24:14 – 24:17]** lengkap visualisasinya

**[24:17 – 24:18]** untuk semua threshold

**[24:18 – 24:20]** akurasi hanya

**[24:20 – 24:23]** merepresentasikan

**[24:23 – 24:24]** performance-nya aja pada satu

**[24:24 – 24:26]** threshold tertentu

**[24:26 – 24:28]** tapi ketika kita pakai ROC

**[24:28 – 24:31]** lebih memperlihatkan

**[24:31 – 24:32]** visualisasinya tuh

**[24:32 – 24:35]** Oh begini loh kira-kira pengukurannya

**[24:35 – 24:36]** Nah

**[24:36 – 24:38]** Ini ada lagi tadi

**[24:38 – 24:39]** AUC ya

**[24:39 – 24:42]** Kalau ini presidenya recall

**[24:42 – 24:45]** Jadi dibikin perbandingannya presidenya sama recallnya berapa

**[24:45 – 24:46]** Pada saat titik satu

**[24:46 – 24:49]** Recallnya scan berapa garisnya

**[24:49 – 24:51]** Diploting

**[24:51 – 24:52]** Dua tadi diploting

**[24:52 – 24:53]** Diaduk

**[24:53 – 24:55]** Nah

**[24:55 – 24:59]** Sehingga kita sebetulnya bisa mengarahkan

**[24:59 – 25:00]** Seperti ini

**[25:00 – 25:02]** ini bisa kepake

**[25:02 – 25:03]** nanti tugas besar kedua

**[25:03 – 25:05]** bisa dipake juga

**[25:05 – 25:06]** buat DTA bisa

**[25:06 – 25:07]** tapi kita harus bisa

**[25:07 – 25:08]** lihat juga

**[25:08 – 25:09]** oke pak

**[25:09 – 25:10]** saya deteksi

**[25:10 – 25:10]** misalnya

**[25:10 – 25:12]** yang security deh

**[25:12 – 25:13]** saya mendeteksi

**[25:13 – 25:14]** IDNCPS pak

**[25:14 – 25:16]** interest in prevention

**[25:16 – 25:16]** sama detection

**[25:16 – 25:19]** berarti sebenarnya

**[25:19 – 25:20]** lebih penting apa ya

**[25:20 – 25:22]** oh labeling pak

**[25:22 – 25:23]** berarti saya akan

**[25:23 – 25:24]** ngambil ke

**[25:24 – 25:24]** kiri

**[25:24 – 25:25]** class label

**[25:25 – 25:26]** misalnya gitu ya

**[25:26 – 25:27]** wah ternyata

**[25:27 – 25:29]** salah

**[25:29 – 25:29]** apa

**[25:29 – 25:30]** kelasnya

**[25:30 – 25:31]** sama-sama penting

**[25:31 – 25:33]** atau enggak, oh ternyata

**[25:33 – 25:35]** tidak lebih penting sebelahnya

**[25:35 – 25:38]** berarti ambil yang kanan

**[25:38 – 25:40]** baru habis itu dicek nih

**[25:40 – 25:41]** F1 score, F05

**[25:41 – 25:42]** atau F2, diukur

**[25:42 – 25:45]** yang mana yang sesuai dengan pertanyaan saya

**[25:45 – 25:48]** jadi

**[25:48 – 25:49]** mau diukur semua boleh

**[25:49 – 25:52]** tapi, kalau saya misalnya akan bertanya

**[25:52 – 25:53]** mas, kenapa

**[25:53 – 25:55]** kamu mengukurnya F1

**[25:55 – 25:57]** padahal recall itu lebih penting daripada

**[25:57 – 25:59]** precision, kenapa kamu tidak mengukur

**[25:59 – 26:00]** F2

**[26:00 – 26:02]** Kalau mengukurnya F2

**[26:02 – 26:05]** Ya F1 sebenarnya juga gak salah-salah banget

**[26:05 – 26:07]** Tapi akan lebih tepat lagi

**[26:07 – 26:10]** Jika menggunakan F2

**[26:10 – 26:13]** Akan lebih spesifik

**[26:13 – 26:15]** Oke

**[26:15 – 26:16]** Nah

**[26:16 – 26:18]** Satu hal yang jangan dilupakan

**[26:18 – 26:19]** Setelah kita mengolah ini semua

**[26:19 – 26:21]** Mengolah ini semua

**[26:21 – 26:22]** Hal ini adalah yang penting

**[26:22 – 26:25]** Salah satunya itu adalah cross validation

**[26:25 – 26:27]** Cross validation itu intinya apa sih

**[26:27 – 26:28]** Jadi gini

**[26:28 – 26:32]** Saya punya 5 contoh soal

**[26:32 – 26:35]** 5 contoh soal

**[26:35 – 26:37]** Quiz misalnya gitu ya

**[26:37 – 26:39]** Jadi untuk

**[26:39 – 26:41]** Mencapai quiz tadi

**[26:41 – 26:43]** Saya akan random menggunakan

**[26:43 – 26:46]** Bukan random, saya akan menggunakan

**[26:46 – 26:47]** Soal jenis kelima

**[26:47 – 26:49]** Untuk di quizkan

**[26:49 – 26:50]** 1 sampai 4

**[26:50 – 26:53]** Saya berikan kesempatan kalian untuk belajar

**[26:53 – 26:54]** Sehingga

**[26:54 – 26:57]** Kalian bisa mengukur keberhasilan kalian

**[26:57 – 26:59]** Berdasarkan 4 jenis soal tadi

**[26:59 – 27:01]** Belajar dari 4 jenis soal tadi

**[27:01 – 27:03]** Diukur pakai soal yang kelima

**[27:03 – 27:07]** Yang kedua, itu sudah dilakukan kan.

**[27:08 – 27:09]** Wah Pak, nilai saya ternyata 80 Pak.

**[27:10 – 27:11]** Oke, 80 sudah dapat.

**[27:12 – 27:15]** Kemudian saya bilang, kita kuis ulang ya.

**[27:15 – 27:16]** Oke Pak, ribut.

**[27:17 – 27:20]** Tapi sekarang saya akan memberikan soal yang keempat.

**[27:22 – 27:26]** Kalian gak tahu soal, kita pura-pura gak tahu dulu nih.

**[27:27 – 27:28]** Kita pura-pura gak tahu dulu.

**[27:29 – 27:31]** Kalian belajar pakai soal 1, 2, 3, dan 5.

**[27:32 – 27:35]** Nanti diuji pakai yang keempat.

**[27:35 – 27:37]** Wah, ternyata dari 80 jadi 89.

**[27:38 – 27:39]** Gitu ya.

**[27:39 – 27:41]** Oh, berbeda nih akurasinya.

**[27:41 – 27:42]** Oke, dapat.

**[27:42 – 27:44]** Nanti kemudian di term ketiganya,

**[27:45 – 27:45]** saya ulang lagi.

**[27:45 – 27:46]** Kita ujian lagi ya.

**[27:47 – 27:49]** Saya kasih soalnya pakai soal yang ketiga.

**[27:50 – 27:51]** Yang dibelajarin 1, 2, 4, 5.

**[27:52 – 27:54]** Oke, dapat 70.

**[27:54 – 27:55]** Wah, ada turun nilainya.

**[27:56 – 27:57]** Nanti diuji lagi pakai yang kedua.

**[27:57 – 27:59]** Belajar lagi 1, 3, 4, 5.

**[28:00 – 28:01]** Wah, 90.

**[28:01 – 28:02]** Terus belajar lagi pakai 1.

**[28:03 – 28:04]** Sorry, ujiannya pakai 1.

**[28:04 – 28:05]** Belajarnya 2-5

**[28:05 – 28:06]** Wah dapet 100

**[28:06 – 28:08]** Dari semuanya

**[28:08 – 28:10]** Dibagi menjadi rata-rata

**[28:10 – 28:11]** Dapet itu adalah

**[28:11 – 28:12]** Akurasi

**[28:12 – 28:13]** Presisi

**[28:13 – 28:13]** Recall

**[28:13 – 28:14]** F1

**[28:14 – 28:16]** FN scorenya segala macam

**[28:16 – 28:17]** Secara rata-rata

**[28:17 – 28:18]** Setelah mendapatkan

**[28:18 – 28:19]** Cross validation

**[28:19 – 28:21]** Jadi di bolak-balik

**[28:21 – 28:22]** Rata-rata saya

**[28:22 – 28:24]** Menggunakan

**[28:24 – 28:25]** 5-fold validation

**[28:25 – 28:25]** 5

**[28:25 – 28:26]** Misal contohnya 5

**[28:26 – 28:28]** Dapet rata-ratanya

**[28:28 – 28:29]** Oh skor saya

**[28:29 – 28:30]** 8-6-4

**[28:30 – 28:31]** Oh dapet A

**[28:31 – 28:32]** Selesai

**[28:32 – 28:34]** Boleh gak lebih?

**[28:34 – 28:37]** Yang repot kitanya

**[28:37 – 28:40]** Setelah saya melakukan 20 volt

**[28:40 – 28:42]** Berarti ada 20 kali

**[28:42 – 28:43]** Training dan testing

**[28:43 – 28:46]** Boleh, gak salah

**[28:46 – 28:47]** Cuma takes time biasanya

**[28:47 – 28:49]** Nah tujuannya apa?

**[28:49 – 28:50]** Reduce overfitting

**[28:50 – 28:54]** Kenapa? Overfitting itu terjadi ketika kita belajar

**[28:54 – 28:55]** Kita belajar

**[28:55 – 28:58]** Kita tepat semua ujiannya di soal yang itu

**[28:58 – 29:00]** Masalahnya adalah

**[29:00 – 29:02]** Yang diujikan harusnya ada soal-soal

**[29:02 – 29:04]** Yang dipelajari kemarin

**[29:04 – 29:06]** nah kalau tiba-tiba nih

**[29:06 – 29:08]** di tengah, di ujiannya itu

**[29:08 – 29:10]** sorry, pada saat ujian

**[29:10 – 29:13]** ganti dosen, tipe soalnya beda

**[29:13 – 29:14]** ya kan jadi bermasalah

**[29:14 – 29:15]** pak saya kan gak belajarin itu

**[29:15 – 29:17]** kami tidak mempelajari itu

**[29:17 – 29:20]** ya kalau ujian di kelas mah

**[29:20 – 29:22]** ini ya, kalau

**[29:22 – 29:24]** kalau di kelas mah

**[29:24 – 29:26]** yaudah gak apa-apaan, kita skip

**[29:26 – 29:28]** misalnya gitu, kalau di mesin gak bisa

**[29:28 – 29:30]** wah salah tebak, salah

**[29:30 – 29:32]** nah itu terjadi overfitting

**[29:32 – 29:34]** jadi yang akurannya tinggi-tinggi banget

**[29:34 – 29:36]** 98, 99, 100

**[29:36 – 29:38]** 95 atas lah

**[29:38 – 29:41]** itu rentan untuk terjadi overfitting

**[29:41 – 29:43]** rentan terjadi overfitting

**[29:43 – 29:44]** intinya apa?

**[29:44 – 29:45]** overfitting itu dia hanya belajar

**[29:45 – 29:48]** dia hanya bisa menjawab yang dia tahu aja

**[29:48 – 29:50]** di luar itu salah

**[29:50 – 29:54]** kalau underfitting apa?

**[29:55 – 29:56]** overfitting kan

**[29:56 – 29:57]** dia bagus tapi gitu

**[29:57 – 29:59]** dapat data baru berantangan

**[29:59 – 30:01]** kalau underfitting dia gak belajar

**[30:01 – 30:03]** ujiannya juga jelek

**[30:03 – 30:05]** nah

**[30:05 – 30:08]** ini tugasnya itu untuk meredam itu

**[30:08 – 30:10]** untuk meredam si

**[30:10 – 30:11]** overfitting

**[30:11 – 30:14]** oke next tahap yang kedua

**[30:14 – 30:16]** untuk mengukur regresi

**[30:16 – 30:18]** regresi ingat

**[30:18 – 30:20]** kalau di

**[30:20 – 30:22]** klasifikasi yang diukur adalah

**[30:22 – 30:24]** akurasinya

**[30:24 – 30:26]** akurasi precision recall

**[30:26 – 30:28]** F1, FN

**[30:28 – 30:29]** terus ROC, PR

**[30:29 – 30:32]** PRROC, terus kemudian

**[30:32 – 30:33]** lakukan cross-validation, segala macam

**[30:33 – 30:35]** dan lain-lain

**[30:35 – 30:37]** kalau di

**[30:37 – 30:40]** regresi, yang diukur adalah error

**[30:40 – 30:42]** kenapa yang diukur error?

**[30:42 – 30:44]** karena kita mencoba menarik garis

**[30:44 – 30:46]** mau itu linear atau non-linear

**[30:46 – 30:48]** atau polynomial, itu ditarik

**[30:48 – 30:50]** garisnya, kemudian

**[30:50 – 30:52]** berdasarkan hasil data yang dimiliki

**[30:52 – 30:54]** jarak kesalahannya berapa

**[30:54 – 30:56]** jarak kesalahan ini

**[30:56 – 30:58]** berapa ini yang akan kita ukur

**[30:58 – 31:01]** Sehingga ketika ada data baru

**[31:01 – 31:03]** Miringnya berapa

**[31:03 – 31:05]** Bener gak? Tepat gak di garis ini?

**[31:07 – 31:08]** Tentunya ngukurnya tadi

**[31:08 – 31:09]** Pake data uji

**[31:09 – 31:12]** Data training membuat di garis ini

**[31:12 – 31:14]** Terus data ujinya dilempar

**[31:14 – 31:17]** Data ujinya dilempar ke sini

**[31:17 – 31:20]** Habis itu dapatlah error kita berapa

**[31:20 – 31:22]** Yang diukur? Banyak

**[31:22 – 31:23]** Banyak

**[31:23 – 31:26]** Tapi tentunya tidak semuanya

**[31:26 – 31:28]** Boleh milih

**[31:28 – 31:37]** Boleh milih, ada MAE, ada RAE, ada MSE, RSE, RMSE ini kemarin udah dibahas sebagiannya

**[31:37 – 31:43]** Kemudian MAPE, MPE, sama R2, gitu ya, banyak

**[31:43 – 31:51]** MAE, Min Absolute Error, memberikan gambaran tentang seberapa besar kesalahan predisi model dalam unit yang sama dengan data-sting

**[31:51 – 31:57]** Mungkin besaran rata-rata dalam selangai predisi tanpa mempertimbangkan arahnya

**[31:57 – 31:59]** Jadi dia nggak peduli, mau ke atas, mau ke bawah, dia nggak peduli.

**[32:00 – 32:01]** Mau positif, mau negatif, nggak peduli.

**[32:02 – 32:04]** Semakin kecil nilai MAE, semakin baik modelnya.

**[32:05 – 32:07]** Targetnya adalah mengecilkan MAE.

**[32:08 – 32:12]** Jadi kalau yang tadi, menaikkan akurasi, menaikkan presisi recall F1,

**[32:13 – 32:15]** kalau yang di sini, menurunkan error.

**[32:16 – 32:19]** Ini rasanya rumus ini sudah keluar di Codecom.

**[32:19 – 32:23]** Kebetulan saya ngajarin Codecom, jadi ternyata ada MAE, ada MSI, gitu-gitu ya.

**[32:23 – 32:28]** Jadi data asli dikurang data prediksi, mau berapa pun nilainya diabsolutkan,

**[32:29 – 32:35]** dikumpulin semua selisih errornya, semua data uji dikumpulin errornya berapa,

**[32:35 – 32:36]** kemudian dirata-ratakan.

**[32:38 – 32:46]** Kemudian RAE, rasio antara jumlah selisih absolut kesalahan model dengan jumlah kesalahan absolut

**[32:46 – 32:51]** jika model hanya menggunakan rata-rata data sebagai prediksi,

**[32:51 – 32:54]** memberikan gambaran tentang seberapa baik model dibandingkan dengan model

**[32:54 – 32:57]** yang hanya mengandalkan nilai rata-rata sebagai prediksi.

**[32:58 – 33:01]** Kira-kira sama seperti tadi, cuman tidak dibagi.

**[33:01 – 33:08]** Kalau ini mendapatkan komposisi rasionya saja.

**[33:09 – 33:13]** Kemudian, mean square error dikuadratkan.

**[33:14 – 33:19]** Ini tugasnya itu memberikan penalty yang lebih besar, outlier makin dibuang.

**[33:19 – 33:22]** yang ada outlier

**[33:22 – 33:24]** misalnya ternyata kita punya garis

**[33:24 – 33:26]** ada pencilan yang jauh jaraknya

**[33:26 – 33:27]** itu semakin dibuang

**[33:27 – 33:30]** semakin ditandain

**[33:30 – 33:32]** oh ini outlier nih, jangan sampai salah

**[33:32 – 33:35]** nah tugasnya

**[33:35 – 33:36]** cuma seperti itu

**[33:36 – 33:38]** kemudian ada

**[33:38 – 33:41]** RSE relatif sama

**[33:41 – 33:43]** kayak tadi, ada perbandingan

**[33:43 – 33:44]** rasionya saja

**[33:44 – 33:46]** kemudian RMSE, tadi sudah

**[33:46 – 33:49]** dilempar, si MSE sudah dilempar jauh

**[33:49 – 33:50]** errornya yang outlier dibuang,

**[33:51 – 33:52]** sekarang diredang.

**[33:54 – 33:56]** Ini sangat sensitif terhadap outlier,

**[33:56 – 33:58]** memberikan penalti besar terhadap kesalahan yang besar.

**[34:00 – 34:01]** Rumusnya seperti ini.

**[34:02 – 34:02]** Sama seperti error.

**[34:03 – 34:04]** Jadi MSE,

**[34:05 – 34:05]** MAE,

**[34:05 – 34:06]** Min Absolute Error.

**[34:06 – 34:07]** Errornya diukur,

**[34:08 – 34:09]** E-nya,

**[34:09 – 34:10]** errornya diukur,

**[34:10 – 34:10]** diselisihkan,

**[34:11 – 34:11]** A, Absolute,

**[34:12 – 34:13]** dibutlakkan,

**[34:14 – 34:15]** M, MAE,

**[34:15 – 34:17]** M,

**[34:18 – 34:19]** rata-rata.

**[34:20 – 34:26]** Errornya diabsolutkan, kemudian dirata-ratakan dari seluruh data.

**[34:27 – 34:33]** Terus kemudian MSE, errornya dikuadratkan, lalu dibagi rata-rata.

**[34:34 – 34:41]** Root min square error, RMSE, errornya dikuadratkan, dirata-rata, diakarkan.

**[34:44 – 34:47]** MAPE, min absolute percentage error, ini pernah saya bahas.

**[34:47 – 34:51]** Errornya dibikin persen

**[34:51 – 34:52]** Berapa persen semuanya

**[34:52 – 34:55]** Error tadi, tapi diabsolutkan

**[34:55 – 34:57]** Baru dirata-rata

**[34:57 – 35:02]** Kemudian ini MPE

**[35:02 – 35:04]** Kurang lebih sebenarnya sama, tapi tidak absolut

**[35:04 – 35:06]** Kalau yang tadi absolut

**[35:06 – 35:07]** Kalau yang ini tidak

**[35:07 – 35:10]** R2, mengukur proporsi variasi

**[35:10 – 35:12]** Range-nya semuanya

**[35:12 – 35:14]** Range-nya semuanya adalah 0-1

**[35:14 – 35:17]** Jadi targetnya itu

**[35:17 – 35:19]** 1 itu sempurna errornya

**[35:19 – 35:21]** sorry, kalau yang error itu

**[35:21 – 35:23]** sempurna errornya

**[35:23 – 35:25]** kalau yang 0 tidak ada error

**[35:25 – 35:26]** tapi kalau di R2

**[35:26 – 35:29]** semakin besar nilainya, semakin baik

**[35:29 – 35:31]** variasi datanya semakin

**[35:31 – 35:33]** sempurna, bisa kelihatan

**[35:33 – 35:35]** sehingga MAE, MAPE

**[35:35 – 35:37]** MSE, MPE, RSE

**[35:37 – 35:39]** RAE, RMSE

**[35:39 – 35:41]** dan lain-lain, targetnya adalah menurunkan

**[35:41 – 35:43]** error, untuk yang di R2

**[35:43 – 35:45]** menaikkan R-nya

**[35:45 – 35:47]** lambangnya

**[35:47 – 35:49]** R2, R2

**[35:49 – 35:52]** targetnya semakin tinggi

**[35:52 – 35:54]** perbedaannya apa?

**[35:54 – 35:56]** kita lihat, absolute dan kwadrat

**[35:56 – 35:57]** MY

**[35:57 – 35:59]** versus MSC, R2-RMSE

**[35:59 – 36:01]** MY memberikan bobot sebanding, errornya

**[36:01 – 36:03]** 10, dihitung 10 kali

**[36:03 – 36:04]** error 1

**[36:04 – 36:08]** MSC memberikan hukuman yang lebih berat

**[36:08 – 36:10]** pada error besar, error 10

**[36:10 – 36:12]** dihitung 100 kali, errornya 1

**[36:12 – 36:14]** akibatnya apa? lebih sensitif

**[36:14 – 36:15]** terhadap outlier

**[36:15 – 36:18]** RMS-E sama sensitifnya

**[36:18 – 36:20]** dengan RMS-E, tapi satuannya lebih kecil

**[36:20 – 36:21]** karena kembali

**[36:21 – 36:24]** RMS-E selalu lebih besar dari

**[36:24 – 36:24]** pandemai

**[36:24 – 36:28]** kemudian relatif terhadap

**[36:28 – 36:31]** baseline, RAE, RSE, dan R2

**[36:31 – 36:32]** pembandingnya adalah model

**[36:32 – 36:34]** paling sederhana, yaitu

**[36:34 – 36:35]** selalu mendebak rata-rata

**[36:35 – 36:38]** RAE atau RSE kurang dari satu

**[36:38 – 36:39]** berarti model lebih baik

**[36:39 – 36:42]** dari tebakan rata-rata

**[36:42 – 36:43]** satu lebih buruk

**[36:43 – 36:46]** R2 bisa negatif

**[36:46 – 36:48]** Bisa minus

**[36:48 – 36:50]** Oke

**[36:50 – 36:52]** Yang ketiga perbedaannya adalah

**[36:52 – 36:53]** MAPE dan MPE

**[36:53 – 36:54]** MAPE pakai mutlak

**[36:54 – 36:55]** Yang MPE tidak

**[36:55 – 36:58]** MPE mendekati nilai 0

**[36:58 – 37:00]** Belum tentu bagus

**[37:00 – 37:01]** Karena error positif dan negatif

**[37:01 – 37:02]** Bisa saling menghapus

**[37:02 – 37:05]** Kalau di MAPE karena diaabsolutkan

**[37:05 – 37:06]** Error tetap error

**[37:06 – 37:08]** Mau dia errornya ke atas

**[37:08 – 37:08]** Mau errornya ke bawah

**[37:08 – 37:09]** Dia tetap

**[37:09 – 37:11]** Jadi makanya jarang juga

**[37:11 – 37:12]** Sebenarnya menggunakan MPE

**[37:12 – 37:15]** karena bisa jadi menolkan

**[37:15 – 37:16]** yang satu errornya satu

**[37:16 – 37:18]** yang nomor dua errornya min satu

**[37:18 – 37:20]** error rata-rata berapa?

**[37:20 – 37:20]** 0

**[37:20 – 37:21]** gitu ya

**[37:21 – 37:22]** habis ya

**[37:22 – 37:24]** oke

**[37:24 – 37:28]** kemudian lanjut lagi ke

**[37:28 – 37:29]** clustering

**[37:29 – 37:30]** clustering

**[37:30 – 37:32]** gak terlalu banyak lah

**[37:32 – 37:34]** saya bahasnya juga jarang banget

**[37:34 – 37:34]** megang di clustering

**[37:34 – 37:35]** gitu ya

**[37:35 – 37:36]** tapi

**[37:36 – 37:37]** ini cukup terkenal

**[37:37 – 37:38]** bukan cukup terkenal

**[37:38 – 37:38]** memang rata-rata

**[37:38 – 37:39]** ini yang digunakan nih

**[37:39 – 37:41]** silhouette coefficient

**[37:41 – 37:42]** ya

**[37:42 – 37:44]** balik lagi

**[37:44 – 37:45]** ke atas dulu

**[37:45 – 37:47]** Termasuk unsupervised, tidak berlabel.

**[37:47 – 37:53]** Sehingga kita gak bisa mengukur dibandingkan data prediksi, dibandingkan dengan data yang aktual.

**[37:53 – 37:55]** Gak bisa kita ukur begitu.

**[37:55 – 37:57]** Kenapa? Karena yang ini kita gak punya label.

**[37:58 – 38:03]** Tujuan mengelompokkan data yang mirip sedekat mungkin dan memisahkan data yang tidak mirip sejauh mungkin.

**[38:04 – 38:06]** Contoh pengukuran informasi, silhouette coefficient.

**[38:07 – 38:08]** Yang paling sering dipakai itu.

**[38:09 – 38:11]** Rain Index, Mutual Information juga suka dipakai.

**[38:11 – 38:15]** Kemudian CH Index, Davis-Bolding Index, Dunn Index.

**[38:15 – 38:17]** Kita lihat

**[38:17 – 38:19]** Silhouette coefficient

**[38:19 – 38:21]** B dikurang A dibagi

**[38:21 – 38:22]** Maximum A dan B

**[38:22 – 38:25]** A adalah jarak rata-rata sebuah sampel

**[38:25 – 38:27]** Dengan sampel lainnya di kluster yang sama

**[38:27 – 38:29]** B jarak sebuah sampel

**[38:29 – 38:30]** Lainnya

**[38:30 – 38:33]** Di kluster tetangga terdekat

**[38:33 – 38:35]** Nilainya berada di range

**[38:35 – 38:36]** Minus 1 sampai 1

**[38:36 – 38:38]** Minus 1

**[38:38 – 38:40]** Menginikasikan klusternya salah

**[38:40 – 38:42]** 0 dia adanya overlapping

**[38:42 – 38:44]** Kalau 1 dia terpisah

**[38:44 – 38:45]** Dengan byte

**[38:45 – 38:47]** dan dia klusternya padan

**[38:47 – 38:49]** ini ilustrasinya

**[38:49 – 38:54]** saya ada di titik yang hijau

**[38:54 – 38:55]** saya akan mengukur A nya

**[38:55 – 38:56]** saya akan melihat

**[38:56 – 38:58]** oh kluster saya itu di

**[38:58 – 39:00]** 1, 2, 3, 4, 5 yang ungu

**[39:00 – 39:02]** saya dapat nih

**[39:02 – 39:03]** oh rata-rata saya di jarak di berapa

**[39:03 – 39:06]** terus kemudian saya mengukur lagi

**[39:06 – 39:08]** di B saya jaraknya berapa

**[39:08 – 39:10]** nah saya harus memastikan

**[39:10 – 39:12]** bahwa saya itu lebih dekat ke A

**[39:12 – 39:14]** daripada dekat ke B

**[39:14 – 39:19]** Harus lebih kecil jaraknya

**[39:19 – 39:21]** Kalau jaraknya dia jauh

**[39:21 – 39:23]** Berarti dia salah kamar

**[39:23 – 39:26]** Ilustrasinya begitu kira-kira

**[39:26 – 39:27]** Oke

**[39:27 – 39:29]** For any point E

**[39:29 – 39:32]** BI dikurang AI dibagi maksimumnya berapa

**[39:32 – 39:33]** Sehingga dia akan melihat

**[39:33 – 39:34]** Silhouette indexnya

**[39:34 – 39:36]** Saya itu lebih dekat ke bawah

**[39:36 – 39:38]** Gak sampai minus

**[39:38 – 39:41]** Kalau minus berarti kan B nya lebih jauh

**[39:41 – 39:43]** Idealnya targetnya adalah

**[39:43 – 39:44]** Silhouette indexnya 1

**[39:44 – 39:47]** oke, ini caranya contoh

**[39:47 – 39:48]** kita skip saja

**[39:48 – 39:50]** kita bisa juga lebih cepat

**[39:50 – 39:52]** ya, kasih contoh

**[39:52 – 39:55]** nanti bisa dihitung lagi

**[39:55 – 39:57]** nah, at least tadi ya

**[39:57 – 40:00]** sudah tiga jenis pengukuran

**[40:00 – 40:00]** permumansi

**[40:00 – 40:03]** yang pertama tadi ada

**[40:03 – 40:04]** untuk klasifikasi ada

**[40:04 – 40:07]** akurasi, pesisi, recall, FN

**[40:07 – 40:10]** terus untuk diregresi

**[40:10 – 40:12]** bisa mengukur MAPE, MI, MSI

**[40:12 – 40:14]** dan seterusnya, sampai R2

**[40:14 – 40:15]** yang ketiga

**[40:15 – 40:18]** di fastering, itu beda lagi

**[40:18 – 40:20]** cara ngukurnya. Jadi,

**[40:20 – 40:21]** jangan sampai nanti

**[40:21 – 40:24]** ketika kalian mengukur

**[40:24 – 40:25]** sebuah penelitian,

**[40:26 – 40:27]** saya tadi TAG,

**[40:27 – 40:29]** jangan sampai

**[40:29 – 40:32]** ngukur, kamu ngapain mas?

**[40:32 – 40:33]** Saya melakukan falsifikasi.

**[40:34 – 40:36]** Kamu ngukurin apa? Errornya apa?

**[40:39 – 40:40]** Itu kurang tepat.

**[40:41 – 40:42]** Walaupun sebenarnya

**[40:42 – 40:44]** tidak akurat itu sebenarnya kan error ya.

**[40:44 – 40:46]** Salah tebak itu kan error sebenarnya.

**[40:47 – 40:47]** Sebenarnya kan begitu.

**[40:47 – 40:50]** Tapi gak bisa seperti itu statementnya.

**[40:50 – 40:52]** Biarlah yang regresi tetap disebut error.

**[40:53 – 40:54]** Biarlah yang

**[40:54 – 40:56]** klasifikasi disebutnya

**[40:56 – 40:58]** true positive atau akuras.

**[41:00 – 41:02]** Jangan sampai nanti klastering

**[41:02 – 41:04]** membahas akurasi.

**[41:05 – 41:06]** Bukan akurasi yang diukur

**[41:06 – 41:08]** tapi silhouette index

**[41:08 – 41:09]** dan yang lain-lainnya tadi.

**[41:10 – 41:11]** Silhouette coefficient, run index,

**[41:12 – 41:13]** mutual information, dan lain-lain ini.

**[41:13 – 41:15]** Targetnya jangan sampai salah hitung.

**[41:15 – 41:17]** Kenapa? Karena setiap

**[41:17 – 41:20]** cara, setiap metode

**[41:20 – 41:21]** itu punya

**[41:21 – 41:25]** metode pengukuran yang berbeda-beda

**[41:25 – 41:27]** nah setelah diukur

**[41:27 – 41:28]** performance-nya dapat

**[41:28 – 41:31]** ini yang saya tekankan berkali-kali

**[41:31 – 41:33]** lakukan perbandingan

**[41:33 – 41:34]** model

**[41:34 – 41:37]** ada model 1, model 2, model 3

**[41:37 – 41:39]** dibagi, dicek, isinya mana

**[41:39 – 41:41]** yang paling oke

**[41:41 – 41:45]** ini yang tugas kalian nanti itu ada

**[41:45 – 41:46]** di sini, yang banyaknya itu di sini

**[41:46 – 41:49]** sehingga nanti bisa ketemu pak, ternyata

**[41:49 – 41:51]** setelah saya melakukan cross-foldedation,

**[41:52 – 41:53]** saya melakukan klasifikasi

**[41:53 – 41:53]** menggunakan

**[41:53 – 41:56]** lima model,

**[41:56 – 41:59]** seluruhnya cross-foldedation, ternyata model dua

**[41:59 – 42:00]** yang paling baik, Pak, dari seluruhnya.

**[42:01 – 42:03]** Oke, in the end, kamu pakai model dua.

**[42:04 – 42:05]** Dalam kasus

**[42:05 – 42:07]** kamu, data setmu seperti itu,

**[42:08 – 42:09]** model dua yang paling bagus,

**[42:09 – 42:11]** maka model dua adalah yang

**[42:11 – 42:13]** di-choose model. Baru di-choose modelnya

**[42:13 – 42:14]** dipasang di deployment.

**[42:16 – 42:17]** Ini dia tugas besar kedua

**[42:17 – 42:19]** di sini kitarananya.

**[42:19 – 42:21]** oke

**[42:21 – 42:23]** membandingkan model, coba kita lihat

**[42:23 – 42:26]** pak, saya sudah menggunakan

**[42:26 – 42:28]** dua model pak, saya ngetes 10 kali

**[42:28 – 42:30]** yang model 1

**[42:30 – 42:32]** model 1 itu

**[42:32 – 42:33]** dari

**[42:33 – 42:37]** 10 kali uji, 1, 2, 3, 4, 5, 6

**[42:37 – 42:38]** 6 kali dia valid pak

**[42:38 – 42:40]** sehingga akurasi saya

**[42:40 – 42:42]** sampai pak 60

**[42:42 – 42:43]** 60%

**[42:43 – 42:46]** sedangkan saya pakai model yang kedua

**[42:46 – 42:48]** konfigurasinya

**[42:48 – 42:50]** berbeda nih, saya pakai model kedua

**[42:50 – 42:52]** dengan data uji yang sama, data training yang sama

**[42:52 – 42:55]** saya hanya mendapatkan 5 kali

**[42:55 – 42:58]** yang valid, saya dapat

**[42:58 – 43:00]** perbandingannya, kalau saya pakai model 1

**[43:00 – 43:02]** akurasi saya 60, kalau saya pakai

**[43:02 – 43:04]** model 2 akurasi saya 50

**[43:04 – 43:06]** jawabannya adalah, kalau berdasarkan

**[43:06 – 43:08]** akurasi, saya akan menggunakan

**[43:08 – 43:11]** model 1, balik lagi

**[43:11 – 43:12]** bisnis intelijennya apa?

**[43:12 – 43:14]** bisnis understandingnya tadi apa?

**[43:15 – 43:16]** kalau cuma sekedar akurasi, it's okay

**[43:16 – 43:18]** ya sudah, berdasarkan akurasi

**[43:18 – 43:20]** kamu menentukan kesimpulanmu

**[43:20 – 43:24]** Tapi kalau berdasarkan tadi, misalnya credit card fraud,

**[43:25 – 43:27]** berdasarkan data itu, maka kamu harus memikirkan,

**[43:27 – 43:29]** oh recallnya lebih penting.

**[43:29 – 43:31]** Bandingin recall satu dibandingin sama recall dua.

**[43:32 – 43:32]** Oke?

**[43:33 – 43:35]** Kemudian, ini lagi tren nih, satu nih.

**[43:35 – 43:37]** Ini baru saya tambahin hari ini nih.

**[43:38 – 43:39]** Ah, saya tambahin.

**[43:39 – 43:40]** Ablation study.

**[43:40 – 43:41]** Ini lagi ngetren banget nih.

**[43:42 – 43:46]** Suka di paper, saya kemarin dalam dua hari tiga paper.

**[43:46 – 43:49]** Saya submit, saya olah secara PC.

**[43:49 – 43:50]** Permintaannya gak jauh-jauh dari sini.

**[43:50 – 43:52]** lakukan Ableton Study.

**[43:52 – 43:53]** Apa sih Ableton Study?

**[43:54 – 43:57]** Misal, saya punya 19 fitur.

**[43:58 – 44:01]** Kan saya udah lakukan fitur selection ya.

**[44:01 – 44:04]** Mau pakai heatmap, mau pakai fitur importance, terserah.

**[44:05 – 44:08]** Sehingga saya punya keputusan bahwa saya pakai 5.

**[44:08 – 44:11]** Saya pakai 5 fitur saja yang bagus-bagusnya saja.

**[44:12 – 44:14]** Pertanyaannya, lakukan Ableton Study.

**[44:15 – 44:16]** Gimana kalau 6?

**[44:16 – 44:17]** Gimana kalau 4?

**[44:18 – 44:18]** Gimana kalau 3?

**[44:19 – 44:20]** Efeknya yang mana yang bagus?

**[44:20 – 44:23]** sehingga disini kita harus menguji

**[44:23 – 44:25]** kalau kita menguji cuma pakai 3

**[44:25 – 44:27]** data kita seperti apa

**[44:27 – 44:29]** kita pakai 4 data kita seperti apa

**[44:29 – 44:31]** pakai 5 gimana

**[44:31 – 44:35]** dari 3 pengujian tadi

**[44:35 – 44:35]** 3 training

**[44:35 – 44:37]** 3 model tadi

**[44:37 – 44:39]** itu kita bisa lihat pak

**[44:39 – 44:41]** ternyata berdasarkan

**[44:41 – 44:43]** fitur importance kita bisa ambil 5

**[44:43 – 44:45]** tapi ternyata gitu saya tambahin 6

**[44:45 – 44:47]** akurasinya lebih bagus pak

**[44:47 – 44:50]** sehingga kita bisa menang

**[44:50 – 44:52]** disitu, kita bisa

**[44:52 – 44:54]** punya statement bahwa 6 itu adalah

**[44:54 – 44:56]** yang terbaik, 6 model itu

**[44:56 – 44:58]** penggunaan 6 fitur itu

**[44:58 – 44:59]** adalah yang terbaik

**[44:59 – 45:01]** gitu, update and study

**[45:01 – 45:04]** kemudian bisa jadi

**[45:04 – 45:06]** Pak, kami menggunakan ensemble learning

**[45:06 – 45:07]** Pak, pernah dengar ensemble learning

**[45:07 – 45:10]** kita menggabungkan beberapa metode menjadi

**[45:10 – 45:12]** satu, ada

**[45:12 – 45:13]** di paper yang saya bahas di

**[45:13 – 45:15]** 2024 akhir

**[45:15 – 45:17]** saya lihat 2024 akhir

**[45:17 – 45:19]** traffic prediction

**[45:19 – 45:21]** enhancement apa

**[45:21 – 45:23]** saya memvote dari 29 model

**[45:23 – 45:25]** saya udah bahas ini, 29 model

**[45:25 – 45:27]** saya vote yang mana yang terbaik

**[45:27 – 45:29]** terus kemudian saya vote lagi yang mana yang terbaik

**[45:29 – 45:31]** dua kali

**[45:31 – 45:33]** ensemble

**[45:33 – 45:34]** yang pertama

**[45:34 – 45:38]** kualifikasi, yang kedua ensemble

**[45:38 – 45:39]** nah

**[45:39 – 45:41]** saya pakai 6

**[45:41 – 45:44]** di paper itu memang gak ditanya, kebetulan waktu itu

**[45:44 – 45:45]** gak ada cerita tentang

**[45:45 – 45:48]** abel sin study, disini

**[45:48 – 45:50]** sekarang udah trendnya abel sin study, akan ditanya

**[45:50 – 45:52]** Mas, kenapa kamu pakai 6 machine learning?

**[45:53 – 45:54]** Coba 5, apa yang terjadi?

**[45:54 – 45:56]** Apakah akurasi final mau akan meningkat?

**[45:56 – 45:57]** Atau seperti apa?

**[45:58 – 46:01]** Nah, ini yang harus kita lakukan.

**[46:01 – 46:04]** Sebelum kita menentukan ini, model yang kita pakai,

**[46:04 – 46:06]** kita harus menentukan, meyakinkan bahwa

**[46:06 – 46:08]** hasil Ibrace in study kita itu adalah

**[46:08 – 46:11]** apa yang kita usulkan adalah yang terbaik.

**[46:13 – 46:15]** Ini penting nih, kalau kata saya ini sekarang lagi penting.

**[46:17 – 46:18]** Oke, in the end.

**[46:18 – 46:19]** Kesimpulan.

**[46:19 – 46:24]** Setiap pendekat Thomas Learning dapat digunakan pada data set yang berbeda

**[46:24 – 46:28]** Sehingga memiliki metode pengukuran yang berbeda-beda

**[46:29 – 46:30]** Bisa berbeda

**[46:31 – 46:33]** Kemudian lakukan cross-validation

**[46:33 – 46:40]** Saya, kalau diklasifikasi kita jelas bisa melakukan cross-validation

**[46:40 – 46:42]** Kalau di regresi, kalau time series

**[46:42 – 46:46]** Kayaknya bentuknya bukan cross-validation yang dilipat-lipat

**[46:46 – 46:48]** Dicocok-cocokin

**[46:48 – 46:50]** karena biasanya kalau regresi kan

**[46:50 – 46:51]** arahnya bisa jadi time series ya

**[46:51 – 46:54]** jadi itu bisa jadi kayak timingnya

**[46:54 – 46:56]** windownya yang digeser-geser

**[46:56 – 46:58]** misal data kita dari

**[46:58 – 47:00]** tahun 2000 sampai

**[47:00 – 47:02]** 2010, misal

**[47:02 – 47:04]** saya bikin trainingnya ada 2006

**[47:04 – 47:05]** untuk mengpredisi 2007

**[47:05 – 47:08]** yang berikutnya saya trainingnya 2001

**[47:08 – 47:10]** sampai 2007

**[47:10 – 47:12]** saya bikin 2006

**[47:12 – 47:14]** 2006

**[47:14 – 47:15]** ya digeser setahun lagi

**[47:15 – 47:18]** digeser setahun, digeser setahun, dapatlah error ntar-rata

**[47:18 – 47:20]** itu bisa, begitu juga bisa

**[47:20 – 47:24]** seleksi model dapat dilakukan dengan

**[47:24 – 47:25]** membandingkan

**[47:25 – 47:29]** performansi dari setiap model yang diimplementasi

**[47:29 – 47:32]** seleksi model, jadi jangan

**[47:32 – 47:35]** ambil penimpulan, apalagi di TA

**[47:35 – 47:36]** Pak, kami mau

**[47:36 – 47:38]** menggunakan decision tree, kenapa?

**[47:38 – 47:40]** paling gampang, gak bisa

**[47:40 – 47:42]** itu gak bisa, tapi

**[47:42 – 47:44]** Pak, kenapa pakai decision tree?

**[47:44 – 47:46]** setelah kami melakukan pengujian

**[47:46 – 47:49]** decision tree memberikan performance yang paling

**[47:49 – 47:50]** bagus untuk data set ini

**[47:50 – 47:53]** maka itu adalah

**[47:53 – 47:54]** konklusi finalnya

**[47:54 – 47:59]** setelah terpilih, maka siap

**[47:59 – 48:00]** untuk deploy

**[48:00 – 48:04]** oke, kira-kira

**[48:04 – 48:06]** seperti itu saja, selesai

**[48:06 – 48:11]** gitu ya, kira-kira ya

**[48:11 – 48:14]** pas, kira-kira

**[48:14 – 48:16]** materinya satu jam, sedikit saya cepatkan

**[48:16 – 48:17]** karena saya mau

**[48:17 – 48:19]** ke bawah lagi memantau

**[48:19 – 48:22]** capstone design

**[48:22 – 48:38]** Oke, kemarin saya lihat ada yang mau presentasi ya.

**[48:39 – 48:43]** Hari ini saya punya jadwal kira-kira habis makan siang sedikit gitu ya.

**[48:43 – 48:48]** Ini setengah 11, gak lama lagi nanti saya mau ke bawah.

**[48:49 – 48:50]** Bisa jadi setengah 12 saya balik ke atas.

**[48:51 – 48:56]** Ya mungkin sekitar jam 12.45 mungkin bisa gitu ya.

**[48:58 – 49:01]** 12.45 boleh nanti ke sini kalau ada yang mau.

**[49:01 – 49:04]** Atau tadi ada yang minta untuk besok

**[49:04 – 49:06]** Silahkan standby aja

**[49:06 – 49:08]** Kalau untuk besok silahkan standby

**[49:08 – 49:10]** Oke

**[49:10 – 49:15]** Ini saya presensi dulu

**[49:15 – 49:16]** Data-data hadir

**[49:16 – 49:19]** Hari ini

**[49:19 – 49:22]** 17 Desember

**[49:22 – 49:58]** Kasi data sasaran

**[49:58 – 50:02]** Oke pertemuan ke-14

**[50:02 – 50:08]** Kau akan materinya ke-14

**[50:08 – 50:09]** Kaluasi

**[50:09 – 50:10]** Udah sama lagi

**[50:10 – 50:14]** Oke

**[50:14 – 50:16]** Raffi Ibrahim ada

**[50:16 – 50:22]** Tolong dikasih tau ya siapa yang ikut capstone di bawah ya

**[50:22 – 50:23]** Saya gak hafal semuanya

**[50:23 – 50:26]** Oke, Erdi Jova ada

**[50:26 – 50:27]** Hadir, Pak

**[50:27 – 50:30]** Oke

**[50:30 – 50:32]** Fernando Pramudia ada

**[50:32 – 50:35]** Hadir, Pak

**[50:35 – 50:38]** Marsha Islami

**[50:38 – 50:40]** Capstone rasanya ya

**[50:40 – 50:41]** Hadir, Pak

**[50:41 – 50:43]** Di bawah ya, Marsha ya

**[50:43 – 50:45]** Ya, di bawah, Pak

**[50:45 – 50:46]** Oke

**[50:46 – 50:48]** Raffi Ibrahim ada di bawah, enggak

**[50:48 – 50:52]** Kenapa, Pak

**[50:52 – 50:53]** Raffi Ibrahim

**[50:53 – 50:57]** Tafi Ibrahim ya ada di bawah juga Pak

**[50:57 – 50:57]** Ada di bawah juga

**[50:57 – 50:58]** Oke

**[50:58 – 51:00]** Kabila Meizara

**[51:00 – 51:02]** Hadir Pak

**[51:02 – 51:06]** Faisal Basir

**[51:06 – 51:09]** Hadir Pak

**[51:09 – 51:13]** Pakmi Husnini Umbara

**[51:13 – 51:16]** Hadir

**[51:16 – 51:18]** Hadir

**[51:18 – 51:22]** Heziran hadir

**[51:22 – 51:23]** Hadir Pak

**[51:23 – 51:25]** Maheswara hadir

**[51:25 – 51:28]** Hadir Pak

**[51:28 – 51:29]** Prisilia

**[51:29 – 51:31]** Hadir Pak

**[51:31 – 51:34]** Reza Herdiana

**[51:34 – 51:37]** Hadir Pak

**[51:37 – 51:41]** Irhan Fadil Hatidi

**[51:41 – 51:44]** Hadir Pak

**[51:44 – 51:45]** Oke

**[51:45 – 51:47]** Divya Tanjung

**[51:47 – 51:49]** Hadir Pak

**[51:49 – 51:53]** Nawal Maula Putri

**[51:53 – 51:55]** Hadir Pak

**[51:55 – 51:57]** Oke

**[51:57 – 52:01]** Muhammad Saifullah Zidane Zidar Dinar

**[52:01 – 52:02]** Hadir Pak

**[52:02 – 52:05]** Raditya Satria

**[52:05 – 52:07]** Satrama

**[52:07 – 52:08]** Hadir Pak

**[52:08 – 52:12]** Najuan Muhammad

**[52:12 – 52:15]** Hadir Pak

**[52:15 – 52:17]** Salosa

**[52:17 – 52:19]** Faiz, ada Faiz?

**[52:29 – 52:30]** Gak ada Faiz

**[52:30 – 52:33]** Firdaus Arief Ramadhani

**[52:33 – 52:35]** Hadir Pak

**[52:35 – 52:41]** Muhammad Fatihuddin Albanjari

**[52:41 – 52:44]** Hadir Pak

**[52:44 – 52:46]** Sheikh Hatami

**[52:46 – 52:52]** Hadir Pak, hadir

**[52:52 – 52:53]** Oke

**[52:53 – 52:55]** Dari Amar Zaki

**[52:55 – 52:57]** Satu di Faiz Pak

**[52:57 – 53:02]** Ronald Christian Dwi Karis

**[53:02 – 53:03]** Hadir Pak

**[53:03 – 53:06]** Dimas Judanto Saputra

**[53:06 – 53:08]** Hadir Pak

**[53:08 – 53:12]** Muhammad Amar Zaki

**[53:12 – 53:13]** Hadir Pak

**[53:13 – 53:20]** Pandi Rifki Melani Saputra

**[53:20 – 53:22]** Hadir Pak

**[53:22 – 53:24]** Zaki Yusuf

**[53:24 – 53:26]** Hadir Pak

**[53:26 – 53:30]** Noval Cahya Ramadana

**[53:30 – 53:32]** Hadir Pak

**[53:32 – 53:34]** Atah

**[53:34 – 53:36]** Hadir Pak

**[53:36 – 53:40]** Agil Sehuddin

**[53:40 – 53:44]** Hadir Pak

**[53:44 – 53:45]** Agil, ada Agil

**[53:45 – 53:46]** Hadir Pak

**[53:46 – 53:48]** Marcelini Taji

**[53:48 – 53:52]** Hadir Pak

**[53:52 – 53:53]** Hadir

**[53:53 – 53:55]** Hasmi Muhammad Bakir

**[53:55 – 53:58]** Hadir Pak

**[53:58 – 54:01]** Rahmat Hamdi Siregar

**[54:01 – 54:04]** Hadir Pak

**[54:04 – 54:06]** Alkorni

**[54:06 – 54:12]** Dafa Hermansyah

**[54:12 – 54:14]** Hadir Pak

**[54:14 – 54:17]** Imade Marcelo

**[54:17 – 54:19]** Hadir Pak

**[54:19 – 54:20]** Nihwayan Sachi

**[54:20 – 54:24]** Hadir Pak

**[54:24 – 54:27]** Khalif Rifandi ada

**[54:27 – 54:28]** Hadir Pak

**[54:28 – 54:29]** Khaled

**[54:29 – 54:31]** Hadir Pak

**[54:31 – 54:34]** Satriwa Arjuna

**[54:34 – 54:35]** Hadir Pak

**[54:35 – 54:39]** Zidan, Faizan, Ramadan

**[54:39 – 54:41]** Hadir Pak

**[54:41 – 54:45]** Deddy, Fonotan, Manulang

**[54:45 – 54:47]** Hadir Pak

**[54:47 – 54:49]** Oke, Nafis Rafti

**[54:49 – 54:55]** Gak ada, Nafis Rafti

**[54:55 – 54:59]** Yuliani, Rafli Fasha

**[54:59 – 55:02]** Tio Ramansyah

**[55:02 – 55:03]** Hadir Pak

**[55:03 – 55:05]** Mana Tio ada?

**[55:06 – 55:06]** Hadir Pak

**[55:06 – 55:07]** Oke

**[55:07 – 55:11]** Oke

**[55:11 – 55:13]** Saya sudah sampai BAP

**[55:13 – 55:15]** Yes, siapa?

**[55:16 – 55:18]** Faiz Rohadi hadir Pak

**[55:18 – 55:19]** mic-nya lagi gak bisa

**[55:19 – 55:20]** masa?

**[55:22 – 55:23]** gak ada di mic-nya kok Pak

**[55:23 – 55:24]** Pak Esrohadi

**[55:24 – 55:26]** mana gak ada

**[55:26 – 55:28]** itu Pak tuh

**[55:28 – 55:31]** oke udah

**[55:31 – 55:32]** udah saya hadirkan

**[55:32 – 55:33]** oke

**[55:33 – 55:35]** secara materi

**[55:35 – 55:36]** sudah selesai semua

**[55:36 – 55:38]** Perpulian Data Science

**[55:38 – 55:39]** gitu ya

**[55:39 – 55:41]** jadi saya juga mohon maaf

**[55:41 – 55:42]** kalau hari pertemuan terakhir

**[55:42 – 55:43]** saya tidak

**[55:43 – 55:44]** masuk ke kelas

**[55:44 – 55:45]** gitu ya

**[55:45 – 55:46]** tapi insya Allah

**[55:46 – 55:49]** materinya sudah komplit semua

**[55:49 – 55:50]** silakan dimaksimalkan

**[55:50 – 55:52]** dari apa yang bisa

**[55:52 – 55:53]** yang sudah saya sampaikan

**[55:53 – 55:55]** silakan dimaksimalkan

**[55:55 – 55:56]** untuk mengerjakan tugas besar 2

**[55:56 – 56:00]** kemudian untuk pertemuan 13

**[56:00 – 56:01]** tidak perlu diganti

**[56:01 – 56:03]** akan saya hadirkan saja semuanya

**[56:03 – 56:05]** saya gunakan untuk silakan

**[56:05 – 56:06]** mengerjakan tugas besarnya ya

**[56:06 – 56:09]** kemudian sebagai informasi

**[56:09 – 56:10]** sekitar tanggal

**[56:10 – 56:14]** kita tuh uas tanggal

**[56:14 – 56:18]** tanggal berapa kita uas itu

**[56:18 – 56:21]** Januari 2027

**[56:21 – 56:23]** tanggal 4 ya, kalau saya tanggal 4 sampai tanggal 9

**[56:23 – 56:25]** oke, ini

**[56:25 – 56:27]** masih banyak yang belum berhasil

**[56:27 – 56:30]** mencocokkan jadwal dengan saya untuk presentasi

**[56:30 – 56:31]** nah ini tolong sekalian

**[56:31 – 56:33]** coba dicari terus

**[56:33 – 56:35]** jadwalnya, sampai saya bisa

**[56:35 – 56:37]** gitu ya, kita sama-sama bisa, kalian presentasi

**[56:37 – 56:38]** saya juga hadir disini

**[56:38 – 56:41]** tapi sayangnya, saya nanti

**[56:41 – 56:43]** hanya ada standby disini

**[56:43 – 56:46]** dari tanggal 4 sampai tanggal

**[56:46 – 56:46]** 9

**[56:46 – 56:55]** Seingin saya sih masih ada waktu nanti untuk sampai nilai di tanggal 18 sampai tanggal 21-22 gitu ya

**[56:55 – 56:56]** Untuk sampai nilai terakhir

**[56:56 – 57:01]** Jadi minggu depan kan Flexible Week

**[57:01 – 57:07]** Tanggal 28 itu satu minggu setelah Flexible Week

**[57:07 – 57:10]** Itu masa pengukulan tubers 2 ya

**[57:10 – 57:16]** Nah jadi saya mengharapkan di minggu ini

**[57:16 – 57:18]** Minggu ini

**[57:18 – 57:21]** Di tanggal 28-an itu juga boleh gitu ya

**[57:21 – 57:24]** Nanti sambil paralel sebelum tahun baruan itu

**[57:24 – 57:25]** Terus dicicil ya

**[57:25 – 57:27]** Karena saya sudah tidak ada masuk ke kelas sama sekali

**[57:27 – 57:30]** Begitu juga di proposal

**[57:30 – 57:31]** Saya sudah tidak masuk kelas lagi

**[57:31 – 57:35]** Ini saya minta untuk persiapan

**[57:35 – 57:39]** Presentasi tugas besar 1

**[57:39 – 57:40]** Sudah selesai di minggu 28

**[57:40 – 57:42]** Semuanya gitu ya

**[57:42 – 57:44]** Minggu tanggal 28-an itu sudah selesai semua

**[57:44 – 57:45]** Kemudian di tanggal 4

**[57:45 – 57:47]** langsung rally di Tubes 2

**[57:47 – 57:50]** jadi depan pengumpulan Tubes 1

**[57:50 – 57:51]** di tanggal 28

**[57:51 – 57:54]** saya kasih tanggal 30 deh

**[57:54 – 57:56]** dari 31-nya siap-siap

**[57:56 – 57:57]** bagar-bagar sate kan kalian

**[57:57 – 58:00]** baruan, tapi 30-nya

**[58:00 – 58:01]** silahkan diselesaikan dulu

**[58:01 – 58:03]** laporannya dikumpulkan

**[58:03 – 58:07]** kemudian presentasi Tubes 2

**[58:07 – 58:09]** bisa mulai tanggal 4 sampai tanggal 8

**[58:09 – 58:11]** terus kemudian di tanggal 10

**[58:11 – 58:13]** sampai 16 saya tidak ada di tempat

**[58:13 – 58:15]** nanti bisa lagi

**[58:15 – 58:17]** harusnya di tanggal 18 sampai tanggal 20an itu.

**[58:18 – 58:19]** Untuk presentasi tubas 2.

**[58:20 – 58:23]** Oke, mungkin segitu saja yang bisa saya sampaikan.

**[58:24 – 58:29]** Pertemuan 15 itu nanti akan digantikan dengan jatahnya presentasi.

**[58:29 – 58:30]** 16 juga seperti itu kira-kira.

**[58:32 – 58:34]** Kira-kira itu saja yang bisa saya sampaikan.

**[58:35 – 58:40]** Lebih dan kurangnya saya mohon maaf jika ada kesalahan

**[58:40 – 58:42]** di sisi penjadwalan, delivery materi,

**[58:42 – 58:45]** Di sisi sulitnya menemui saya untuk presentasi

**[58:45 – 58:46]** Saya disklaim disemua

**[58:46 – 58:47]** Mohon maaf

**[58:47 – 58:50]** Sampai jumpa lagi

**[58:50 – 58:51]** Mungkin di

**[58:51 – 58:54]** Kuliahan semester depan

**[58:54 – 58:55]** Tidak ada saya yang mengajar

**[58:55 – 58:57]** Selain data science untuk mata kuliah pilihan

**[58:57 – 58:59]** Mungkin di sidang TA

**[58:59 – 59:02]** Oke kira-kira seperti itu saja

**[59:02 – 59:04]** Yang bisa saya sampaikan hari ini

**[59:04 – 59:07]** Terima kasih atas keajaran rekan-rekan semua

**[59:07 – 59:08]** Sampai jumpa lagi

**[59:08 – 59:11]** Di perkuliahan yang lainnya

**[59:11 – 59:12]** Assalamualaikum warahmatullahi wabarakatuh

**[59:12 – 59:16]** Terima kasih Pak

**[59:16 – 59:17]** Yaudah

**[59:17 – 59:18]** Sama-sama

---

*Status: Selesai — 1472 segmen, 6,153 kata, waktu transkripsi 00:17:56 (total 00:18:27).*
