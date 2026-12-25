# Bab 16: Optimasi dan Validasi

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Nama operator, parameter, dan angka hasil bisa berbeda pada versi lain.

!!! warning "Bagian SMOTE belum tersedia"
    **SMOTE Upsampling** berasal dari extension **Operator Toolbox**. Saat bab ini ditulis, Rapidminer Marketplace sedang maintenance sehingga extension itu belum bisa dipasang. Data tidak seimbang di bab ini ditangani dengan operator bawaan. Langkah dan hasil SMOTE **belum diverifikasi** dan akan ditambahkan kemudian.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. mencari nilai parameter dengan **Optimize Parameters (Grid)**;
2. menilai model hasil optimasi dengan jujur memakai validasi bertingkat;
3. menangani data tidak seimbang dan membaca recall kelas minoritas;
4. mengenali dan mencegah data leakage;
5. menggabungkan preprocessing dan model dengan **Group Models**.

## Konsep

| Istilah | Arti |
|---|---|
| **Parameter** | Pengaturan yang kita pilih sebelum model belajar, misalnya `k` pada k-NN |
| **Grid search** | Mencoba semua nilai atau kombinasi nilai yang ditentukan, lalu memilih yang terbaik |
| **Validasi bertingkat** (*nested*) | Cross Validation luar untuk menilai, dengan pencarian parameter di dalamnya |
| **Data tidak seimbang** | Satu kelas jauh lebih sedikit daripada kelas lain |
| **Undersampling** | Mengurangi baris kelas mayoritas |
| **Upsampling** | Memperbanyak baris kelas minoritas, misalnya dengan menyalin |
| **SMOTE** | Upsampling dengan membuat baris buatan di antara baris minoritas yang berdekatan |
| **Data leakage** | Informasi dari data uji ikut masuk ke pelatihan, sehingga skor tidak jujur |
| **Recall** | Bagian dari suatu kelas yang berhasil ditemukan model |

Aturan utamanya: **apa pun yang belajar dari data hanya boleh melihat data latih.** Ini berlaku untuk normalisasi, imputasi, seleksi fitur, upsampling, dan pemilihan parameter.

## Persiapan

- **Dataset:** `//Samples/data/Sonar` (208 baris, 60 atribut angka, label `Rock` atau `Mine`).
- **Extension:** tidak perlu, selama bagian SMOTE belum ditambahkan.
- **Bab prasyarat:** [Bab 6](bab-06-transformasi-data.md) untuk **Normalize**, [Bab 9](bab-09-evaluasi-model.md) untuk confusion matrix dan Cross Validation, [Bab 14](bab-14-svm-neural-network.md) untuk port `pre`, dan [Bab 15](bab-15-seleksi-fitur.md) untuk data leakage pada seleksi fitur.

### Preprocessing yang diperlukan

| Langkah | Dipakai di | Alasan |
|---|---|---|
| **Normalize**, `method = Z-transformation` | Bagian D dan Latihan 1 | k-NN menghitung jarak, jadi peka terhadap skala |
| **Sample** (`balance data`) | Bagian C | Membuat data tidak seimbang, lalu menyeimbangkan data latih |
| **Filter Examples**, **Sample (Bootstrapping)**, **Append** | Bagian C | Upsampling tanpa extension |
| **Replace Missing Values** | Tidak dipakai | Sonar tidak memiliki nilai kosong |
| **Nominal to Numerical** | Tidak dipakai | Semua atribut berupa angka |

Pada Bagian A dan B, **Normalize** sengaja tidak dipakai supaya pengaruh parameter terlihat sendiri. Atribut Sonar sudah berada pada rentang yang sama, sekitar 0 sampai 1.

## Langkah detail

Kecuali disebut lain, semua proses memakai **k-NN** dengan `k = 5`, Cross Validation `number of folds = 10`, `stratified sampling`, dan `local random seed = 1992`.

### Bagian A: mencari `k` dengan Optimize Parameters (Grid)

**Langkah 1.** Sambungkan **Retrieve Sonar** ke port `inp` **Optimize Parameters (Grid)**. Sambungkan `per` dan `par` ke port `res`.

![Retrieve Sonar tersambung ke Optimize Parameters](../assets/images/bab-16/01-proses-grid.png)

**Langkah 2.** Klik dua kali operator itu. Di dalamnya, pasang **Cross Validation** (diberi nama **Inner Validation**) berisi k-NN, **Apply Model**, dan **Performance (Binominal Classification)** dengan `accuracy` dan `AUC`.

**Langkah 3.** Sambungkan `inp` ke `exa`, `per` ke `per`, dan `mod` ke `mod`.

