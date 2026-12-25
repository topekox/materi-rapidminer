# Bab 10: Regresi

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Nama operator, parameter, dan angka hasil bisa berbeda pada versi lain.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. membedakan regresi dari klasifikasi;
2. membuat model dengan **Linear Regression** dan **k-NN**;
3. membaca MAE, RMSE, dan R²;
4. membaca tabel koefisien;
5. memperbaiki model linear dengan atribut baru.

## Konsep

**Regresi** memprediksi angka, misalnya harga atau suhu. **Klasifikasi** memprediksi kategori.

| Algoritma | Cara kerja singkat |
|---|---|
| **Linear Regression** | Mengalikan tiap atribut dengan koefisien, lalu menjumlahkannya |
| **k-NN** | Mengambil rata-rata nilai `k` contoh yang paling mirip |

### Ukuran galat

**Galat** adalah selisih nilai asli $y$ dan prediksi $\hat{y}$.

| Ukuran | Rumus | Arti |
|---|---|---|
| **MAE** (*absolute error*) | $\frac{1}{n}\sum \lvert y-\hat{y}\rvert$ | Rata-rata besar kesalahan |
| **RMSE** | $\sqrt{\frac{1}{n}\sum (y-\hat{y})^2}$ | Seperti MAE, tetapi kesalahan besar dihukum lebih berat |
| **R²** | $1-\frac{\sum (y-\hat{y})^2}{\sum (y-\bar{y})^2}$ | Bagian variasi yang dijelaskan model |

MAE dan RMSE memakai satuan yang sama dengan label. Makin kecil makin baik. R² paling tinggi 1.

!!! warning "`squared correlation` bukan R²"
    **Performance (Regression)** tidak menyediakan R² dengan rumus di atas. Yang tersedia adalah `squared correlation`, yaitu kuadrat korelasi antara nilai asli dan prediksi. Bagian C menunjukkan cara menghitung R².

## Persiapan

- **Dataset:** `//Samples/data/Polynomial` (200 baris, atribut `a1` sampai `a5`, label berupa angka).
- **Extension:** tidak perlu memasang tambahan.
- **Bab prasyarat:** [Bab 6](bab-06-transformasi-data.md) dan [Bab 9](bab-09-evaluasi-model.md).

![Data Polynomial](../assets/images/bab-10/01-data-polynomial.png)

![Statistik data Polynomial](../assets/images/bab-10/02-statistik-polynomial.png)

Tidak ada nilai kosong. Label berkisar 0,143 sampai 926,739, dengan rata-rata 180,418.

### Preprocessing yang diperlukan

| Algoritma | Langkah | Alasan |
|---|---|---|
| Keduanya | Tidak perlu mengisi nilai kosong atau **Set Role** | Data lengkap dan `label` sudah berperan sebagai label |
| Linear Regression | Tidak perlu **Normalize** | Koefisien menyesuaikan diri dengan skala atribut |
| k-NN | **Normalize**, `Z-transformation`, **di dalam** Cross Validation | k-NN memakai jarak. Rata-rata dan simpangan baku hanya boleh dipelajari dari data latih |

Atribut di data ini berskala hampir sama (0 sampai 10), tetapi **Normalize** tetap dipasang agar prosesnya aman untuk data lain.

## Langkah detail

### Bagian A: Linear Regression

**Langkah 1.** Buat proses baru, tarik **Polynomial** ke kanvas, lalu tambahkan **Cross Validation**.

**Langkah 2.** Atur `number of folds` = `10` dan `sampling type` = `shuffled sampling`. `stratified sampling` hanya untuk label kategori. Klik **Show advanced parameters**, centang `use local random seed`, isi `1992`.

**Langkah 3.** Sambungkan port `mod`, `tes`, dan `per` pertama ke `res`.

![Proses utama dan parameter Cross Validation](../assets/images/bab-10/03-proses-cross-validation.png)

**Langkah 4.** Klik dua kali **Cross Validation**. Di sisi **Training**, pasang **Linear Regression**.

**Langkah 5.** Di sisi **Testing**, pasang **Apply Model**, lalu **Performance (Regression)**. Centang `root mean squared error`, `absolute error`, dan `squared correlation`. Sambungkan `exa` dari **Performance** ke port `tes` di batas kanan.

![Isi Cross Validation dan parameter Performance](../assets/images/bab-10/04-isi-cross-validation.png)

**Langkah 6.** Biarkan parameter **Linear Regression** pada nilai bawaan. `M5 prime` membuang atribut yang kurang berguna.

![Parameter Linear Regression](../assets/images/bab-10/05-parameter-linear-regression.png)

**Langkah 7.** Simpan sebagai `bab-10-cv-linear`, lalu klik **Run**.

### Membaca hasil

Tab **ExampleSet** memuat nilai asli dan `prediction(label)`.

![Nilai asli dan prediksi](../assets/images/bab-10/06-hasil-prediksi.png)

Ada prediksi negatif, padahal nilai label terkecil 0,143. Model garis lurus tidak tahu batas itu.

Tab **LinearRegression** menampilkan koefisien.

