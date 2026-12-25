# Bab 14: SVM dan Neural Network

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Nama operator, parameter, dan angka hasil bisa berbeda pada versi lain.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. menjelaskan cara kerja dasar SVM dan jaringan saraf;
2. menjalankan **SVM**, **Neural Net**, dan **Deep Learning**;
3. memakai model dua kelas untuk data dengan banyak kelas lewat **Polynominal by Binominal Classification**;
4. memasang **Normalize** di dalam Cross Validation tanpa data leakage;
5. menjelaskan pengaruh skala atribut terhadap hasil.

## Konsep

**SVM** (*Support Vector Machine*) mencari garis pemisah dua kelas dengan jarak selebar mungkin ke data terdekat. **Neural Network** terdiri atas lapisan simpul yang saling terhubung; bobot tiap hubungan diperbaiki berulang kali selama pelatihan.

| Istilah | Arti |
|---|---|
| **Support vector** | Baris data yang menentukan letak garis pemisah |
| **Kernel** | Cara mengukur kemiripan dua baris. `dot` menghasilkan pemisah lurus, `radial` pemisah melengkung |
| **gamma** | Pada kernel radial, seberapa cepat kemiripan turun saat jarak membesar |
| **Hidden layer** | Lapisan simpul di antara masukan dan keluaran |
| **Epoch / training cycle** | Satu putaran belajar atas data latih |
| **Normalisasi** | Menyamakan skala atribut |

SVM dan Neural Network menghitung nilai atribut secara langsung. Atribut berangka besar dapat mendominasi atribut berangka kecil, sehingga keduanya peka terhadap skala. Ini berbeda dengan pohon pada [Bab 13](bab-13-ensemble.md).

## Persiapan

- **Dataset:** `//Samples/data/Sonar` (208 baris, 60 atribut angka, label `Rock` atau `Mine`) dan `//Samples/data/Iris` (150 baris, 3 kelas).
- **Extension:** tidak perlu memasang tambahan.
- **Bab prasyarat:** [Bab 6](bab-06-transformasi-data.md) untuk **Normalize**, [Bab 9](bab-09-evaluasi-model.md) untuk Cross Validation dan AUC.

### Preprocessing yang diperlukan

| Algoritma | Langkah | Alasan |
|---|---|---|
| **SVM** | **Normalize**, `method = Z-transformation` | Peka terhadap skala |
| **Neural Net** | **Normalize**, `method = Z-transformation` | Peka terhadap skala |
| **Deep Learning** | Tidak perlu operator tambahan | Parameter `standardize` sudah tercentang |

- **Normalize belajar dari data** (rata-rata dan simpangan baku), jadi diletakkan di bagian **Training** Cross Validation. Data uji diubah memakai nilai dari data latih.
- **Nominal to Numerical** tidak diperlukan karena semua atribut Sonar dan Iris berupa angka. SVM dan Neural Net tidak bisa memakai atribut nominal.
- **Replace Missing Values** tidak diperlukan karena kedua data tidak memiliki nilai kosong.

SVM juga punya parameter `scale` dan Neural Net punya `normalize` untuk menskalakan sendiri. Di bab ini keduanya **tidak dicentang**, supaya pengaruh operator **Normalize** terlihat jelas.

## Langkah detail

Semua proses memakai susunan Cross Validation seperti di Bab 13: `number of folds = 10`, `stratified sampling`, `local random seed = 1992`, dan **Performance (Binominal Classification)** dengan `accuracy` serta `AUC`.

### Bagian A: SVM tanpa normalisasi

**Langkah 1.** Sambungkan **Retrieve Sonar** ke **Cross Validation**, lalu sambungkan `per` dan `mod` ke port `res`.

**Langkah 2.** Di dalam Cross Validation, tambahkan **SVM** di sisi Training. Di sisi Testing, tambahkan **Apply Model** dan **Performance**.

**Langkah 3.** Pilih SVM, atur `kernel type = dot`. Klik **Show advanced parameters**, lalu hapus centang `scale`. Parameter lain dibiarkan.

![Parameter SVM dengan scale tidak dicentang](../assets/images/bab-14/01-parameter-svm.png)