![Inner Validation di dalam Optimize Parameters](../assets/images/bab-16/03-isi-grid.png)

**Langkah 4.** Kembali ke proses utama, pilih Optimize Parameters, lalu klik **Edit Parameter Settings...**.

**Langkah 5.** Pilih operator **k-NN**, pindahkan parameter `k` ke **Selected Parameters**, lalu isi `Min = 1`, `Max = 25`, `Steps = 12`, `Scale = linear`. Hasilnya 13 nilai: 1, 3, 5, dan seterusnya sampai 25.

![Pengaturan grid untuk k-NN.k](../assets/images/bab-16/02-parameter-grid.png)

**Langkah 6.** Klik **OK**, jalankan, dan simpan sebagai `bab-16-grid`. Tab **ParameterSet** menampilkan nilai terbaik.

![Nilai terbaik k = 1 dengan accuracy 82,62%](../assets/images/bab-16/04-hasil-parameter.png)

**Langkah 7.** Buka tab **Optimize Parameters** untuk melihat semua percobaan, lalu klik judul kolom `k-NN.k` untuk mengurutkannya.

![Log grid: accuracy turun dari k = 1 sampai k = 13](../assets/images/bab-16/05-log-grid.png)

!!! note "AUC 0,500 pada k = 1"
    Pada `k = 1`, AUC yang tampil adalah 0,500 walaupun accuracy-nya tertinggi. Kemungkinan penyebabnya, satu tetangga hanya memberi keyakinan yang hampir sama untuk semua baris, sehingga tidak bisa diurutkan. Jika AUC penting, jangan memilih parameter hanya dari accuracy.

### Bagian B: menilai hasil optimasi dengan jujur

Skor 82,62% dipakai untuk **memilih** `k`, lalu dilaporkan juga sebagai hasil. Itu cenderung terlalu optimis. Cara yang lebih jujur adalah menaruh pencarian parameter di dalam Cross Validation luar.

**Langkah 8.** Buat proses dengan **Cross Validation** (10 fold). Di sisi Training, pasang **Optimize Parameters (Grid)** seperti Bagian A, tetapi Inner Validation memakai **5 fold**.

**Langkah 9.** Sambungkan `tra` ke `inp`, dan `mod` milik Optimize Parameters ke `mod`. Di sisi Testing, pasang **Apply Model** dan **Performance**.

![Optimize Parameters di sisi Training Cross Validation](../assets/images/bab-16/06-grid-dalam-cv.png)

**Langkah 10.** Jalankan dan simpan sebagai `bab-16-grid-nested`. Proses ini jauh lebih lama karena setiap fold luar menjalankan seluruh grid.

![Validasi bertingkat: accuracy 81,69% dan AUC 0,618](../assets/images/bab-16/07-performa-grid-nested.png)

Accuracy turun menjadi **81,69%**. Angka inilah yang layak dilaporkan. AUC yang rendah (0,618) kemungkinan karena sebagian fold memilih `k = 1`.

### Bagian C: data tidak seimbang

Untuk berlatih, kita buat Sonar menjadi tidak seimbang: 97 `Rock` dan hanya 20 `Mine`.

**Langkah 11.** Susun **Retrieve Sonar**, **Sample**, lalu **Cross Validation** berisi k-NN.

**Langkah 12.** Pada Sample, atur `sample = absolute`, centang `balance data`, isi `sample size per class` dengan `Rock = 97` dan `Mine = 20`, serta seed 1992. `balance data` dan seed ada di parameter lanjutan.

![Parameter Sample untuk membuat data tidak seimbang](../assets/images/bab-16/08-sample-timpang.png)

**Langkah 13.** Pada Performance, centang `accuracy`, `AUC`, `precision`, dan `recall`. Jalankan dan simpan sebagai `bab-16-timpang`.

![Data tidak seimbang: accuracy 83,79% tetapi recall Mine 15%](../assets/images/bab-16/09-performa-timpang.png)

Accuracy 83,79% terlihat bagus, padahal hanya **3 dari 20** ranjau yang ditemukan. Model yang selalu menjawab `Rock` pun sudah mendapat sekitar 82,9% (97 dari 117).

**Langkah 14.** Coba **undersampling**: di dalam Cross Validation, sisi Training, tambahkan **Sample** kedua sebelum k-NN dengan `Rock = 18` dan `Mine = 18`. Beri nama **Sample (Seimbang)**. Sisi Testing tidak diubah.

![Undersampling hanya di sisi Training](../assets/images/bab-16/10-undersampling-dalam-cv.png)

