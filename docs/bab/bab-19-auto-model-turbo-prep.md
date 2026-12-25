# Bab 19: Auto Model dan Turbo Prep

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Tampilan, pilihan model, dan angka hasil bisa berbeda pada versi lain.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. menyiapkan data secara visual dengan **Turbo Prep**;
2. membuat model baseline otomatis dengan **Auto Model**;
3. membuka proses buatan keduanya untuk melihat apa yang sebenarnya dilakukan;
4. membandingkan hasil Auto Model dengan model buatan sendiri secara wajar;
5. mengenali data leakage yang lolos dari pemeriksaan otomatis.

## Konsep

| Istilah | Arti |
|---|---|
| **Turbo Prep** | Tampilan untuk mengubah dan membersihkan data dengan klik, tanpa menyusun operator |
| **Auto Model** | Panduan bertahap yang melatih beberapa model sekaligus lalu membandingkannya |
| **Baseline** | Hasil awal sebagai pembanding, sebelum model disetel lebih lanjut |
| **Hold-out** | Sebagian data yang disisihkan hanya untuk menguji |
| **ID-ness** | Seberapa mirip suatu kolom dengan nomor identitas (nilainya hampir unik) |
| **Stability** | Seberapa sering satu nilai yang sama muncul dalam suatu kolom |

Keduanya mempercepat pekerjaan, tetapi tidak menggantikan pemahaman. Anda tetap harus memutuskan kolom mana yang boleh dipakai dan bagaimana membaca hasilnya.

## Persiapan

- **Dataset:** `//Samples/data/Titanic` (1.309 baris, 12 kolom).
- **Extension:** tidak perlu memasang tambahan.
- **Bab prasyarat:** [Bab 8](bab-08-klasifikasi.md) untuk klasifikasi Titanic, [Bab 9](bab-09-evaluasi-model.md) untuk metrik dan Cross Validation.

### Preprocessing yang diperlukan

| Langkah | Di mana | Alasan |
|---|---|---|
| Membuang `Life Boat` | Auto Model, tahap **Select Inputs** (manual) | Nomor sekoci baru diketahui setelah kejadian (data leakage) |
| Membuang `Name`, `Ticket Number`, `Cabin` | Sudah tidak tercentang secara default | Hampir unik atau sebagian besar kosong |
| Mengisi nilai kosong | Diurus Auto Model di dalam prosesnya | Data latih dan uji dipisah lebih dulu |
| Normalisasi | Tidak ditambahkan manual | Auto Model mengatur persiapan tiap model sendiri |

## Langkah detail

### Bagian A: menyiapkan data dengan Turbo Prep

**Langkah 1.** Klik **Turbo Prep** di bagian atas, klik **Load Data**, pilih `Samples/data/Titanic`, lalu klik **Load Data**.

![Data Titanic di Turbo Prep](../assets/images/bab-19/01-turbo-prep-data.png)

Garis berwarna di atas nama kolom menunjukkan kualitas data. Bagian merah berarti nilai kosong.

**Langkah 2.** Klik **Cleanse**. Panel kiri berisi pilihan pembersihan.

![Panel Cleanse](../assets/images/bab-19/02-turbo-prep-cleanse.png)

**Langkah 3.** Klik judul kolom `Age`, klik **Replace Missing**, pilih `average`, lalu **Apply**.

![Replace Missing pada kolom Age](../assets/images/bab-19/03-turbo-prep-replace-missing.png)

**Langkah 4.** Klik **Commit Cleanse**. Nilai `Age` yang kosong kini terisi rata-rata, yaitu 29,881.

![Hasil setelah Commit Cleanse](../assets/images/bab-19/04-turbo-prep-hasil.png)

**Langkah 5.** Klik **Create Process**. AI Studio membuat proses dari langkah-langkah Anda. Simpan sebagai `bab-19-turbo-prep`.

![Proses yang dibuat Turbo Prep](../assets/images/bab-19/05-turbo-prep-proses.png)

!!! warning "Jangan langsung dipakai untuk mengukur model"
    Rata-rata 29,881 dihitung dari **seluruh** data, termasuk baris yang nanti menjadi data uji. Untuk pemodelan, isi nilai kosong di dalam validasi seperti di [Bab 9](bab-09-evaluasi-model.md).

### Bagian B: membuat model dengan Auto Model

**Langkah 6.** Klik **Auto Model**, pilih `Samples/data/Titanic`, lalu **Next**.

![Memilih data di Auto Model](../assets/images/bab-19/06-auto-model-load.png)