**Langkah 4.** Klik **Run** dan simpan sebagai `bab-14-svm-tanpa`. Tab **Kernel Model** menampilkan bobot `w` tiap atribut.

![Bobot atribut pada model SVM](../assets/images/bab-14/02-model-svm.png)

**Langkah 5.** Buka **PerformanceVector**, lalu **Description**.

![SVM tanpa normalisasi: accuracy 72,12% dan AUC 0,824](../assets/images/bab-14/03-performa-svm-tanpa.png)

### Bagian B: SVM dengan Normalize

**Langkah 6.** Di sisi Training, tambahkan **Normalize** (`method = Z-transformation`) sebelum SVM.

**Langkah 7.** Sambungkan `tra` ke `exa` milik Normalize, `exa` Normalize ke `tra` milik SVM, dan `mod` SVM ke `mod`.

**Langkah 8.** Sambungkan port `pre` milik Normalize ke port `thr` di batas Training dan Testing. Port ini membawa aturan normalisasi ke sisi Testing.

**Langkah 9.** Di sisi Testing, tambahkan **Apply Model** kedua dan beri nama **Apply Normalize**. Sambungkan `thr` ke `mod`, dan `tes` ke `unl`.

**Langkah 10.** Sambungkan `lab` milik Apply Normalize ke `unl` milik **Apply Model**, lalu port `mod` (model SVM) ke `mod` milik Apply Model.

![Normalize di sisi Training dan Apply Normalize di sisi Testing](../assets/images/bab-14/04-normalize-dalam-cv.png)

**Langkah 11.** Jalankan proses.

![SVM dengan normalisasi: accuracy 75,40% dan AUC 0,850](../assets/images/bab-14/05-performa-svm-normalize.png)

### Bagian C: Neural Net

**Langkah 12.** Buat proses seperti Bagian A, tetapi ganti learner dengan **Neural Net**. Atur `training cycles = 200`, `learning rate = 0.01`, `momentum = 0.9`. Pada parameter lanjutan, hapus centang `normalize` dan aktifkan seed 1992.

![Parameter Neural Net](../assets/images/bab-14/06-parameter-neural-net.png)

**Langkah 13.** Jalankan. Tab model menampilkan jaringannya: 60 atribut masuk, satu hidden layer berisi 32 simpul yang dibuat otomatis, dan dua simpul keluaran.

![Tampilan tab model Neural Net, sebagian jaringan](../assets/images/bab-14/07-model-neural-net.png)

Jaringan ini lebih tinggi daripada layar, sehingga di tab model Anda perlu menggulir. Untuk melihatnya utuh, pilih **File → Print/Export Image**, pilih **Neural Net**, lalu **Export Image** dan simpan sebagai PNG. Gambar berikut adalah hasil ekspornya, dengan ruang kosong di kanan dipotong. Simpul abu-abu adalah *bias*, masukan tetap yang menggeser hasil perhitungan.

![Jaringan saraf utuh: 60 simpul masukan, 32 simpul hidden layer, dan 2 simpul keluaran](../assets/images/bab-14/07-model-neural-net-utuh.png){ width="400" }

![Neural Net tanpa normalisasi: accuracy 77,88% dan AUC 0,830](../assets/images/bab-14/08-performa-nn-tanpa.png)

**Langkah 14.** Tambahkan **Normalize** dan **Apply Normalize** seperti Langkah 6 sampai 10, lalu jalankan.

![Neural Net dengan normalisasi: accuracy 77,90% dan AUC 0,863](../assets/images/bab-14/09-performa-nn-normalize.png)

### Bagian D: Deep Learning

**Langkah 15.** Ganti learner dengan **Deep Learning** tanpa Normalize. Biarkan `activation = Rectifier`, dua hidden layer (masing-masing 50 simpul), dan `epochs = 10`. Centang `reproducible`, lalu pada parameter lanjutan isi seed 1992.

![Parameter Deep Learning](../assets/images/bab-14/10-parameter-deep-learning.png)

**Langkah 16.** Gulir panel parameter dan pastikan `standardize` tercentang.

![Parameter standardize pada Deep Learning](../assets/images/bab-14/11-standardize-deep-learning.png)

**Langkah 17.** Jalankan.

![Deskripsi model Deep Learning](../assets/images/bab-14/12-model-deep-learning.png)

