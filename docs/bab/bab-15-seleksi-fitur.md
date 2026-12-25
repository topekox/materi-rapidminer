# Bab 15: Seleksi Fitur dan Reduksi Dimensi

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Nama operator, parameter, dan angka hasil bisa berbeda pada versi lain.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. membedakan seleksi fitur dengan reduksi dimensi;
2. memberi bobot atribut dengan **Weight by Information Gain** dan memilihnya dengan **Select by Weights**;
3. menjalankan **Forward Selection** dan **Backward Elimination**;
4. meringkas atribut dengan **PCA**;
5. menempatkan seleksi fitur di dalam Cross Validation tanpa data leakage.

## Konsep

Sonar memiliki 60 atribut, tetapi hanya 208 baris. Tidak semua atribut tentu berguna. Mengurangi atribut bisa membuat proses lebih cepat, model lebih mudah dijelaskan, dan kadang hasilnya lebih baik. Kadang hasilnya juga lebih buruk, jadi selalu bandingkan dengan model yang memakai semua atribut.

| Istilah | Arti |
|---|---|
| **Fitur** | Sebutan lain untuk atribut masukan |
| **Seleksi fitur** | Memilih sebagian atribut asli. Atribut terpilih tidak berubah |
| **Reduksi dimensi** | Membentuk atribut baru yang lebih sedikit dari gabungan atribut asli |
| **Filter** | Seleksi berdasarkan nilai tiap atribut terhadap label, tanpa mencoba model. Contoh: Information Gain |
| **Wrapper** | Seleksi dengan mencoba model berulang kali pada berbagai susunan atribut. Contoh: Forward dan Backward |
| **Information gain** | Seberapa banyak sebuah atribut mengurangi ketidakpastian tentang label |
| **PCA** | *Principal Component Analysis*, membentuk komponen baru yang menampung variasi data sebanyak mungkin |
| **Variance threshold** | Bagian variasi data yang harus dipertahankan PCA, misalnya 0,95 = 95% |

| Cara | Mencoba model? | Atribut asli dipertahankan? | Kecepatan |
|---|---|---|---|
| Information Gain | Tidak | Ya | Cepat |
| Forward Selection | Ya, mulai dari kosong lalu menambah | Ya | Lambat |
| Backward Elimination | Ya, mulai dari semua lalu membuang | Ya | Lambat |
| PCA | Tidak | Tidak | Cepat |

## Persiapan

- **Dataset:** `//Samples/data/Sonar` (208 baris, 60 atribut angka, label `Rock` atau `Mine`).
- **Extension:** tidak perlu memasang tambahan.
- **Bab prasyarat:** [Bab 8](bab-08-klasifikasi.md) untuk k-NN, [Bab 9](bab-09-evaluasi-model.md) untuk Cross Validation dan AUC, serta [Bab 14](bab-14-svm-neural-network.md) untuk cara menyambungkan port `pre`.

### Preprocessing yang diperlukan

| Langkah | Dipakai? | Alasan |
|---|---|---|
| **Normalize** untuk k-NN dan PCA | Tidak pada Sonar | Semua atribut Sonar sudah berada pada rentang yang sama, sekitar 0 sampai 1 |
| **Nominal to Numerical** | Tidak | Semua atribut berupa angka |
| **Replace Missing Values** | Tidak | Tidak ada nilai kosong |
| Seleksi fitur dan PCA | Ya, di sisi **Training** | Keduanya belajar dari data |

Pada data dengan skala yang berbeda jauh, pasang **Normalize** (`method = Z-transformation`) sebelum PCA dan k-NN, seperti pada [Bab 14](bab-14-svm-neural-network.md). Tanpa itu, atribut berangka besar mendominasi komponen PCA dan perhitungan jarak k-NN. Lihat juga [Bab 6](bab-06-transformasi-data.md).

!!! warning "Seleksi fitur juga bisa bocor"
    Atribut dipilih berdasarkan label. Jika dipilih dari seluruh data lalu baru divalidasi, data uji sudah ikut menentukan atribut, sehingga skornya terlalu optimis. Letakkan seleksi fitur di dalam Cross Validation.

## Langkah detail

Semua proses memakai **k-NN** dengan `k = 5`. Cross Validation memakai `number of folds = 10`, `stratified sampling`, dan `local random seed = 1992`. **Performance (Binominal Classification)** mencentang `accuracy` dan `AUC`.

### Bagian A: patokan dengan semua atribut

**Langkah 1.** Sambungkan **Retrieve Sonar** ke **Cross Validation**, lalu sambungkan `per` dan `mod` ke port `res`.

