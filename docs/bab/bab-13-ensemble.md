# Bab 13: Ensemble

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Nama operator, parameter, dan angka hasil bisa berbeda pada versi lain.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. menjelaskan mengapa gabungan banyak model sering lebih baik daripada satu model;
2. membedakan **bagging** dan **boosting**;
3. menjalankan **Random Forest**, **Gradient Boosted Trees**, **Bagging**, dan **AdaBoost**;
4. membandingkan hasilnya secara adil dengan Cross Validation dan **Compare ROCs**.

## Konsep

**Ensemble** menggabungkan banyak model menjadi satu keputusan. Ibaratnya meminta pendapat banyak orang: kesalahan satu orang bisa tertutup oleh yang lain, asalkan mereka tidak salah dengan cara yang sama.

| Istilah | Arti |
|---|---|
| **Model dasar** (*base learner*) | Model kecil yang digabungkan, di bab ini Decision Tree |
| **Bagging** | Banyak model dilatih terpisah pada sampel acak, lalu hasilnya digabung dengan voting |
| **Boosting** | Model dilatih berurutan; model berikutnya memperbaiki kesalahan model sebelumnya |
| **Overfitting** | Model terlalu hafal data latih sehingga buruk pada data baru |

| Operator | Jenis | Cara kerja singkat |
|---|---|---|
| **Bagging** | Bagging | Setiap model dilatih pada sampel acak dari baris data |
| **Random Forest** | Bagging + acak atribut | Seperti bagging, ditambah pilihan atribut acak di setiap percabangan |
| **AdaBoost** | Boosting | Baris yang salah ditebak diberi bobot lebih besar pada putaran berikutnya |
| **Gradient Boosted Trees** | Boosting | Setiap pohon baru mengoreksi sisa kesalahan pohon-pohon sebelumnya |

```mermaid
flowchart LR
    subgraph B["Bagging: berjalan terpisah"]
        direction TB
        D1["Sampel 1"] --> M1["Pohon 1"]
        D2["Sampel 2"] --> M2["Pohon 2"]
        D3["Sampel 3"] --> M3["Pohon 3"]
        M1 --> V["Voting"]
        M2 --> V
        M3 --> V
    end
    subgraph C["Boosting: berurutan"]
        direction TB
        P1["Pohon 1"] -->|"kesalahannya"| P2["Pohon 2"]
        P2 -->|"kesalahannya"| P3["Pohon 3"]
        P3 --> S["Gabungan berbobot"]
    end
```

## Persiapan

- **Dataset:** `//Samples/data/Sonar`, berisi 208 baris, 60 atribut angka (`attribute_1` sampai `attribute_60`), dan label `class` (97 `Rock`, 111 `Mine`). Tugasnya membedakan batu dan ranjau dari pantulan sonar.
- **Extension:** tidak perlu memasang tambahan.
- **Bab prasyarat:** [Bab 8](bab-08-klasifikasi.md) untuk Decision Tree dan [Bab 9](bab-09-evaluasi-model.md) untuk Cross Validation, AUC, dan Compare ROCs.

### Preprocessing yang diperlukan

Data Sonar tidak memerlukan operator preprocessing untuk algoritma di bab ini.

| Langkah | Dipakai? | Alasan |
|---|---|---|
| **Normalize** ([Bab 6](bab-06-transformasi-data.md)) | Tidak | Pohon hanya membandingkan nilai dengan ambang, jadi skala atribut tidak berpengaruh |
| **Nominal to Numerical** | Tidak | Semua atribut sudah berupa angka |
| **Replace Missing Values** ([Bab 5](bab-05-pembersihan-data.md)) | Tidak | Sonar tidak memiliki nilai kosong |
| Penyeimbangan kelas | Tidak | Perbandingan kelas 97 : 111 cukup seimbang |

Jika data Anda memerlukan imputasi, seleksi fitur, atau SMOTE, letakkan operatornya **di dalam** bagian Training pada Cross Validation agar tidak terjadi data leakage.

## Langkah detail

### Bagian A: Pohon tunggal sebagai patokan

**Langkah 1.** Klik **New Process**, lalu seret `//Samples/data/Sonar` dari panel Repository ke kanvas.

**Langkah 2.** Tambahkan **Cross Validation**. Sambungkan `out` milik **Retrieve Sonar** ke `exa`.

**Langkah 3.** Atur Cross Validation: `number of folds = 10` dan `sampling type = stratified sampling`. Klik **Show advanced parameters**, centang `use local random seed`, lalu isi `local random seed = 1992`. Dengan seed ini, semua algoritma diuji pada pembagian fold yang sama.