![Tabel koefisien](../assets/images/bab-10/07-koefisien-regresi.png)

| Kolom | Arti |
|---|---|
| `Coefficient` | Perubahan prediksi jika atribut naik 1, atribut lain tetap |
| `Std. Coefficient` | Koefisien tanpa pengaruh skala, untuk membandingkan atribut |
| `p-Value`, `Code` | Seberapa kuat bukti bahwa koefisien bukan nol. Makin banyak `*`, makin kuat |

Modelnya adalah:

$$\hat{y} = 31{,}736\,a1 + 42{,}948\,a2 + 23{,}773\,a3 + 3{,}706\,a4 - 4{,}184\,a5 - 304{,}228$$

Tab **PerformanceVector**, bagian **Description**, merangkum ketiga ukuran.

![Performa Linear Regression](../assets/images/bab-10/08-performa-linear-regression.png)

Rata-rata kesalahan (MAE) sebesar 57,9. RMSE (82,0) jauh lebih besar, tanda ada beberapa kesalahan yang sangat besar.

Untuk melihatnya, buka tab **ExampleSet** → **Visualizations**. Pilih `Plot type` = `Scatter / Bubble`, `X-Axis column` = `label`, `Value column` = `prediction(label)`.

![Scatter plot nilai asli dan prediksi Linear Regression](../assets/images/bab-10/09-scatter-asli-vs-prediksi.png)

Prediksi yang sempurna membentuk garis lurus diagonal. Di sini polanya **melengkung**: prediksi terlalu rendah untuk nilai yang sangat kecil dan sangat besar. Artinya hubungan datanya bukan garis lurus.

### Bagian B: k-NN

**Langkah 8.** Salin proses menjadi `bab-10-cv-knn`. Di sisi **Training**, pasang **Normalize** (`Z-transformation`) lalu **k-NN** (`k` = `5`, `weighted vote` tercentang).

**Langkah 9.** Tambahkan **Group Models**. Sambungkan `pre` dari **Normalize** ke `mod` pertama, dan `mod` dari **k-NN** ke `mod` kedua. Keluarannya ke batas sisi Training.

![Proses k-NN](../assets/images/bab-10/10-proses-knn.png)

**Langkah 10.** Klik **Run**, lalu buat scatter plot yang sama.

![Scatter plot k-NN](../assets/images/bab-10/11-scatter-knn.png)

![Performa k-NN](../assets/images/bab-10/12-performa-knn.png)

Titiknya lebih dekat ke diagonal dan tidak ada prediksi negatif. Nilai terbesar masih diprediksi terlalu rendah, karena rata-rata tetangga tidak bisa melebihi nilai yang pernah dilihat.

### Bagian C: Menghitung R²

**Langkah 11.** Pada proses Linear Regression, hapus sambungan lama ke `res`. Sambungkan `tes` dari **Cross Validation** ke **Generate Attributes**: `galat_kuadrat` = `(label-[prediction(label)])^2`.

**Langkah 12.** Tambahkan **Aggregate**: `average` dari `galat_kuadrat`, `variance` dari `label`, dan `count` dari `label`. Kosongkan `group by attributes`.

**Langkah 13.** Tambahkan **Generate Attributes** kedua:

```
R2 = 1-[average(galat_kuadrat)]*[count(label)]/([variance(label)]*([count(label)]-1))
```

Faktor `count/(count-1)` menyesuaikan `variance`, yang dihitung dengan pembagi $n-1$.

![Proses menghitung R kuadrat](../assets/images/bab-10/20-proses-r2.png)

**Langkah 14.** Sambungkan ke `res`, lalu **Run**.

![R kuadrat Linear Regression](../assets/images/bab-10/21-r2-linear.png)

Ulangi pada proses k-NN.

![R kuadrat k-NN](../assets/images/bab-10/22-r2-knn.png)

## Contoh: Memilih model prediksi angka

Kasus: kita ingin memprediksi `label` seakurat mungkin.

| Model | RMSE | MAE | squared correlation | R² |
|---|---|---|---|---|
| Linear Regression | 82,025 ± 18,021 | 57,905 ± 12,848 | 0,818 | 0,793 |
| k-NN (`k` = 5) | **64,539** ± 18,546 | **45,838** ± 11,103 | 0,900 | **0,868** |

!!! note "Rata-rata fold dan gabungan"
    RMSE, MAE, dan `squared correlation` di tabel adalah rata-rata 10 fold. R² dihitung sekali dari gabungan 200 prediksi.

```mermaid
flowchart TD
    A["Buat model linear"] --> B["Lihat scatter plot"]
    B -->|"pola melengkung"| C["Coba model non-linear atau atribut baru"]
    B -->|"sekitar diagonal"| D["Model linear cukup"]
    C --> E["Bandingkan RMSE dengan Cross Validation"]
```

**Cara membacanya:** k-NN mengurangi MAE sekitar 12 poin. Namun model linear lebih mudah dijelaskan lewat koefisien. Latihan 3 menunjukkan cara mendapatkan keduanya.

