# Bab 9: Evaluasi Model

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Nama operator, parameter, dan angka hasil bisa berbeda pada versi lain.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. membaca *confusion matrix*;
2. menghitung accuracy, precision, recall, dan F1;
3. menilai model dengan **Cross Validation**;
4. membaca kurva ROC dan nilai AUC;
5. membandingkan beberapa algoritma dengan **Compare ROCs**.

## Konsep

### Confusion matrix

Di bab ini kelas **positif** adalah `Yes` (selamat). Setiap tebakan masuk ke salah satu dari empat kotak:

| | Sebenarnya `No` | Sebenarnya `Yes` |
|---|---|---|
| Diprediksi `No` | **TN** (*true negative*) | **FN** (*false negative*) |
| Diprediksi `Yes` | **FP** (*false positive*) | **TP** (*true positive*) |

### Ukuran

| Ukuran | Rumus | Pertanyaan yang dijawab |
|---|---|---|
| **Accuracy** | $\frac{TP+TN}{\text{semua}}$ | Berapa bagian tebakan yang benar? |
| **Precision** | $\frac{TP}{TP+FP}$ | Dari yang ditebak `Yes`, berapa yang benar? |
| **Recall** | $\frac{TP}{TP+FN}$ | Dari yang sebenarnya `Yes`, berapa yang ditemukan? |
| **F1** (*f measure*) | $2\cdot\frac{P\cdot R}{P+R}$ | Keseimbangan precision dan recall |
| **AUC** | luas di bawah kurva ROC | Seberapa baik model mengurutkan `Yes` di atas `No`? |

AUC bernilai 0,5 untuk tebakan acak dan 1 untuk urutan sempurna.

### Cross Validation

Satu kali **Split Data** dipengaruhi keberuntungan. **Cross Validation** membagi data menjadi *k* bagian (*fold*). Model dilatih *k* kali, dan setiap bagian mendapat satu giliran menjadi data uji.

```mermaid
flowchart LR
    D["Data: 10 fold"] --> L["Latih pada 9 fold"]
    L --> U["Uji pada 1 fold sisanya"]
    U -->|"ulangi 10 kali"| L
    U --> R["Rata-rata dan simpangan baku"]
```

## Persiapan

- **Dataset:** `//Samples/data/Titanic` (1.309 baris: 500 `Yes`, 809 `No`).
- **Extension:** tidak perlu memasang tambahan.
- **Bab prasyarat:** [Bab 8](bab-08-klasifikasi.md).

### Preprocessing yang diperlukan

| Langkah | Operator dan nilai | Di mana | Alasan |
|---|---|---|---|
| Pilih atribut | **Select Attributes**: delapan atribut seperti Bab 8 | Sebelum validasi | Membuang atribut tak berguna dan `Life Boat` (leakage) |
| Tentukan label | **Set Role**: `Survived` = `label` | Sebelum validasi | |
| Tentukan kelas positif | **Remap Binominals**: `Survived`, negatif `No`, positif `Yes` | Sebelum validasi | Precision, recall, dan AUC dihitung untuk kelas positif |
| Isi nilai kosong | **Replace Missing Values**: `Age`, `Passenger Fare`, `Port of Embarkation`; `average` | **Di dalam** validasi, sisi latih | Rata-rata hanya boleh dipelajari dari data latih |
| Normalisasi | **Normalize**: `Z-transformation` | **Di dalam** validasi, hanya untuk k-NN | k-NN memakai jarak |

Decision Tree dan Naive Bayes tidak memerlukan normalisasi. Logistic Regression punya parameter `standardize` sendiri. Penjelasan operatornya ada di [Bab 5](bab-05-pembersihan-data.md) sampai [Bab 7](bab-07-penggabungan-dan-ringkasan.md).

!!! warning "Preprocessing ikut masuk ke dalam Cross Validation"
    Jika nilai kosong diisi sebelum **Cross Validation**, data uji ikut menentukan rata-ratanya. Itu data leakage.

## Langkah detail

### Bagian A: Cross Validation untuk Decision Tree