**Langkah 7.** Pilih **Predict**, klik kolom `Survived`, lalu **Next**.

![Memilih tugas Predict dan kolom target](../assets/images/bab-19/07-auto-model-task.png)

**Langkah 8.** Pada **Prepare Target**, biarkan `Class of Highest Interest = Yes`, lalu **Next**. Terlihat 809 `No` dan 500 `Yes`.

![Sebaran kelas target](../assets/images/bab-19/08-auto-model-target.png)

**Langkah 9.** Pada **Select Inputs**, perhatikan warna statusnya. `Name`, `Ticket Number`, dan `Cabin` berwarna merah dan tidak tercentang.

![Pilihan kolom default: Life Boat masih tercentang](../assets/images/bab-19/09-auto-model-inputs.png)

`Life Boat` berwarna kuning tetapi **masih tercentang**.

**Langkah 10.** Hapus centang `Life Boat`. Tersisa 7 kolom masukan, sama dengan yang dipakai di Bab 8. Klik **Next**.

![Life Boat tidak lagi tercentang](../assets/images/bab-19/10-auto-model-tanpa-life-boat.png)

**Langkah 11.** Pada **Model Types**, biarkan semua model aktif, lalu klik **Run**.

![Daftar model dan pengaturan persiapan data](../assets/images/bab-19/11-auto-model-types.png)

**Langkah 12.** Setelah selesai, buka **Comparison → Overview**. Kriteria awalnya `Classification Error` (1 dikurangi accuracy).

![Perbandingan galat klasifikasi 9 model](../assets/images/bab-19/12-auto-model-overview.png)

**Langkah 13.** Ganti kriteria menjadi **AUC** lewat daftar di kiri tabel.

![Perbandingan AUC](../assets/images/bab-19/13-auto-model-auc.png)

**Langkah 14.** Klik **Decision Tree**. Halaman **Model** menampilkan pohonnya.

![Pohon keputusan hasil Auto Model](../assets/images/bab-19/14-auto-model-tree.png)

**Langkah 15.** Klik **Performance** di bawah Decision Tree.

![Metrik Decision Tree](../assets/images/bab-19/15-auto-model-performa.png)

Jumlah baris pada confusion matrix hanya 375, bukan 1.309. Alasannya terlihat di Bagian C.

### Bagian C: membuka prosesnya

**Langkah 16.** Selagi Decision Tree terpilih, klik **Open Process**. Simpan sebagai `bab-19-auto-model-tree`.

![Proses yang dibuat Auto Model](../assets/images/bab-19/16-auto-model-proses.png)

**Langkah 17.** Klik dua kali **Create Validation Set**, pilih **Split Data**, lalu buka **partitions**. Isinya `0.6` dan `0.4`. Tutup dengan **Cancel**.

![Rasio pembagian 0,6 dan 0,4](../assets/images/bab-19/17-auto-model-rasio.png)

**Langkah 18.** Kembali ke proses utama, lalu buka **Validate Model**.

![Validasi dengan beberapa hold-out set](../assets/images/bab-19/18-auto-model-validasi.png)

Data uji (40%) dipecah menjadi beberapa bagian. Operator **Performance Average (Robust)** membuang skor tertinggi dan terendah, lalu merata-ratakan sisanya. Karena itu hanya sebagian baris uji yang masuk hitungan.

## Contoh: Auto Model dibanding model buatan sendiri

Keduanya memakai 7 kolom masukan yang sama. Angka model buatan sendiri berasal dari [Bab 9](bab-09-evaluasi-model.md) (10 fold Cross Validation).

```mermaid
flowchart LR
    A["Data Titanic"] --> B["Buang kolom bocor"]
    B --> C["Auto Model: 60/40, hold-out"]
    B --> D["Buatan sendiri: 10 fold"]
    C --> E["Bandingkan"]
    D --> E
```

| Model | Accuracy buatan sendiri | Accuracy Auto Model | AUC buatan sendiri | AUC Auto Model |
|---|---|---|---|---|
| Decision Tree | 79,07% | 77,9% | 0,808 | 0,762 |
| Naive Bayes | 76,93% | 78,1% | 0,820 | 0,826 |
| Logistic Regression | 76,55% | 76,8% | 0,841 | 0,838 |

Hasil lengkap Auto Model:

| Model | Classification Error | AUC |
|---|---|---|
| Random Forest | **21,1%** | 0,843 |
| Naive Bayes | 21,9% | 0,826 |
| Fast Large Margin | 22,1% | 0,830 |
| Decision Tree | 22,1% | 0,762 |
| Generalized Linear Model | 23,2% | 0,837 |
| Logistic Regression | 23,2% | 0,838 |
| Deep Learning | 23,7% | **0,851** |
| Gradient Boosted Trees | 24,1% | 0,826 |
| Support Vector Machine | 30,2% | 0,698 |