Menghitung satu baris dengan rumus koefisien: untuk baris pertama data (`a1` = 0,637, `a2` = 8,442, `a3` = 2,116, `a4` = 2,772, `a5` = 8,448), prediksinya sekitar 103,8, sedangkan nilai aslinya 88,016.

## Kesalahan umum

| Masalah | Penyebab | Cara mengatasi |
|---|---|---|
| Semua prediksi k-NN bernilai `0` | `k` = 1 dengan `weighted vote` pada regresi | Hapus centang `weighted vote`, lihat Latihan 2 |
| Cross Validation menolak `stratified sampling` | Label berupa angka | Pakai `shuffled sampling` |
| `squared correlation` dianggap R² | Rumusnya berbeda | Hitung R² sendiri |
| Memilih model hanya dari `squared correlation` | Ukuran itu tidak melihat besar galat | Utamakan RMSE atau MAE |
| Nilai atribut di hasil berubah menjadi sekitar -2 sampai 2 | Data uji ikut dinormalisasi | Wajar, label tidak berubah |

## Latihan

### Latihan 1 (mudah): Tetangga lebih banyak

Jalankan k-NN dengan `k` = `15`. Bandingkan RMSE dan `squared correlation` dengan `k` = `5`.

### Latihan 2 (sedang): Hasil yang janggal

Jalankan k-NN dengan `k` = `1`. Periksa kolom prediksinya, cari penyebabnya, lalu perbaiki.

### Latihan 3 (menantang): Membantu model linear

Tambahkan atribut baru dengan **Generate Attributes** agar **Linear Regression** mengalahkan k-NN.

## Jawaban

??? success "Jawaban Latihan 1"
    ![Performa k-NN dengan k sama dengan 15](../assets/images/bab-10/15-latihan-performa-knn15.png)

    | `k` | RMSE | MAE | squared correlation |
    |---|---|---|---|
    | 5 | 64,539 | 45,838 | 0,900 |
    | 15 | 74,519 | 51,038 | 0,907 |

    `squared correlation` naik sedikit, tetapi RMSE dan MAE memburuk. Urutan prediksinya sedikit lebih baik, sedangkan besar angkanya lebih meleset.

??? success "Jawaban Latihan 2"
    Semua prediksi bernilai `0`, sehingga RMSE menjadi 254,481.

    ![Semua prediksi bernilai nol](../assets/images/bab-10/13-latihan-knn1-prediksi-nol.png)

    Pada versi ini, gabungan `k` = 1 dan `weighted vote` pada regresi menghasilkan nol. Hapus centang `weighted vote`, lalu **Run** lagi.

    ![Performa k-NN k sama dengan 1 tanpa bobot](../assets/images/bab-10/14-latihan-performa-knn1.png)

    RMSE menjadi 79,728 dan MAE 59,874. Masih lebih buruk daripada `k` = 5. Selalu lihat beberapa baris prediksi, jangan hanya angka ringkasannya.

??? success "Jawaban Latihan 3"
    **Percobaan pertama: pangkat.** Sebelum **Cross Validation**, tambahkan **Generate Attributes** berisi kuadrat dan kubik tiap atribut.

    ![Daftar rumus pangkat](../assets/images/bab-10/16-latihan-rumus-pangkat.png)

    ![Performa dengan suku pangkat](../assets/images/bab-10/17-latihan-performa-pangkat.png)

    RMSE 83,458, tidak lebih baik daripada model awal (82,025).

    **Percobaan kedua: interaksi.** Ganti daftarnya dengan perkalian antaratribut: `a1_a2` = `a1*a2`, `a1_a3` = `a1*a3`, `a2_a3` = `a2*a3`, dan `a1_a2_a3` = `a1*a2*a3`.

    ![Performa dengan suku interaksi](../assets/images/bab-10/18-latihan-performa-interaksi.png)

    | Model | RMSE | MAE | squared correlation |
    |---|---|---|---|
    | Linear awal | 82,025 | 57,905 | 0,818 |
    | k-NN (`k` = 5) | 64,539 | 45,838 | 0,900 |
    | Linear + interaksi | **28,021** | **19,480** | **0,976** |

    ![Koefisien model interaksi](../assets/images/bab-10/19-latihan-koefisien-interaksi.png)

    Pada model akhir, `M5 prime` hanya mempertahankan `a1`, `a2`, `a3`, dan tiga perkalian berpasangan. `a4`, `a5`, dan `a1_a2_a3` dibuang.

    Membuat atribut dari rumus per baris tidak mempelajari apa pun dari data, sehingga boleh dilakukan sebelum **Cross Validation**. Namun jika Anda mencoba banyak rumus dan memilih yang terbaik, angka terakhirnya cenderung sedikit terlalu optimistis.

## Ringkasan

- Regresi memprediksi angka. Nilai galat makin kecil makin baik.
- RMSE peka terhadap kesalahan besar, MAE lebih mudah dibaca.
- `squared correlation` tidak sama dengan R².
- Scatter plot membantu menemukan pola yang terlewat.
- Atribut yang tepat bisa lebih berpengaruh daripada mengganti algoritma.

Di [Bab 11](bab-11-clustering.md), Anda akan mempelajari clustering.
