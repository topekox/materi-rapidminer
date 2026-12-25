# CLAUDE.md

Panduan untuk menulis materi di repo ini.

## Proyek

Situs materi RapidMiner (sekarang bernama Altair AI Studio), berbasis MkDocs + Material for MkDocs. Bahasa materi: Indonesia. Pembaca: pemula sampai praktisi.

```bash
source .venv/bin/activate
mkdocs serve              # http://127.0.0.1:8000
mkdocs build --strict     # harus lolos sebelum pekerjaan dianggap selesai
```

Konten ada di `docs/`, navigasi di `mkdocs.yml`.

## Tugas

Perdalam setiap bab pada kurikulum di bawah, secara berurutan, dengan langkah detail, screenshot, contoh, latihan, dan jawabannya.

## Struktur file

- Satu file per bab: `docs/bab/bab-01-pengenalan-data-mining.md`, dan seterusnya
- Proyek akhir: `docs/proyek/`
- Gambar: `docs/assets/images/bab-01/`, nama deskriptif (`01-import-data.png`)
- Setiap halaman baru didaftarkan di `nav` pada `mkdocs.yml`, dikelompokkan per Bagian

## Susunan setiap bab

1. **Tujuan pembelajaran**
2. **Konsep:** penjelasan sederhana, istilah baru didefinisikan
3. **Persiapan:** dataset, extension, dan bab prasyarat
4. **Langkah detail:** bernomor, satu aksi per langkah, sebutkan nama operator, port yang disambungkan, dan nilai parameter
5. **Screenshot:** pada langkah penting, dengan teks alternatif
6. **Contoh:** kasus nyata, diagram alur proses (Mermaid), hasil, dan cara membacanya
7. **Kesalahan umum** dan cara mengatasinya
8. **Latihan:** minimal 3 soal (mudah, sedang, menantang)
9. **Jawaban:** dalam blok lipat
10. **Ringkasan**

Format jawaban:

```markdown
??? success "Jawaban Latihan 1"
    Penjelasan, langkah, dan hasil yang diharapkan.
```

## Aturan preprocessing

- Setiap bab pemodelan (Bab 8-18) wajib memuat subbagian **"Preprocessing yang diperlukan"**, ditempatkan di akhir bagian Persiapan, sebelum Langkah detail.
- Isinya hanya langkah yang relevan untuk algoritma dan dataset di bab itu: nama operator, nilai parameter, dan alasannya. Contoh: Normalize untuk k-NN dan k-Means, atau mengubah transaksi ke bentuk tabel item untuk FP-Growth.
- Jika suatu algoritma tidak memerlukan langkah tertentu, sebutkan juga alasannya. Contoh: Decision Tree tidak memerlukan normalisasi.
- Rujuk Bab 5-7 untuk penjelasan lengkap operatornya, jangan mengulang seluruh teorinya.
- Langkah yang belajar dari data (normalisasi, imputasi, seleksi fitur, SMOTE) dilakukan hanya berdasarkan data latih, misalnya di dalam Cross Validation, untuk mencegah data leakage.
- Bab 1, 2, dan 4 tidak memerlukan subbagian ini.

## Aturan screenshot dan keakuratan

- Screenshot diambil langsung dari aplikasi AI Studio yang terinstal di Mac ini (`/Applications/AI Studio 2609.0000.0002.app`). Jangan membuat tampilan tiruan atau gambar rekaan, dan jangan mengambil gambar dari internet.
- Cara mengambil: buka tampilan yang dibutuhkan dengan Computer Use, lalu simpan jendelanya saja (bukan seluruh layar) dengan ID jendela dari `app_list_windows`:

```bash
screencapture -x -o -l<window_id> docs/assets/images/bab-01/01-import-data.png
```

- Buka kembali setiap file hasil tangkapan dan pastikan isinya sesuai langkah sebelum ditautkan di materi.
- Jangan mengubah konfigurasi atau menutup aplikasi saat mengambil screenshot.
- Placeholder hanya dipakai jika tampilan gagal ditangkap dari aplikasi. Tulis placeholder yang menjelaskan apa yang harus ditangkap. Jangan menautkan file gambar yang belum ada karena build `--strict` akan gagal.

```markdown
!!! example "Screenshot belum tersedia"
    Tampilan wizard Import Data pada langkah pemilihan tipe kolom.
```