**Langkah 4.** Sambungkan `per` dan `mod` milik Cross Validation ke port `res`.

![Proses utama: Retrieve Sonar dan Cross Validation](../assets/images/bab-13/01-proses-cross-validation.png)

**Langkah 5.** Klik dua kali Cross Validation. Di sisi **Training**, tambahkan **Decision Tree** (`criterion = gain ratio`, `maximal depth = 10`). Sambungkan `tra` ke `tra`, lalu `mod` ke `mod`.

**Langkah 6.** Di sisi **Testing**, tambahkan **Apply Model** dan **Performance (Binominal Classification)**. Sambungkan `mod` ke `mod`, `tes` ke `unl`, `lab` ke `lab`, lalu `per` ke `per`.

**Langkah 7.** Pada Performance, centang `accuracy` dan `AUC`.

Susunan di dalam Cross Validation sama untuk semua algoritma. Hanya operator di sisi Training yang diganti. Gambar berikut memakai Random Forest.

![Isi Cross Validation: learner di Training, Apply Model dan Performance di Testing](../assets/images/bab-13/02-isi-cross-validation.png)

!!! note "Ikon peringatan pada Performance"
    Ikon segitiga kuning bisa muncul sebelum proses dijalankan. Proses di bab ini tetap berjalan.

**Langkah 8.** Klik **Run**. Simpan proses sebagai `bab-13-cv-tree`.

![Pohon tunggal yang dilatih dari seluruh data](../assets/images/bab-13/03-pohon-tunggal.png)

**Langkah 9.** Buka tab **PerformanceVector**, lalu **Description** untuk melihat ringkasannya.

![Performa Decision Tree: accuracy 65,86% dan AUC 0,607](../assets/images/bab-13/04-performa-tree.png)

Accuracy **65,86% ± 8,83** dan AUC **0,607**. Ini patokan yang harus dikalahkan.

### Bagian B: Random Forest

**Langkah 10.** Di sisi Training, hapus Decision Tree, lalu tambahkan **Random Forest** dan sambungkan `tra` serta `mod`.

**Langkah 11.** Atur `number of trees = 100`, `criterion = gain ratio`, dan `maximal depth = 10`. Biarkan `guess subset ratio` tercentang dan `voting strategy = confidence vote`. Pada parameter lanjutan, aktifkan `use local random seed` dengan nilai 1992.

![Parameter Random Forest](../assets/images/bab-13/05-parameter-random-forest.png)

**Langkah 12.** Klik **Run**. Pada hasil **Random Forest Model**, pilih salah satu `Tree` di daftar kiri.

![Salah satu dari 100 pohon di dalam Random Forest](../assets/images/bab-13/06-pohon-dalam-forest.png)

Setiap pohon berbeda karena dilatih pada sampel baris dan pilihan atribut yang berbeda.

**Langkah 13.** Periksa performanya.

![Performa Random Forest: accuracy 71,17% dan AUC 0,838](../assets/images/bab-13/07-performa-random-forest.png)

!!! note "Pohon di forest tidak sama persis dengan pohon patokan"
    Decision Tree di Bagian A memakai pruning bawaannya, sedangkan `apply pruning` dan `apply prepruning` pada Random Forest di sini tidak dicentang.

### Bagian C: Gradient Boosted Trees

**Langkah 14.** Ganti learner dengan **Gradient Boosted Trees**.

**Langkah 15.** Atur `number of trees = 50`, `maximal depth = 5`, `learning rate = 0.01`, dan centang `reproducible`. Gunakan juga seed 1992.

![Parameter Gradient Boosted Trees](../assets/images/bab-13/08-parameter-gbt.png)

`learning rate` menentukan seberapa besar koreksi setiap pohon. Nilai kecil berarti belajar pelan-pelan.

**Langkah 16.** Klik **Run**, lalu buka **Description** pada model. Di bagian bawah ada **Variable Importances**.

![Deskripsi model Gradient Boosted Trees beserta Variable Importances](../assets/images/bab-13/09-deskripsi-gbt.png)

`attribute_11` paling berpengaruh (sekitar 37%). Atribut ini juga menjadi akar pada pohon tunggal.

!!! warning "Angka di Description berasal dari data latih"
    AUC 0,996 dan hanya 4 kesalahan di halaman ini dihitung dari data yang dipakai untuk melatih model. Untuk menilai model, pakai angka dari Cross Validation.

**Langkah 17.** Periksa performa Cross Validation.

![Performa GBT: accuracy 78,26% dan AUC 0,876](../assets/images/bab-13/10-performa-gbt.png)

### Bagian D: Bagging