**Langkah 1.** Buat proses baru: **Retrieve Titanic** → **Select Attributes** → **Set Role**, dengan pengaturan seperti Bab 8.

**Langkah 2.** Tambahkan **Remap Binominals**: `attribute filter type` = `single`, `attribute` = `Survived`, centang `include special attributes`, `negative value` = `No`, `positive value` = `Yes`.

![Parameter Remap Binominals](../assets/images/bab-09/02-parameter-remap-binominals.png)

!!! tip "Cara lain"
    **Performance (Binominal Classification)** juga punya parameter `manually set positive class`. **Remap Binominals** dipakai di sini karena sekaligus berlaku untuk **Compare ROCs**.

**Langkah 3.** Tambahkan **Cross Validation**. Atur `number of folds` = `10` dan `sampling type` = `stratified sampling`. Klik **Show advanced parameters**, centang `use local random seed`, isi `1992`.

**Langkah 4.** Sambungkan port `mod` dan `per` pertama dari **Cross Validation** ke `res`.

![Proses utama dan parameter Cross Validation](../assets/images/bab-09/01-proses-cross-validation.png)

**Langkah 5.** Klik dua kali **Cross Validation**. Muncul dua sisi: **Training** dan **Testing**.

**Langkah 6.** Di sisi **Training**, pasang **Replace Missing Values** lalu **Decision Tree** (`criterion` = `gain ratio`, `maximal depth` = `10`).

**Langkah 7.** Tambahkan **Group Models**. Sambungkan `pre` dari **Replace Missing Values** ke port `mod` pertama, dan `mod` dari **Decision Tree** ke port `mod` kedua. Keluarannya disambungkan ke `mod` di batas sisi Training.

**Group Models** menyatukan preprocessing dan model, sehingga data uji diproses dengan urutan yang sama.

**Langkah 8.** Di sisi **Testing**, pasang **Apply Model**, lalu **Performance (Binominal Classification)**. Centang `accuracy`, `AUC`, `precision`, `recall`, dan `f measure`. Sambungkan `per` ke port `per` di batas kanan.

![Isi Cross Validation](../assets/images/bab-09/03-isi-cross-validation.png)

**Langkah 9.** Kembali ke proses utama, simpan sebagai `bab-09-cv-tree`, lalu klik **Run**.

### Membaca hasil

Tab **PerformanceVector** menampilkan daftar kriteria di kiri.

![Confusion matrix hasil Cross Validation](../assets/images/bab-09/04-confusion-matrix.png)

`accuracy: 79.07% +/- 2.24%` berarti rata-rata sepuluh fold 79,07%, dengan simpangan baku 2,24 poin. Matriksnya menjumlahkan semua fold, sehingga totalnya 1.309.

Klik kriteria **AUC** untuk melihat kurva ROC. Sumbu mendatar adalah *false positive rate*, sumbu tegak *true positive rate* (recall). Garis merah adalah kurvanya, garis biru menunjukkan ambangnya, dan bayangan menunjukkan variasi antar fold.

![Kurva ROC Decision Tree](../assets/images/bab-09/05-kurva-roc-auc.png)

Klik **Description** untuk melihat semua ukuran sekaligus.

![Ringkasan metrik Decision Tree](../assets/images/bab-09/06-ringkasan-metrik-decision-tree.png)

!!! note "Rata-rata fold dan micro average"
    Precision tertulis 78,80%, sedangkan `micro average` 77,43%. Angka pertama adalah rata-rata precision tiap fold. Angka kedua dihitung dari matriks gabungan: $319/(319+93)$.

### Bagian B: Algoritma lain

**Langkah 10.** Salin proses, ganti **Decision Tree** dengan **Logistic Regression**, lalu **Run**.

![Ringkasan metrik Logistic Regression](../assets/images/bab-09/07-ringkasan-metrik-logistic-regression.png)

**Langkah 11.** Ulangi dengan **k-NN** (`k` = `5`). Tambahkan **Normalize** setelah **Replace Missing Values**, dan sambungkan `pre`-nya ke **Group Models**. Urutannya: isi nilai kosong, normalisasi, model.