!!! warning "Angka di Description berasal dari data latih"
    AUC 1,0 dan nol kesalahan di halaman ini bukan kemampuan model pada data baru. Pakai hasil Cross Validation.

![Deep Learning: accuracy 83,17% dan AUC 0,910](../assets/images/bab-14/13-performa-deep-learning.png)

### Bagian E: Banyak kelas pada Iris

SVM di atas hanya menerima dua kelas, sedangkan Iris punya tiga.

**Langkah 18.** Ganti data dengan **Retrieve Iris**. Di sisi Training, tambahkan **Polynominal by Binominal Classification** dengan `classification strategies = 1 against all`.

**Langkah 19.** Klik dua kali operator itu, tambahkan **SVM** (`kernel type = dot`, `scale` dicentang), lalu sambungkan `tra` dan `mod`.

![SVM di dalam Polynominal by Binominal Classification](../assets/images/bab-14/14-isi-polynominal-binominal.png)

**Langkah 20.** Di sisi Testing, gunakan **Performance (Classification)** dengan `accuracy`, lalu jalankan. Operator ini membuat satu model untuk setiap kelas.

![Tiga model satu lawan semua](../assets/images/bab-14/15-model-polynominal.png)

![SVM pada Iris: accuracy 90,00%](../assets/images/bab-14/16-performa-iris.png)

`Iris-setosa` hampir selalu benar (98%). Kesalahan terbanyak pada `Iris-versicolor` (recall 78%), yang 11 barisnya ditebak `Iris-virginica`.

## Contoh: apakah normalisasi berpengaruh pada Sonar?

```mermaid
flowchart LR
    R["Retrieve Sonar"] --> CV["Cross Validation"]
    subgraph T["Training"]
        N["Normalize"] --> L["SVM atau Neural Net"]
    end
    subgraph U["Testing"]
        A["Apply Normalize"] --> M["Apply Model"] --> P["Performance"]
    end
    CV --> N
    N -->|"aturan normalisasi"| A
    L -->|"model"| M
```

| Model | Normalize | Accuracy | AUC | Mine terdeteksi | Rock dikenali |
|---|---|---|---|---|---|
| SVM (dot) | Tidak | 72,12% ± 8,38 | 0,824 | 96 dari 111 | 54 dari 97 |
| SVM (dot) | Ya | 75,40% ± 8,24 | 0,850 | 86 dari 111 | 71 dari 97 |
| Neural Net | Tidak | 77,88% ± 6,89 | 0,830 | 100 dari 111 | 62 dari 97 |
| Neural Net | Ya | 77,90% ± 9,81 | 0,863 | 91 dari 111 | 71 dari 97 |
| Deep Learning | `standardize` | 83,17% ± 6,07 | 0,910 | 96 dari 111 | 77 dari 97 |

Cara membacanya:

- Pengaruh normalisasi di Sonar **kecil**. Semua atributnya memang sudah berada di rentang 0 sampai 1. Selisih beberapa persen masih di dalam variasi antar fold.
- AUC naik pada kedua model setelah dinormalisasi.
- Accuracy Neural Net praktis tetap, tetapi **jenis kesalahannya berubah**: lebih banyak `Mine` lolos, lebih sedikit `Rock` yang salah. Untuk pendeteksian ranjau, perubahan ini merugikan.
- **Deep Learning** tertinggi di percobaan ini, juga di atas GBT pada Bab 13 (78,26%, AUC 0,876) dengan pembagian fold yang sama.

Pengaruh skala baru tampak besar jika atributnya sangat berbeda. Lihat Latihan 3.

## Kesalahan umum

| Gejala atau kesalahan | Penyebab | Cara mengatasi |
|---|---|---|
| SVM menolak data Iris | Label memiliki lebih dari dua kelas | Bungkus dengan **Polynominal by Binominal Classification** |
| Semua baris ditebak satu kelas | `gamma` tidak cocok dengan skala data | Coba `gamma` lebih kecil (Latihan 2) |
| **Normalize** diletakkan sebelum Cross Validation | Data uji ikut menentukan rata-rata dan simpangan baku | Pindahkan ke sisi Training |
| Data uji tidak dinormalisasi | Port `pre` tidak disambungkan | Pakai **Apply Model** dengan model dari `pre` |
| Hasil Deep Learning berubah-ubah | `reproducible` tidak dicentang | Centang dan isi seed |