Cara membacanya:

- Selisih antara Auto Model dan model buatan sendiri umumnya kecil. Sebagian berasal dari **cara mengujinya** yang berbeda, bukan hanya dari modelnya.
- Simpangan baku di Auto Model sekitar 3 sampai 6 poin, jadi beda 1 atau 2 poin belum berarti apa-apa.
- Gunakan Auto Model untuk menemukan kandidat dan baseline, lalu uji ulang kandidat itu dengan cara evaluasi yang Anda tentukan sendiri.

## Kesalahan umum

| Gejala | Penyebab | Cara mengatasi |
|---|---|---|
| Galat sangat kecil, terlalu bagus | Kolom bocor masih tercentang | Periksa tiap kolom di **Select Inputs**, jangan hanya mengandalkan warna |
| Angka tidak sama dengan proses buatan sendiri | Cara validasinya berbeda | Bandingkan dengan metode evaluasi yang sama |
| Jumlah baris di confusion matrix lebih sedikit | Hanya data hold-out yang dihitung, dan dua skor ekstrem dibuang | Lihat **Validate Model** pada proses |
| Tombol **Open Process** tidak aktif | Belum memilih model | Klik salah satu model dulu |
| Auto Model lama | Banyak model dengan optimasi otomatis | Matikan model yang tidak diperlukan |

## Latihan

**Latihan 1 (mudah).** Dari hasil Auto Model, model mana yang galatnya paling kecil, dan model mana yang AUC-nya paling tinggi? Mengapa jawabannya bisa berbeda?

**Latihan 2 (sedang).** Di Turbo Prep, isi nilai kosong `Age` lalu buka prosesnya. Nilai apa yang dipakai, dan mengapa tabel hasilnya tidak boleh langsung dipakai untuk menilai model?

**Latihan 3 (menantang).** Jalankan Auto Model lagi dengan `Life Boat` tetap tercentang. Aktifkan hanya Naive Bayes, Generalized Linear Model, Logistic Regression, dan Decision Tree. Apa yang terjadi pada galatnya?

## Jawaban

??? success "Jawaban Latihan 1"
    Galat terkecil: **Random Forest** (21,1%). AUC tertinggi: **Deep Learning** (0,851).

    Galat dihitung pada satu ambang keputusan, sedangkan AUC menilai urutan keyakinan model pada semua ambang. Pilih kriteria sesuai kebutuhan **sebelum** melihat hasilnya.

??? success "Jawaban Latihan 2"
    Nilai yang dipakai adalah rata-rata `Age`, **29,881**. Rata-rata itu dihitung dari seluruh 1.309 baris. Jika tabel hasilnya lalu dibagi menjadi data latih dan uji, informasi data uji sudah ikut masuk ke data latih. Ini bentuk ringan data leakage (lihat [Bab 16](bab-16-optimasi-validasi.md)).

??? success "Jawaban Latihan 3"
    ![Auto Model dengan Life Boat tercentang](../assets/images/bab-19/19-latihan-life-boat.png)

    | Model | Galat tanpa Life Boat | Galat dengan Life Boat |
    |---|---|---|
    | Logistic Regression | 23,2% | **2,9%** |
    | Generalized Linear Model | 23,2% | 3,2% |
    | Naive Bayes | 21,9% | 5,6% |
    | Decision Tree | 22,1% | 20,3% |

    Skornya melonjak karena `Life Boat` hampir sama dengan jawabannya: penumpang yang punya nomor sekoci umumnya selamat. Saat memprediksi sebelum kejadian, kolom ini belum ada, jadi model itu tidak bisa dipakai. Auto Model hanya menandainya kuning; keputusan membuangnya tetap ada pada Anda.

## Ringkasan

- **Turbo Prep** membersihkan data dengan klik, dan **Create Process** mengubahnya menjadi operator.
- **Auto Model** memberi baseline beberapa model dengan cepat.
- **Open Process** menunjukkan cara Auto Model membagi dan menguji data.
- Periksa sendiri kolom masukannya; `Life Boat` membuat hasil tampak luar biasa tetapi palsu.
- Bandingkan model hanya dengan cara evaluasi yang sebanding.

Di [Bab 20](bab-20-deployment-dokumentasi.md), Anda akan mempelajari deployment dan dokumentasi model.