**Langkah 2.** Di dalam Cross Validation, tambahkan **k-NN** di sisi Training. Di sisi Testing, tambahkan **Apply Model** dan **Performance**.

**Langkah 3.** Klik **Run** dan simpan sebagai `bab-15-knn-semua`. Buka **PerformanceVector**, lalu **Description**.

![Patokan 60 atribut: accuracy 80,21% dan AUC 0,897](../assets/images/bab-15/01-performa-semua-atribut.png)

### Bagian B: melihat bobot Information Gain

**Langkah 4.** Buat proses baru: sambungkan **Retrieve Sonar** ke **Weight by Information Gain**.

**Langkah 5.** Sambungkan port `wei` milik operator itu ke `res`, lalu klik **Run**. Simpan sebagai `bab-15-bobot-ig`.

![Proses Retrieve Sonar ke Weight by Information Gain](../assets/images/bab-15/02-proses-bobot.png)

**Langkah 6.** Pada hasil **AttributeWeights**, klik judul kolom `weight` sampai urutannya dari yang terbesar.

![Bobot atribut terurut, attribute_11 teratas dengan 0,201](../assets/images/bab-15/03-bobot-information-gain.png)

Sepuluh teratas pada seluruh data adalah `attribute_11`, `12`, `9`, `10`, `13`, `48`, `49`, `51`, `47`, dan `45`. Banyak di antaranya bersebelahan, yang menandakan atribut berdekatan membawa informasi serupa.

Proses ini hanya untuk melihat bobot. Untuk menilai model, seleksi harus dilakukan di dalam Cross Validation seperti di Bagian C.

### Bagian C: Select by Weights di dalam Cross Validation

**Langkah 7.** Buka proses dari Bagian A. Di sisi Training, tambahkan **Weight by Information Gain** dan **Select by Weights** sebelum k-NN.

**Langkah 8.** Sambungkan `tra` ke `exa` milik Weight by Information Gain.

**Langkah 9.** Sambungkan `wei` ke `wei` milik Select by Weights, dan `exa` ke `exa` milik Select by Weights.

**Langkah 10.** Pada Select by Weights, atur `weight relation = top k` dan `k = 10`.

**Langkah 11.** Sambungkan `exa` hasil Select by Weights ke `tra` milik k-NN. Sisi Testing tidak perlu diubah: model hanya memakai atribut yang dipelajarinya.

![Seleksi fitur di sisi Training, parameter top k dengan k 10](../assets/images/bab-15/04-seleksi-dalam-cv.png)

**Langkah 12.** Jalankan dan simpan sebagai `bab-15-ig10`.

![10 atribut teratas: accuracy 74,98% dan AUC 0,804](../assets/images/bab-15/05-performa-ig10.png)

Hasilnya **turun** dibanding 60 atribut. Sepuluh atribut terlalu sedikit untuk k-NN pada data ini.

### Bagian D: PCA

**Langkah 13.** Kembali ke proses Bagian A. Di sisi Training, tambahkan **PCA** sebelum k-NN.

**Langkah 14.** Atur `dimensionality reduction = keep variance` dan `variance threshold = 0.95`.

**Langkah 15.** Sambungkan `tra` ke `exa` milik PCA, `exa` PCA ke `tra` milik k-NN, dan `mod` k-NN ke `mod`.

**Langkah 16.** Sambungkan port `pre` milik PCA ke port `thr` di batas Training dan Testing.

**Langkah 17.** Di sisi Testing, tambahkan **Apply Model** kedua bernama **Apply PCA**. Sambungkan `thr` ke `mod` dan `tes` ke `unl`.

**Langkah 18.** Sambungkan `lab` milik Apply PCA ke `unl` milik **Apply Model**, lalu port `mod` (model k-NN) ke `mod` milik Apply Model.

![PCA di sisi Training dan Apply PCA di sisi Testing](../assets/images/bab-15/06-pca-dalam-cv.png)

**Langkah 19.** Jalankan dan simpan sebagai `bab-15-pca95`. Tab **KNNClassification** menunjukkan 60 atribut sudah menjadi 17 komponen.

![Model k-NN dengan 17 dimensi](../assets/images/bab-15/07-model-pca-17-komponen.png)

![PCA 95%: accuracy 81,67% dan AUC 0,905](../assets/images/bab-15/08-performa-pca95.png)

### Bagian E: Forward Selection

Forward Selection mulai tanpa atribut, lalu menambah satu atribut terbaik pada setiap putaran. Untuk menilai tiap percobaan, di dalamnya perlu validasi sendiri.