![Ringkasan metrik k-NN](../assets/images/bab-09/08-ringkasan-metrik-knn.png)

**Langkah 12.** Ulangi dengan **Naive Bayes**.

![Ringkasan metrik Naive Bayes](../assets/images/bab-09/09-ringkasan-metrik-naive-bayes.png)

### Bagian C: Compare ROCs

**Langkah 13.** Buat salinan proses, ganti **Cross Validation** dengan **Compare ROCs**: `number of folds` = `10`, `sampling type` = `stratified sampling`, `local random seed` = `1992`. Sambungkan port `roc` ke `res`.

**Langkah 14.** Klik dua kali **Compare ROCs**. Buat empat rantai, satu per algoritma, masing-masing dari port `tra` sampai **Group Models** lalu ke port `mod`.

**Langkah 15.** Ganti nama tiap **Group Models** (klik operator, tekan ++f2++) menjadi `Model Decision Tree`, `Model k-NN`, `Model Naive Bayes`, dan `Model Logistic Regression`. Nama ini muncul di legenda.

![Empat rantai di dalam Compare ROCs](../assets/images/bab-09/10-isi-compare-rocs.png)

**Langkah 16.** Simpan sebagai `bab-09-compare-roc`, lalu **Run**. Nilai bawaan `roc bias` adalah `optimistic`.

![Perbandingan ROC dengan bias optimistic](../assets/images/bab-09/11-compare-rocs-optimistic.png)

**Langkah 17.** Ubah `roc bias` menjadi `neutral`, lalu **Run** lagi.

![Perbandingan ROC dengan bias neutral](../assets/images/bab-09/12-compare-rocs-neutral.png)

!!! warning "`roc bias` bisa membalik kesimpulan"
    Dengan `optimistic`, Decision Tree tampak paling unggul. Dengan `neutral`, kurvanya justru paling rendah di bagian kanan. Pohon memberi `confidence` yang sama pada semua baris di satu daun. `optimistic` menganggap baris `Yes` selalu diurutkan lebih dulu di antara nilai yang sama. Untuk membandingkan model, pakai `neutral`.

## Contoh: Model mana yang dipilih?

Kasus: petugas ingin menemukan sebanyak mungkin penumpang yang berpeluang selamat.

| Algoritma | Accuracy | Precision | Recall | F1 | AUC |
|---|---|---|---|---|---|
| Decision Tree | 79,07% ± 2,24 | 78,80% | 63,80% | 69,46% | 0,808 |
| k-NN (`k` = 5) | **79,38%** ± 3,32 | 74,93% | 69,60% | **71,84%** | 0,837 |
| Naive Bayes | 76,93% ± 3,90 | 76,31% | 58,02% | 65,71% | 0,820 |
| Logistic Regression | 76,55% ± 3,71 | 67,95% | **75,81%** | 71,06% | **0,841** |

```mermaid
flowchart TD
    A{"Apa yang paling penting?"} -->|"Jangan lewatkan Yes"| R["Recall: Logistic Regression"]
    A -->|"Tebakan Yes harus tepat"| P["Precision: Decision Tree"]
    A -->|"Seimbang"| F["F1: k-NN"]
```

**Cara membacanya:**

- Tidak ada model yang unggul di semua ukuran.
- Selisih accuracy Decision Tree dan k-NN (0,31 poin) jauh lebih kecil daripada simpangan bakunya, sehingga keduanya praktis setara.
- Logistic Regression accuracy-nya terendah, tetapi recall dan AUC-nya tertinggi.
- Semua model jauh di atas tebakan "semua `No`" (61,8%).

Bandingkan juga dengan [Bab 8](bab-08-klasifikasi.md): dari satu pembagian, Logistic Regression hanya menemukan 52% `Yes`. Dengan 10 fold hasilnya 75,81%. Angka dari satu pembagian bisa menyesatkan.

!!! note "Model keluaran Cross Validation"
    Port `mod` berisi model yang dilatih ulang pada **seluruh** data. Sepuluh model fold hanya dipakai untuk mengukur.

