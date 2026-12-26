# Materi RapidMiner

Belajar data mining dan machine learning dengan RapidMiner (sekarang bernama **AI Studio**), dari membuka aplikasi sampai memakai model pada data baru. Prosesnya disusun dengan menarik dan menyambungkan operator, sehingga Anda tidak perlu bisa menulis kode.

[Mulai dari Bab 1](bab/bab-01-pengenalan-data-mining.md){ .md-button .md-button--primary }
[Langsung ke proyek akhir](#bagian-5-proyek-akhir){ .md-button }

![Proses klasifikasi Titanic di AI Studio, dari Retrieve sampai Performance](assets/images/bab-08/01-proses-decision-tree.png)

Gambar di atas adalah proses dari [Bab 8](bab/bab-08-klasifikasi.md) yang memprediksi keselamatan penumpang Titanic. Klik gambar mana pun di situs ini untuk memperbesarnya.

## Isi setiap bab

- **Konsep** dengan bahasa sederhana, dan istilah baru selalu dijelaskan.
- **Langkah bernomor** lengkap dengan nama operator, port, dan nilai parameter.
- **Screenshot asli** dari aplikasi.
- **Contoh** beserta cara membaca hasilnya.
- **Kesalahan umum** dan cara mengatasinya.
- **Tiga latihan** (mudah, sedang, menantang) dengan jawaban yang bisa dibuka.

## Pilih titik mulai

| Kondisi Anda | Mulai dari |
|---|---|
| Baru mengenal data mining | [Bab 1](bab/bab-01-pengenalan-data-mining.md), lalu ikuti urutannya |
| Paham konsepnya, belum pernah memakai RapidMiner | [Bab 2](bab/bab-02-mengenal-rapidminer.md) |
| Sudah bisa memakai RapidMiner, ingin merapikan data | [Bab 5](bab/bab-05-pembersihan-data.md) |
| Ingin langsung membuat model | [Bab 8](bab/bab-08-klasifikasi.md), lalu [Bab 9](bab/bab-09-evaluasi-model.md) |
| Sudah bisa membuat model, ingin hasil yang lebih baik | [Bab 13](bab/bab-13-ensemble.md) sampai [Bab 16](bab/bab-16-optimasi-validasi.md) |
| Ingin berlatih dengan kasus utuh | [Proyek akhir](#bagian-5-proyek-akhir) |

```mermaid
flowchart LR
    A["Dasar<br>Bab 1-4"] --> B["Persiapan Data<br>Bab 5-7"]
    B --> C["Pemodelan<br>Bab 8-12"]
    C --> D["Lanjutan<br>Bab 13-20"]
    D --> E["Proyek Akhir"]
```

## Daftar materi

### Bagian 1: Dasar

| Bab | Yang dipelajari |
|---|---|
| [1. Pengenalan Data Mining](bab/bab-01-pengenalan-data-mining.md) | Klasifikasi, regresi, clustering, asosiasi, dan CRISP-DM |
| [2. Mengenal RapidMiner](bab/bab-02-mengenal-rapidminer.md) | Instalasi, lisensi, panel aplikasi, dan proses pertama |
| [3. Mengelola Data](bab/bab-03-mengelola-data.md) | Impor Excel, tipe data, role, dan repository |
| [4. Eksplorasi Data](bab/bab-04-eksplorasi-data.md) | Statistik, grafik, dan korelasi |

### Bagian 2: Persiapan Data

| Bab | Yang dipelajari |
|---|---|
| [5. Pembersihan Data](bab/bab-05-pembersihan-data.md) | Nilai kosong, baris ganda, dan data menyimpang |
| [6. Transformasi Data](bab/bab-06-transformasi-data.md) | Menyaring, membuat atribut, normalisasi, dan mengubah tipe |
| [7. Penggabungan dan Ringkasan](bab/bab-07-penggabungan-dan-ringkasan.md) | Join, Append, Aggregate, dan Pivot |

### Bagian 3: Pemodelan

| Bab | Yang dipelajari |
|---|---|
| [8. Klasifikasi](bab/bab-08-klasifikasi.md) | Decision Tree, k-NN, Naive Bayes, dan Logistic Regression |
| [9. Evaluasi Model](bab/bab-09-evaluasi-model.md) | Confusion matrix, precision, recall, AUC, dan Cross Validation |
| [10. Regresi](bab/bab-10-regresi.md) | Linear Regression, k-NN, MAE, RMSE, dan R² |
| [11. Clustering](bab/bab-11-clustering.md) | k-Means, DBSCAN, Agglomerative, dan memilih jumlah cluster |
| [12. Association Rules](bab/bab-12-association-rules.md) | Support, confidence, lift, dan FP-Growth |

### Bagian 4: Lanjutan

| Bab | Yang dipelajari |
|---|---|
| [13. Ensemble](bab/bab-13-ensemble.md) | Random Forest, Gradient Boosted Trees, Bagging, dan AdaBoost |
| [14. SVM dan Neural Network](bab/bab-14-svm-neural-network.md) | SVM, Neural Net, Deep Learning, dan pengaruh normalisasi |
| [15. Seleksi Fitur dan Reduksi Dimensi](bab/bab-15-seleksi-fitur.md) | Bobot atribut, Forward Selection, Backward Elimination, dan PCA |
| [16. Optimasi dan Validasi](bab/bab-16-optimasi-validasi.md) | Optimize Parameters, data tidak seimbang, dan data leakage |
| 17. Text Mining | *Menyusul* |
| [18. Time Series](bab/bab-18-time-series.md) | Tren, musiman, Holt-Winters, ARIMA, dan Windowing |
| [19. Auto Model dan Turbo Prep](bab/bab-19-auto-model-turbo-prep.md) | Persiapan visual dan model baseline otomatis |
| [20. Deployment dan Dokumentasi](bab/bab-20-deployment-dokumentasi.md) | Menyimpan model, menskor data baru, dan pemantauan |

### Bagian 5: Proyek Akhir

Setiap proyek disusun seperti laporan: masalah, data, persiapan, model, evaluasi, dan rekomendasi.

| Proyek | Teknik | Bekal utama |
|---|---|---|
| [1. Prediksi Churn Pelanggan](proyek/proyek-01-churn.md) | Klasifikasi, data tidak seimbang | Bab 8, 9, 13, 16 |
| [2. Prediksi Harga Rumah](proyek/proyek-02-harga-rumah.md) | Regresi, seleksi fitur | Bab 6, 10, 13, 15 |
| [3. Segmentasi Pelanggan](proyek/proyek-03-segmentasi.md) | RFM, clustering | Bab 5, 6, 7, 11 |
| [4. Analisis Keranjang Belanja](proyek/proyek-04-keranjang-belanja.md) | Association rules | Bab 5, 7, 12 |

## Yang perlu disiapkan

- **Aplikasi:** AI Studio yang sudah terpasang dan lisensi yang aktif. Caranya ada di [Bab 2](bab/bab-02-mengenal-rapidminer.md#memasang-ai-studio).
- **Data:** sebagian besar bab memakai data bawaan di `//Samples/data/`. Berkas lain bisa diunduh dari halaman yang memakainya.
- **Pengetahuan awal:** cukup terbiasa dengan tabel, misalnya di Excel.

!!! info "Versi yang dipakai"
    Materi ditulis dengan **Rapidminer AI Studio Educational 2609** di macOS. Nama menu, letak panel, dan angka hasil bisa berbeda pada versi lain.

!!! note "Yang belum tersedia"
    Bab 17 (Text Mining) dan bagian SMOTE di Bab 16 masih menyusul karena membutuhkan extension tambahan.