![Undersampling: accuracy 63,33% dan recall Mine 65%](../assets/images/bab-16/11-performa-undersampling.png)

Recall `Mine` naik menjadi 65%, tetapi accuracy turun menjadi 63,33% karena banyak `Rock` salah dikira ranjau. Simpan sebagai `bab-16-timpang-undersampling`.

**Langkah 15.** Coba **upsampling**: ganti Sample (Seimbang) dengan **Filter Examples** (`class` `equals` `Mine`), **Sample (Bootstrapping)** (`sample = absolute`, `sample size = 87`, seed 1992), dan **Append**.

**Langkah 16.** Sambungkan `exa` Filter Examples ke Sample (Bootstrapping), lalu ke Append. Sambungkan juga port `unm` (baris yang bukan `Mine`) ke Append, dan hasil Append ke k-NN.

![Upsampling di sisi Training](../assets/images/bab-16/12-upsampling-dalam-cv.png)

**Langkah 17.** Jalankan dan simpan sebagai `bab-16-upsampling`.

![Upsampling: accuracy 75,98% dan recall Mine 75%](../assets/images/bab-16/13-performa-upsampling.png)

!!! warning "Kelas positif bisa berubah"
    Setelah **Append**, AI Studio menganggap `Rock` sebagai kelas positif, sehingga nilai `precision` dan `recall` pada tab Description adalah milik `Rock`. Untuk `Mine`, baca baris **class recall** pada kolom `true Mine` di tabel. Selalu periksa tulisan `positive class` sebelum melaporkan angka.

### Bagian D: Group Models

Di Bab 14, data uji memerlukan **Apply Model** tersendiri untuk normalisasi. **Group Models** menggabungkan aturan normalisasi dan model menjadi satu.

**Langkah 18.** Di dalam Cross Validation, sisi Training, pasang **Normalize**, **k-NN**, dan **Group Models**.

**Langkah 19.** Sambungkan port `pre` milik Normalize ke masukan `mod` pertama Group Models, dan `mod` milik k-NN ke masukan kedua. Urutan ini penting: normalisasi harus diterapkan lebih dulu.

**Langkah 20.** Sambungkan keluaran Group Models ke `mod`. Sisi Testing cukup satu **Apply Model**.

![Group Models menggabungkan Normalize dan k-NN](../assets/images/bab-16/14-group-models.png)

**Langkah 21.** Jalankan dan simpan sebagai `bab-16-group`. Tab **GroupedModel** berisi dua model berurutan: `Z-Transformation` dan `KNNClassification`.

![Isi model gabungan](../assets/images/bab-16/15-model-gabungan.png)

![Normalize di dalam Cross Validation: accuracy 82,21% dan AUC 0,917](../assets/images/bab-16/16-performa-normalize-dalam.png)

## Contoh: mendeteksi ranjau yang jumlahnya sedikit

Sebuah kapal hanya memiliki 20 contoh pantulan ranjau dan 97 contoh batu. Melewatkan ranjau jauh lebih berbahaya daripada salah curiga pada batu, sehingga yang diperhatikan adalah **recall Mine**.

```mermaid
flowchart LR
    A["Data tidak seimbang"] --> B["Cross Validation"]
    B --> C["Training: seimbangkan data"]
    C --> D["Training: k-NN"]
    D --> E["Testing: data asli"]
    E --> F["Baca recall Mine"]
```

| Cara | Accuracy | Ranjau ditemukan (dari 20) | Recall Mine | Precision Mine |
|---|---|---|---|---|
| Tanpa penanganan | 83,79% | 3 | 15% | 60,00% |
| Undersampling di Training | 63,33% | 13 | 65% | 26,53% |
| Upsampling di Training | 75,98% | 15 | **75%** | 39,47% |

Cara membacanya:

- Accuracy tertinggi justru milik model yang paling sering melewatkan ranjau.
- Pada percobaan ini, upsampling menemukan ranjau terbanyak. Precision-nya 39,47%, artinya dari setiap 10 peringatan hanya sekitar 4 yang benar ranjau.
- Ranjau hanya 20 baris, yaitu 2 baris pada tiap fold. Hasilnya mudah berubah jika seed atau sampelnya berbeda, jadi jangan menyimpulkan upsampling selalu lebih baik daripada undersampling.

## Kesalahan umum