**Langkah 18.** Ganti learner dengan **Bagging**. Atur `sample ratio = 0.9` dan `iterations = 10`.

![Parameter Bagging](../assets/images/bab-13/11-parameter-bagging.png)

**Langkah 19.** Klik dua kali **Bagging**, lalu tambahkan **Decision Tree** dengan parameter yang sama seperti Langkah 5. Sambungkan `tra` ke `tra` dan `mod` ke `mod`.

![Decision Tree di dalam operator Bagging](../assets/images/bab-13/12-isi-bagging.png)

**Langkah 20.** Jalankan proses.

![Performa Bagging: accuracy 64,90% dan AUC 0,614](../assets/images/bab-13/13-performa-bagging.png)

Bagging di sini **tidak** lebih baik daripada pohon tunggal (64,90% lawan 65,86%). Kemungkinan penyebabnya: setiap model memakai 90% baris dan semua atribut, sehingga kesepuluh pohonnya cenderung mirip. Voting dari pohon yang mirip tidak banyak membantu. Dugaan ini belum diuji di bab ini.

### Bagian E: AdaBoost

**Langkah 21.** Ganti learner dengan **AdaBoost** (`iterations = 10`). Isi bagian dalamnya dengan **Decision Tree** yang sama.

**Langkah 22.** Jalankan. Daftar model menampilkan bobot `w` setiap pohon; bobot lebih besar berarti suaranya lebih diperhitungkan.

![Sepuluh model AdaBoost beserta bobotnya](../assets/images/bab-13/14-model-adaboost.png)

![Performa AdaBoost: accuracy 75,43% dan AUC 0,852](../assets/images/bab-13/15-performa-adaboost.png)

## Contoh: memilih model pendeteksi ranjau

```mermaid
flowchart LR
    S["Retrieve Sonar"] --> CV["Cross Validation 10 fold"]
    subgraph T["Training"]
        L["Satu learner"]
    end
    subgraph U["Testing"]
        A["Apply Model"] --> P["Performance"]
    end
    CV --> T
    T -->|"model"| U
    U --> H["accuracy dan AUC"]
```

| Model | Accuracy | AUC | Mine terdeteksi | Rock dikenali |
|---|---|---|---|---|
| Decision Tree | 65,86% ± 8,83 | 0,607 | 84 dari 111 | 53 dari 97 |
| Bagging | 64,90% ± 8,11 | 0,614 | 84 dari 111 | 51 dari 97 |
| Random Forest | 71,17% ± 10,72 | 0,838 | 85 dari 111 | 63 dari 97 |
| AdaBoost | 75,43% ± 6,76 | 0,852 | 92 dari 111 | 65 dari 97 |
| Gradient Boosted Trees | 78,26% ± 10,01 | 0,876 | 92 dari 111 | 71 dari 97 |

Cara membacanya:

- **Gradient Boosted Trees** tertinggi pada accuracy dan AUC di percobaan ini.
- **Random Forest** menaikkan AUC jauh (0,607 ke 0,838), artinya kemampuannya mengurutkan `Mine` di atas `Rock` jauh lebih baik.
- Angka `±` besar karena tiap fold hanya berisi sekitar 21 baris. Selisih beberapa persen antara GBT, AdaBoost, dan Random Forest belum cukup untuk menyimpulkan urutan yang pasti.
- Untuk ranjau, `Mine` yang lolos jauh lebih berbahaya daripada `Rock` yang salah dikira ranjau. Bahkan model terbaik di sini masih meloloskan 19 dari 111 `Mine`, jadi belum layak dipakai sendirian.
- Hasil ini khusus untuk Sonar dengan parameter di atas. Pada data lain urutannya bisa berbeda.

Ada harga yang dibayar: model ensemble lebih lama dilatih dan lebih sulit dijelaskan daripada satu pohon.

## Kesalahan umum

| Gejala atau kesalahan | Penyebab | Cara mengatasi |
|---|---|---|
| **Bagging** atau **AdaBoost** tidak bisa dijalankan | Bagian dalamnya kosong | Klik dua kali operatornya, tambahkan learner, sambungkan `tra` dan `mod` |
| Menilai model dari angka di **Description** | Angka itu dihitung dari data latih | Pakai hasil Cross Validation |
| Hasil berubah setiap dijalankan | Seed tidak diatur | Aktifkan `use local random seed`; pada GBT centang juga `reproducible` |
| Menganggap ensemble pasti lebih baik | Model dasarnya terlalu mirip atau parameternya tidak cocok | Selalu bandingkan dengan satu pohon |
| Accuracy turun padahal AUC naik | Ambang keputusan tidak cocok untuk data baru | Lihat Latihan 3 |