**Langkah 20.** Kembali ke proses Bagian A. Di sisi Training, tambahkan **Forward Selection** sebelum k-NN. Sambungkan `tra` ke `exa`, lalu `exa` ke `tra` milik k-NN.

**Langkah 21.** Atur `maximal number of attributes = 10`. Biarkan `speculative rounds = 0` dan `stopping behavior = without increase`.

![Forward Selection di sisi Training Cross Validation](../assets/images/bab-15/09-forward-dalam-cv.png)

**Langkah 22.** Klik dua kali Forward Selection. Di dalamnya, tambahkan **Cross Validation** dan ubah namanya menjadi **Inner Validation**. Sambungkan `exa` ke `exa`, dan `per` ke `per`.

![Inner Validation di dalam Forward Selection](../assets/images/bab-15/10-isi-forward-selection.png)

**Langkah 23.** Pada Inner Validation, atur `number of folds = 5`, `stratified sampling`, dan seed 1992.

**Langkah 24.** Di dalamnya, pasang **k-NN** (`k = 5`), **Apply Model**, dan **Performance (Binominal Classification)** dengan `accuracy`.

![Isi Inner Validation: k-NN, Apply Model, dan Performance](../assets/images/bab-15/11-inner-validation.png)

**Langkah 25.** Jalankan dan simpan sebagai `bab-15-forward`. Proses ini lebih lama dari sebelumnya, di Mac yang dipakai masih di bawah dua menit.

![Model akhir Forward Selection memakai 3 atribut](../assets/images/bab-15/14-model-forward.png)

![Forward Selection: accuracy 79,90% dan AUC 0,841](../assets/images/bab-15/15-performa-forward.png)

Pencarian berhenti pada 3 atribut, jauh di bawah batas 10, karena penambahan berikutnya tidak menaikkan skor validasi dalam.

### Bagian F: Backward Elimination

**Langkah 26.** Ganti Forward Selection dengan **Backward Elimination**. Atur `maximal number of eliminations = 10`.

**Langkah 27.** Isi operator itu dengan Inner Validation yang sama seperti Bagian E.

**Langkah 28.** Jalankan dan simpan sebagai `bab-15-backward`.

![Model akhir Backward Elimination memakai 58 atribut](../assets/images/bab-15/16-model-backward.png)

![Backward Elimination: accuracy 80,19% dan AUC 0,888](../assets/images/bab-15/17-performa-backward.png)

Hanya 2 atribut yang dibuang, walaupun batasnya 10.

## Contoh: cara mana yang terbaik untuk Sonar?

Operator kapal ingin membedakan ranjau (`Mine`) dan batu (`Rock`) dari pantulan sonar, dan bertanya apakah 60 pengukuran itu bisa diringkas.

```mermaid
flowchart LR
    A["Retrieve Sonar"] --> B["Cross Validation 10 fold"]
    B --> C["Training: seleksi fitur atau PCA"]
    C --> D["Training: k-NN"]
    D --> E["Testing: Apply Model"]
    E --> F["Performance"]
```

| Proses | Jumlah atribut | Accuracy | AUC | Mine terdeteksi (dari 111) |
|---|---|---|---|---|
| Semua atribut | 60 | 80,21% ± 7,62 | 0,897 | 96 |
| Information Gain, top 10 | 10 | 74,98% ± 9,27 | 0,804 | 93 |
| Forward Selection | 3 | 79,90% ± 11,98 | 0,841 | 94 |
| Backward Elimination | 58 | 80,19% ± 8,63 | 0,888 | 95 |
| PCA 95% | 17 komponen | **81,67%** ± 4,74 | **0,905** | 98 |

Jumlah atribut Forward dan Backward diambil dari model akhir, yang dilatih pada seluruh data. Pada tiap fold, jumlah dan atribut terpilih bisa berbeda.

Cara membacanya:

- **PCA 95%** mendapat accuracy dan AUC tertinggi di tabel ini, dengan 17 komponen.
- Selisihnya dari patokan kecil (81,67% lawan 80,21%), lebih kecil daripada simpangan bakunya. Ini belum bukti bahwa PCA pasti lebih baik.
- **Forward Selection** hampir menyamai accuracy patokan hanya dengan 3 atribut, tetapi AUC-nya turun dan hasil antar-fold lebih beragam.
- **Backward Elimination** hasilnya praktis sama dengan patokan.

Untuk operator kapal: jika tujuannya mengurangi sensor yang harus dipasang, pilih **seleksi fitur**, karena PCA tetap membutuhkan ke-60 pengukuran untuk menghitung komponennya. Jika tujuannya hanya meringkas data untuk model, PCA layak dicoba.

## Kesalahan umum