| Gejala | Penyebab | Cara mengatasi |
|---|---|---|
| Accuracy tinggi, kelas minoritas hampir tidak ditemukan | Data tidak seimbang | Baca recall dan precision per kelas |
| Skor sangat tinggi setelah upsampling | Upsampling dilakukan sebelum Cross Validation | Pindahkan ke sisi Training |
| Skor grid lebih tinggi daripada pada data baru | Skor yang dipakai memilih parameter dilaporkan sebagai hasil | Pakai validasi bertingkat |
| Recall ternyata milik kelas yang salah | Kelas positif bukan yang dikira | Periksa `positive class`, atau baca tabel per kelas |
| Hasil data uji aneh setelah Group Models | Urutan model terbalik | Sambungkan preprocessing sebelum model |
| Grid sangat lama | Terlalu banyak kombinasi dan fold | Kurangi `Steps` atau fold dalam |

## Latihan

**Latihan 1 (mudah).** Pindahkan **Normalize** ke **luar** Cross Validation, sebelum data masuk. Bandingkan dengan Bagian D.

**Latihan 2 (sedang).** Tambahkan parameter `weighted vote` (`true` dan `false`) ke grid Bagian A. Berapa percobaan yang dijalankan, dan mana yang terbaik?

**Latihan 3 (menantang).** Lakukan upsampling **sebelum** Cross Validation, dengan `sample size = 97`. Bandingkan recall `Mine` dengan Bagian C dan jelaskan perbedaannya.

## Jawaban

??? success "Jawaban Latihan 1"
    Susunannya: **Retrieve Sonar**, **Normalize**, lalu **Cross Validation** berisi k-NN.

    ![Normalize di luar Cross Validation](../assets/images/bab-16/17-latihan-normalize-luar.png)

    ![Normalize di luar: accuracy 81,26% dan AUC 0,923](../assets/images/bab-16/18-latihan-performa-luar.png)

    | Susunan | Accuracy | AUC |
    |---|---|---|
    | Tanpa Normalize ([Bab 15](bab-15-seleksi-fitur.md)) | 80,21% | 0,897 |
    | Normalize di dalam Cross Validation | 82,21% | 0,917 |
    | Normalize di luar Cross Validation | 81,26% | 0,923 |

    Selisih keduanya kecil, dan tidak searah: accuracy sedikit turun, AUC sedikit naik. Kebocoran tidak selalu menaikkan skor secara mencolok. Susunan di dalam Cross Validation tetap yang benar, karena saat model dipakai nanti, rata-rata data baru belum diketahui.

??? success "Jawaban Latihan 2"
    Jumlah percobaan menjadi 13 × 2 = **26**. Yang terbaik tetap `k = 1` dengan accuracy 82,62%.

    ![Hasil grid dengan dua parameter](../assets/images/bab-16/19-latihan-grid-dua-parameter.png)

    ![Log 26 percobaan](../assets/images/bab-16/20-latihan-log-dua-parameter.png)

    Pada data ini, `true` dan `false` memberi accuracy yang sama pada `k` yang sama. Pemeriksaan terpisah dengan `k = 25` dan `weighted vote` dimatikan juga menghasilkan 70,19%, sama dengan log. Jadi menambah parameter tidak selalu mengubah hasil, tetapi selalu menambah waktu.

??? success "Jawaban Latihan 3"
    Susunannya: **Retrieve Sonar**, **Sample**, **Filter Examples**, **Sample (Bootstrapping)** dan **Append**, baru **Cross Validation**.

    ![Upsampling sebelum Cross Validation](../assets/images/bab-16/21-latihan-upsampling-luar.png)

    ![Upsampling di luar: recall Mine 96,91%](../assets/images/bab-16/22-latihan-performa-bocor.png)

    | Susunan | Accuracy | Recall Mine |
    |---|---|---|
    | Upsampling di dalam Cross Validation | 75,98% | 75,00% |
    | Upsampling di luar Cross Validation | 85,53% | 96,91% |

    Skor kedua tidak jujur. Baris `Mine` disalin sebelum data dibagi, sehingga salinan baris yang sama bisa berada di data latih **dan** data uji. Model cukup mengingatnya. Data ujinya pun sudah berubah menjadi 194 baris, bukan data asli.

## Ringkasan

- **Optimize Parameters (Grid)** mencoba semua nilai yang ditentukan.
- Skor yang dipakai memilih parameter cenderung optimis; validasi bertingkat memberi angka yang lebih jujur.
- Pada data tidak seimbang, baca recall dan precision, bukan hanya accuracy.
- Upsampling, undersampling, dan normalisasi dilakukan di sisi Training.
- **Group Models** menyatukan preprocessing dan model.
- **SMOTE** akan ditambahkan setelah extension Operator Toolbox bisa dipasang.

Bab 17 (text mining) menyusul setelah extension Text Processing bisa dipasang. Sementara itu, lanjutkan ke [Bab 18](bab-18-time-series.md) tentang time series.