## Latihan

**Latihan 1 (mudah).** Ubah `number of trees` pada Random Forest menjadi 10. Bandingkan accuracy dan AUC dengan 100 pohon.

**Latihan 2 (sedang).** Gunakan **Compare ROCs** untuk menampilkan kurva ROC Decision Tree, Random Forest (100 pohon), dan Gradient Boosted Trees (`learning rate = 0.1`) dalam satu grafik.

**Latihan 3 (menantang).** Ubah `learning rate` GBT di Cross Validation menjadi 0.1. Mengapa AUC naik tetapi accuracy turun?

## Jawaban

??? success "Jawaban Latihan 1"
    Ganti `number of trees` menjadi 10, lalu jalankan ulang.

    ![Performa Random Forest 10 pohon](../assets/images/bab-13/16-latihan-rf10.png)

    | Jumlah pohon | Accuracy | AUC |
    |---|---|---|
    | 10 | 71,17% ± 8,64 | 0,796 |
    | 100 | 71,17% ± 10,72 | 0,838 |

    Accuracy sama, tetapi AUC 100 pohon lebih tinggi. Suara yang lebih banyak membuat nilai confidence lebih halus, sehingga urutan prediksinya lebih baik. Melihat accuracy saja akan menyembunyikan perbedaan ini.

??? success "Jawaban Latihan 2"
    1. Buat proses baru: **Retrieve Sonar** disambungkan ke `exa` milik **Compare ROCs**, lalu `roc` ke `res`.
    2. Atur `number of folds = 10` dan `sampling type = stratified sampling`. Pada parameter lanjutan, isi seed 1992 dan pilih `roc bias = neutral`.
    3. Klik dua kali Compare ROCs, lalu tambahkan ketiga learner. Sambungkan tiap `tra` dan `mod`.

    ![Tiga learner di dalam Compare ROCs](../assets/images/bab-13/19-isi-compare-roc.png)

    ![Kurva ROC tiga model](../assets/images/bab-13/20-compare-roc.png)

    Kurva yang lebih dekat ke pojok kiri atas lebih baik. Urutannya: Gradient Boosted Trees, Random Forest, lalu Decision Tree. Area berwarna di sekitar garis menunjukkan variasi antar fold; area GBT dan Random Forest saling tumpang tindih.

??? success "Jawaban Latihan 3"
    ![Performa GBT dengan learning rate 0,1](../assets/images/bab-13/17-latihan-gbt-lr01.png)

    | `learning rate` | Accuracy | AUC | Mine terdeteksi | Rock dikenali |
    |---|---|---|---|---|
    | 0,01 | 78,26% | 0,876 | 92 dari 111 | 71 dari 97 |
    | 0,1 | 75,43% | 0,928 | 63 dari 111 | 94 dari 97 |

    AUC menilai **urutan** confidence pada semua ambang. Accuracy menilai keputusan pada **satu ambang** saja. Buka **Description** pada model:

    ![Ambang keputusan 0,899 pada model dengan learning rate 0,1](../assets/images/bab-13/18-ambang-gbt-lr01.png)

    `default threshold` naik dari sekitar 0,512 menjadi 0,899. Model ini 100% benar pada data latih. Penjelasan yang paling mungkin: ambang ditentukan dari data latih, sehingga terlalu tinggi untuk data baru, dan banyak `Mine` dengan confidence di bawahnya ditebak `Rock`.

    Model dengan AUC lebih tinggi ini justru meloloskan 48 ranjau. Untuk kasus ranjau, jangan dipakai tanpa mengatur ulang ambangnya, misalnya dengan **Create Threshold** dan **Apply Threshold**. Ambang harus ditentukan dari data latih, bukan data uji. Pengaturan ulang ambang ini belum dijalankan di bab ini.

## Ringkasan

- Ensemble menggabungkan banyak model. **Bagging** melatih secara terpisah, **boosting** melatih secara berurutan.
- **Random Forest** menambahkan pengacakan atribut sehingga pohon-pohonnya lebih beragam.
- Di Sonar, GBT (78,26%), AdaBoost (75,43%), dan Random Forest (71,17%) mengalahkan pohon tunggal (65,86%), sedangkan Bagging tidak.
- Pohon tidak memerlukan normalisasi.
- Periksa accuracy dan AUC sekaligus, serta jenis kesalahan yang dibuat model.

Di [Bab 14](bab-14-svm-neural-network.md), Anda akan mempelajari SVM dan Neural Network, termasuk pengaruh normalisasi pada data Sonar.