- Angka hasil (akurasi, RMSE, dan sebagainya) hanya ditulis jika benar-benar berasal dari proses yang dijalankan. Jika belum dijalankan, tandai "belum diverifikasi".
- Nama operator dan menu bisa berbeda antar versi. Cantumkan versi yang dipakai.
- Utamakan dataset bawaan `//Samples/data/` agar pembaca bisa mengulang.

## Kurikulum

### Bagian 1: Pemula

| Bab | Judul | Pokok materi | Latihan inti |
|---|---|---|---|
| 1 | Pengenalan Data Mining | Klasifikasi, regresi, clustering, asosiasi, CRISP-DM | Menentukan jenis tugas dari tiga masalah |
| 2 | Mengenal RapidMiner | Instalasi, lisensi, Repository, Operators, Process, Parameters, Help | Menjalankan data Iris, menghitung baris, atribut, kelas |
| 3 | Mengelola Data | Import Data, tipe data, role `label` dan `id`, Set Role, simpan ke repository | Mengimpor file Excel dan mengatur role |
| 4 | Eksplorasi Data | Statistics, Visualizations, Correlation Matrix | Mencari atribut pembeda spesies Iris |

### Bagian 2: Persiapan Data

| Bab | Judul | Pokok materi | Latihan inti |
|---|---|---|---|
| 5 | Pembersihan Data | Replace/Impute Missing Values, Remove Duplicates, Detect Outlier (Distances), Replace, Map | Membersihkan data Titanic |
| 6 | Transformasi Data | Filter Examples, Select Attributes, Generate Attributes, Normalize, Nominal to Numerical, Discretize | Membuat atribut jumlah anggota keluarga |
| 7 | Penggabungan dan Ringkasan | Join, Append, Aggregate, Pivot | Total belanja per pelanggan |

### Bagian 3: Pemodelan

| Bab | Judul | Pokok materi | Latihan inti |
|---|---|---|---|
| 8 | Klasifikasi | Decision Tree, k-NN, Naive Bayes, Logistic Regression, Split Data, Apply Model, Performance | Prediksi keselamatan penumpang Titanic |
| 9 | Evaluasi Model | Confusion matrix, accuracy, precision, recall, F1, AUC, Cross Validation | Membandingkan algoritma dengan Compare ROCs |
| 10 | Regresi | Linear Regression, MAE, RMSE, R² | Data Polynomial, banding dengan k-NN |
| 11 | Clustering | k-Means, DBSCAN, Agglomerative, Cluster Distance Performance, elbow, Davies-Bouldin | Cluster Iris tanpa label |
| 12 | Association Rules | Support, confidence, lift, FP-Growth, Create Association Rules | Lima aturan terkuat dari data belanja |

### Bagian 4: Praktisi

| Bab | Judul | Pokok materi | Latihan inti |
|---|---|---|---|
| 13 | Ensemble | Random Forest, Gradient Boosted Trees, Bagging, AdaBoost | Banding Decision Tree, Random Forest, GBT |
| 14 | SVM dan Neural Network | SVM, Polynominal by Binominal Classification, Neural Net, Deep Learning | Pengaruh normalisasi pada data Sonar |
| 15 | Seleksi Fitur dan Reduksi Dimensi | Weight by Information Gain, Select by Weights, Forward/Backward, PCA | Mengurangi atribut Sonar |
| 16 | Optimasi dan Validasi | Optimize Parameters (Grid), data tidak seimbang, SMOTE, data leakage, Group Models | Normalisasi di luar vs di dalam Cross Validation |
| 17 | Text Mining | Extension Text Processing, Tokenize, Transform Cases, stopword, stemming, TF-IDF | Sentimen ulasan produk |
| 18 | Time Series | Tren, musiman, Windowing, ARIMA, Holt-Winters, validasi berurutan | Meramal penjualan bulanan |
| 19 | Auto Model dan Turbo Prep | Persiapan visual, baseline otomatis, membuka proses | Banding Auto Model dengan model buatan sendiri |
| 20 | Deployment dan Dokumentasi | Store, Retrieve, Apply Model, ekspor, pencatatan, pemantauan | Skoring Titanic Unlabeled |

### Bagian 5: Proyek Akhir

| Proyek | Teknik |
|---|---|
| Prediksi churn pelanggan | Klasifikasi, data tidak seimbang |
| Prediksi harga rumah | Regresi, seleksi fitur |
| Segmentasi pelanggan | RFM, clustering |
| Analisis keranjang belanja | Association rules |

Format laporan: masalah, data, persiapan, model, evaluasi, rekomendasi.