## Latihan

**Latihan 1 (mudah).** Dari tabel **Contoh**, model mana yang mengenali `Mine` paling banyak? Apakah model itu juga yang accuracy-nya tertinggi?

**Latihan 2 (sedang).** Pada SVM dengan Normalize, ubah `kernel type = radial`. Bandingkan `kernel gamma = 1.0` dengan `0.01`.

**Latihan 3 (menantang).** Kalikan `attribute_1` dengan 1000, lalu jalankan SVM (dot) tanpa dan dengan Normalize. Apa yang terjadi?

## Jawaban

??? success "Jawaban Latihan 1"
    **Neural Net tanpa Normalize**: 100 dari 111 `Mine`. Accuracy-nya 77,88%, bukan yang tertinggi (Deep Learning 83,17%), karena hanya 62 dari 97 `Rock` yang dikenali.

    Model terbaik ditentukan oleh kesalahan mana yang paling mahal, bukan hanya oleh accuracy.

??? success "Jawaban Latihan 2"
    Ubah parameter SVM, lalu jalankan dua kali.

    ![Kernel radial gamma 1: semua ditebak Mine](../assets/images/bab-14/17-latihan-radial-gamma1.png)

    ![Kernel radial gamma 0,01](../assets/images/bab-14/18-latihan-radial-gamma001.png)

    | `kernel gamma` | Accuracy | AUC |
    |---|---|---|
    | 1,0 | 53,38% | 0,880 |
    | 0,01 | 80,26% | 0,910 |

    Pada `gamma = 1.0`, semua 208 baris ditebak `Mine`. Kernel radial menghitung `exp(-gamma × jarak²)`. Setelah Z-transformation pada 60 atribut, jarak kuadrat antar baris umumnya sekitar 120, sehingga kemiripannya mendekati nol: setiap baris hanya mirip dengan dirinya sendiri. Urutan confidence masih bermakna (AUC 0,880), tetapi keputusannya tidak.

    Nilai `gamma` yang cocok bergantung pada skala dan jumlah atribut. Nilai 0,01 di sini hanya satu percobaan; pencarian yang sistematis dibahas di Bab 16.

??? success "Jawaban Latihan 3"
    Tambahkan **Generate Attributes** antara Retrieve Sonar dan Cross Validation. Isi `function descriptions`: nama `attribute_1`, ekspresi `attribute_1*1000`.

    ![Proses dengan Generate Attributes](../assets/images/bab-14/19-latihan-proses-skala.png)

    ![Tanpa normalisasi: accuracy 58,62%](../assets/images/bab-14/20-latihan-skala-tanpa.png)

    ![Dengan normalisasi: accuracy 74,93%](../assets/images/bab-14/21-latihan-skala-normalize.png)

    | SVM (dot) | Data asli | `attribute_1` × 1000 |
    |---|---|---|
    | Tanpa Normalize | 72,12% (AUC 0,824) | 58,62% (AUC 0,650) |
    | Dengan Normalize | 75,40% (AUC 0,850) | 74,93% (AUC 0,851) |

    Informasinya sama, hanya satuannya yang berubah, tetapi SVM tanpa normalisasi turun jauh. Dengan Normalize hasilnya hampir tidak terpengaruh. Di data nyata, satuan seperti rupiah dan tahun sering bercampur, sehingga langkah ini penting.

## Ringkasan

- **SVM** dan **Neural Network** peka terhadap skala atribut.
- **Normalize** diletakkan di sisi Training, dan aturannya diteruskan ke Testing lewat port `pre`.
- Di Sonar pengaruhnya kecil karena skalanya sudah seragam; satu atribut yang dikali 1000 sudah cukup membuat SVM turun dari 72% ke 59%.
- `gamma` yang tidak cocok membuat kernel radial menebak satu kelas saja.
- **Polynominal by Binominal Classification** memungkinkan model dua kelas dipakai untuk banyak kelas.

Di [Bab 15](bab-15-seleksi-fitur.md), Anda akan mempelajari seleksi fitur dan reduksi dimensi untuk mengurangi atribut Sonar.