## Kesalahan umum

| Masalah | Penyebab | Cara mengatasi |
|---|---|---|
| Precision dan recall terasa terbalik | Kelas positifnya `No` | Pasang **Remap Binominals**, cek tulisan `positive class` |
| Hasil validasi terlalu bagus | Preprocessing di luar validasi | Pindahkan ke sisi Training |
| Error saat **Apply Model** | Preprocessing model tidak ikut | Gabungkan dengan **Group Models** |
| Legenda ROC berbunyi `Group Models (2)` | Nama operator bawaan | Ganti nama operatornya |
| Proses lama | 10 fold berarti melatih berkali-kali | Gunakan 5 fold saat mencoba |

## Latihan

### Latihan 1 (mudah): Menghitung sendiri

Hasil k-NN: TN = 691, FN = 152, FP = 118, TP = 348. Hitung accuracy, precision, recall, dan F1.

### Latihan 2 (sedang): Jumlah fold

Jalankan Decision Tree dengan `number of folds` = `5`. Apa yang berubah dibanding 10 fold?

### Latihan 3 (menantang): Menggeser ambang

Naikkan recall Logistic Regression dengan ambang `0,3`. Apa yang dikorbankan?

## Jawaban

??? success "Jawaban Latihan 1"
    - Accuracy $= (348+691)/1309 = 79{,}37\%$
    - Precision $= 348/(348+118) = 74{,}68\%$
    - Recall $= 348/(348+152) = 69{,}60\%$
    - F1 $= 2\times348/(2\times348+118+152) = 72{,}05\%$

    Angka ini sama dengan `micro average` pada hasil k-NN.

??? success "Jawaban Latihan 2"
    Ubah `number of folds` menjadi `5`, lalu **Run**.

    ![Metrik Decision Tree dengan 5 fold](../assets/images/bab-09/13-latihan-metrik-5-fold.png)

    | Fold | Accuracy | Recall | F1 | AUC |
    |---|---|---|---|---|
    | 10 | 79,07% | 63,80% | 69,46% | 0,808 |
    | 5 | 78,53% | 60,81% | 67,87% | 0,808 |

    AUC sama, sedangkan recall turun sekitar 3 poin. Pada 5 fold, data latih tiap model lebih sedikit (80% dibanding 90%).

??? success "Jawaban Latihan 3"
    Di sisi **Testing**, tambahkan **Create Threshold** (`threshold` = `0.3`, `first class` = `No`, `second class` = `Yes`) dan **Apply Threshold** antara **Apply Model** dan **Performance**.

    ![Proses dengan ambang 0,3](../assets/images/bab-09/14-latihan-proses-ambang.png)

    Tanda peringatan kuning pada **Apply Threshold** tidak menghalangi proses ini berjalan.

    ![Metrik dengan ambang 0,3](../assets/images/bab-09/15-latihan-metrik-ambang.png)

    | Ambang | Precision | Recall | Accuracy | AUC |
    |---|---|---|---|---|
    | bawaan | 67,95% | 75,81% | 76,55% | 0,841 |
    | 0,3 | 65,05% | 80,41% | 75,71% | 0,841 |

    Recall naik (402 dari 500 ditemukan, sebelumnya 379), dengan harga lebih banyak *false positive* (220, sebelumnya 186). AUC tidak berubah karena urutan `confidence` sama. Pilih ambang berdasarkan biaya tiap jenis kesalahan, dan jangan menyetelnya berulang kali pada data yang sama dengan yang dilaporkan.

## Ringkasan

- Accuracy saja tidak cukup. Lihat precision, recall, F1, dan AUC.
- Cross Validation memberi rata-rata dan simpangan baku.
- Preprocessing yang belajar dari data berada di sisi Training.
- Periksa kelas positif dan `roc bias` sebelum menyimpulkan.
- Model terbaik bergantung pada tujuan pemakaiannya.

Di [Bab 10](bab-10-regresi.md), Anda akan mempelajari regresi.