| Gejala | Penyebab | Cara mengatasi |
|---|---|---|
| Skor sangat bagus, tetapi turun pada data baru | Seleksi fitur dilakukan sebelum Cross Validation | Pindahkan ke sisi Training |
| Galat atribut tidak cocok setelah PCA | Model PCA tidak diterapkan ke data uji | Sambungkan `pre` ke `thr` dan pasang Apply PCA |
| PCA menyisakan satu atau dua komponen saja | Skala atribut sangat berbeda | Pasang Normalize sebelum PCA |
| Forward atau Backward sangat lama | Terlalu banyak percobaan model | Batasi jumlah atribut, kurangi fold dalam, atau pakai filter |
| Sambungan di subproses hilang setelah impor proses | Ada dua operator bernama sama | Beri nama unik, misalnya `k-NN Dalam` |
| Select by Weights tidak menyisakan atribut yang diharapkan | `weight relation` belum diubah | Atur `top k` lalu isi `k` |

## Latihan

**Latihan 1 (mudah).** Ubah `k` pada Select by Weights menjadi 20. Bandingkan accuracy dan AUC dengan `k = 10`.

**Latihan 2 (sedang).** Turunkan `variance threshold` PCA menjadi 0.80. Berapa komponen yang tersisa, dan bagaimana hasilnya?

**Latihan 3 (menantang).** Pindahkan Forward Selection ke **luar** Cross Validation, sebelum data masuk. Bandingkan skornya dengan Bagian E dan jelaskan perbedaannya.

## Jawaban

??? success "Jawaban Latihan 1"
    Dengan `k = 20`, accuracy **81,14% ± 7,74** dan AUC **0,912**, jauh lebih baik daripada `k = 10` (74,98% dan 0,804).

    ![20 atribut teratas: accuracy 81,14% dan AUC 0,912](../assets/images/bab-15/12-latihan-ig20.png)

    Sepertiga atribut sudah cukup untuk menyamai patokan. Namun memilih `k` terbaik dengan mencoba-coba pada skor Cross Validation yang sama juga membuat skornya sedikit optimis. [Bab 16](bab-16-optimasi-validasi.md) membahas optimasi parameter yang benar.

??? success "Jawaban Latihan 2"
    Tersisa **7 komponen**, dengan accuracy **84,12% ± 6,42** dan AUC **0,893**.

    ![PCA 80%: accuracy 84,12% dan AUC 0,893](../assets/images/bab-15/13-latihan-pca80.png)

    Accuracy naik dibanding 95%, tetapi AUC sedikit turun. Komponen yang dibuang mungkin lebih banyak berisi gangguan daripada informasi, tetapi ini dugaan. Selisihnya masih lebih kecil daripada simpangan baku.

??? success "Jawaban Latihan 3"
    Susunannya: **Retrieve Sonar**, **Forward Selection**, lalu **Cross Validation** berisi k-NN. Sambungkan juga port `att` ke `res` untuk melihat atribut terpilih.

    ![Forward Selection di luar Cross Validation](../assets/images/bab-15/18-latihan-proses-bocor.png)

    Atribut terpilih (bobot 1) adalah `attribute_12`, `attribute_16`, dan `attribute_49`.

    ![Tiga atribut terpilih berbobot 1](../assets/images/bab-15/19-atribut-terpilih-forward.png)

    ![Seleksi di luar validasi: accuracy 82,14% dan AUC 0,876](../assets/images/bab-15/20-latihan-performa-bocor.png)

    | Susunan | Accuracy | AUC |
    |---|---|---|
    | Seleksi di dalam Cross Validation | 79,90% | 0,841 |
    | Seleksi di luar Cross Validation | 82,14% | 0,876 |

    Skor kedua lebih tinggi, bukan karena modelnya lebih baik, tetapi karena data uji sudah ikut memilih atribut. Angka yang layak dilaporkan adalah yang pertama.

## Ringkasan

- **Seleksi fitur** memilih atribut asli; **PCA** membentuk komponen baru.
- **Weight by Information Gain** dan **Select by Weights** cepat, tetapi jumlah atribut (`k`) sangat menentukan.
- **Forward Selection** dan **Backward Elimination** mencoba model berulang kali, sehingga lebih lambat.
- Di Sonar, PCA 95% meringkas 60 atribut menjadi 17 komponen tanpa menurunkan hasil.
- Seleksi fitur di luar Cross Validation membuat skor terlalu optimis.

Di [Bab 16](bab-16-optimasi-validasi.md), Anda akan mempelajari optimasi parameter dan validasi, termasuk data tidak seimbang dan data leakage.
