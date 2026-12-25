# Bab 8: Klasifikasi

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Nama operator, parameter, dan angka hasil bisa berbeda pada versi lain.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. membagi data menjadi data latih dan data uji dengan **Split Data**;
2. membuat model dengan **Decision Tree**, **k-NN**, **Naive Bayes**, dan **Logistic Regression**;
3. menerapkan model pada data baru dengan **Apply Model**;
4. mengukur hasilnya dengan **Performance (Classification)**;
5. mengenali atribut yang menyebabkan **data leakage**.

## Konsep

### Apa itu klasifikasi?

**Klasifikasi** memprediksi kategori. Model belajar dari contoh yang jawabannya sudah diketahui, lalu menebak jawaban untuk contoh lain. Di bab ini kategorinya adalah penumpang Titanic selamat (`Yes`) atau tidak (`No`).

```mermaid
flowchart LR
    D["Data berlabel"] --> S["Split Data"]
    S -->|"70% latih"| M["Algoritma: membuat model"]
    S -->|"30% uji"| A["Apply Model"]
    M --> A
    A --> P["Performance"]
```

### Istilah

| Istilah | Arti |
|---|---|
| **Label** | Atribut yang ingin diprediksi |
| **Data latih** | Data untuk membuat model |
| **Data uji** | Data yang tidak dilihat saat membuat model, untuk menilainya |
| **Confidence** | Tingkat keyakinan model terhadap tiap kategori |
| **Accuracy** | Persentase tebakan yang benar |
| **Data leakage** | Model mendapat informasi yang tidak akan tersedia saat dipakai sungguhan |

### Empat algoritma

| Algoritma | Cara kerja singkat |
|---|---|
| **Decision Tree** | Serangkaian pertanyaan bercabang, seperti "perempuan atau laki-laki?" |
| **k-NN** | Melihat `k` penumpang yang paling mirip, lalu mengikuti suara mereka |
| **Naive Bayes** | Menghitung peluang tiap kategori, dengan anggapan atribut saling bebas |
| **Logistic Regression** | Memberi bobot pada tiap atribut, lalu mengubah jumlahnya menjadi peluang |

## Persiapan

- **Dataset:** `//Samples/data/Titanic` (1.309 baris).
- **Extension:** tidak perlu memasang tambahan. **Logistic Regression** yang dipakai adalah operator H2O bawaan.
- **Bab prasyarat:** [Bab 5](bab-05-pembersihan-data.md) untuk nilai kosong dan [Bab 6](bab-06-transformasi-data.md) untuk **Normalize**.

### Preprocessing yang diperlukan

**Berlaku untuk keempat algoritma:**

| Langkah | Operator dan nilai | Alasan |
|---|---|---|
| Pilih atribut | **Select Attributes**: `include attributes`, subset berisi 8 atribut di bawah | Atribut lain tidak berguna atau membocorkan jawaban |
| Tentukan label | **Set Role**: `Survived` = `label` | Model perlu tahu yang diprediksi |
| Bagi data | **Split Data**: `0.7` dan `0.3`, `stratified sampling` | Menilai model pada data yang belum dilihat |
| Isi nilai kosong | **Replace Missing Values**: `Age`, `Passenger Fare`, `Port of Embarkation`; `average` | `Age` punya 263 nilai kosong. Untuk atribut kategori, `average` mengisi nilai tersering |

Delapan atribut yang dipakai: `Passenger Class`, `Sex`, `Age`, `No of Siblings or Spouses on Board`, `No of Parents or Children on Board`, `Passenger Fare`, `Port of Embarkation`, `Survived`.

Atribut yang dibuang:

| Atribut | Alasan |
|---|---|
| `Name`, `Ticket Number` | Hampir unik untuk tiap orang |
| `Cabin` | 1.014 nilai kosong |
| `Life Boat` | **Data leakage**: nomor sekoci baru diketahui setelah kejadian. Lihat Latihan 3 |

**Khusus tiap algoritma:**

| Algoritma | Normalisasi | Alasan |
|---|---|---|
| Decision Tree | Tidak perlu | Membandingkan satu atribut terhadap satu batas, sehingga skala tidak berpengaruh |
| k-NN | **Perlu**: **Normalize**, `Z-transformation` | Jarak didominasi atribut berskala besar, misalnya `Passenger Fare` |
| Naive Bayes | Tidak perlu | Peluang dihitung per atribut |
| Logistic Regression | Tidak perlu ditambahkan | Operatornya punya parameter `standardize` sendiri |

!!! warning "Pelajari hanya dari data latih"
    Rata-rata untuk mengisi nilai kosong dan angka untuk normalisasi dihitung **setelah** **Split Data**, hanya dari bagian latih. Hasilnya diterapkan ke data uji lewat port `pre` (preprocessing model) dan **Apply Model**.

## Langkah detail

### Bagian A: Decision Tree

**Langkah 1.** Buat proses baru, lalu tarik **Titanic** dari `//Samples/data/` ke kanvas.

**Langkah 2.** Tambahkan **Select Attributes**: `type` = `include attributes`, `attribute filter type` = `a subset`, lalu pilih delapan atribut di atas.

**Langkah 3.** Tambahkan **Set Role**: atribut `Survived`, peran `label`.

**Langkah 4.** Tambahkan **Split Data** (kategori **Blending**). Atur `sampling type` = `stratified sampling`. Klik **Show advanced parameters**, centang `use local random seed`, lalu isi `1992`.

![Proses Decision Tree dan parameter Split Data](../assets/images/bab-08/01-proses-decision-tree.png)

**Langkah 5.** Klik tombol pada `partitions`, isi dua rasio `0.7` dan `0.3`, lalu klik **OK**.

![Rasio pembagian 0.7 dan 0.3](../assets/images/bab-08/02-rasio-split.png)

`stratified sampling` menjaga perbandingan `Yes` dan `No` tetap sama di kedua bagian. `random seed` membuat pembagiannya bisa diulang.

!!! tip "Dua operator Split Data"
    Versi yang tertulis **(Deprecated)** juga masih ada. Pakai yang dari kategori **Blending**.

**Langkah 6.** Sambungkan keluaran `par` **pertama** ke **Replace Missing Values**. Atur `attribute filter type` = `subset`, pilih `Age`, `Passenger Fare`, dan `Port of Embarkation`, lalu `default` = `average`.

![Parameter Replace Missing Values](../assets/images/bab-08/03-parameter-replace-missing.png)

**Langkah 7.** Sambungkan keluaran `exa` ke port `tra` **Decision Tree**. Biarkan parameternya pada nilai bawaan.

![Parameter Decision Tree](../assets/images/bab-08/04-parameter-decision-tree.png)

**Langkah 8.** Tambahkan **Apply Model**. Sambungkan `pre` dari **Replace Missing Values** ke `mod`, dan keluaran `par` **kedua** ke `unl`.

**Langkah 9.** Tambahkan **Apply Model (2)**. Sambungkan `mod` dari **Decision Tree** ke `mod`, dan `lab` dari **Apply Model** ke `unl`.

**Langkah 10.** Tambahkan **Performance (Classification)**. Sambungkan `lab` ke `lab`, dan pastikan `accuracy` tercentang.

**Langkah 11.** Sambungkan ke `res`: port `per` dari **Performance**, port `mod` dari **Apply Model (2)**, dan port `exa` dari **Performance**.

**Langkah 12.** Simpan proses dengan nama `bab-08-tree`, lalu klik **Run**.

### Membaca hasil

Tab **ExampleSet** berisi 393 baris data uji dengan tambahan kolom `prediction(Survived)` dan dua kolom `confidence`.

![Tabel prediksi dengan confidence](../assets/images/bab-08/05-hasil-prediksi.png)

Tab **PerformanceVector** menampilkan *confusion matrix*.

![Akurasi Decision Tree 79,90 persen](../assets/images/bab-08/06-performa-decision-tree.png)

| | Sebenarnya `Yes` | Sebenarnya `No` |
|---|---|---|
| Diprediksi `Yes` | 104 | 33 |
| Diprediksi `No` | 46 | 210 |

Akurasinya $(104 + 210) / 393 = 79{,}90\%$.

!!! note "Selalu bandingkan dengan tebakan paling sederhana"
    Di data uji ada 243 `No` dari 393. Menebak semua orang tidak selamat sudah benar 61,8%. Model harus jauh di atas angka itu agar berguna.

Precision dan recall dibahas di Bab 9.

Tab **Tree** menggambarkan pohonnya.

![Sebagian gambar pohon keputusan](../assets/images/bab-08/07-pohon-keputusan.png)

Pohon yang besar lebih mudah dibaca lewat tombol **Description**.

![Deskripsi teks pohon keputusan](../assets/images/bab-08/08-deskripsi-pohon.png)

### Bagian B: k-NN

**Langkah 13.** Buat salinan proses dengan nama `bab-08-knn`. Ganti **Decision Tree** dengan **k-NN** (`k` = `5`).

**Langkah 14.** Sisipkan **Normalize** (`Z-transformation`, `attribute filter type` = `all`) antara **Replace Missing Values** dan **k-NN**.

**Langkah 15.** Tambahkan satu **Apply Model** untuk normalisasi. Urutan pada data uji: isi nilai kosong, normalisasi, lalu model.

![Proses k-NN dengan tiga Apply Model](../assets/images/bab-08/09-proses-knn.png)

**Langkah 16.** Klik **Run**.

![Akurasi k-NN 77,10 persen](../assets/images/bab-08/10-performa-knn.png)

### Bagian C: Naive Bayes

**Langkah 17.** Buat salinan proses Bagian A, ganti **Decision Tree** dengan **Naive Bayes**, lalu klik **Run**.

![Akurasi Naive Bayes 76,59 persen](../assets/images/bab-08/11-performa-naive-bayes.png)

### Bagian D: Logistic Regression

**Langkah 18.** Buat salinan proses Bagian A, ganti **Decision Tree** dengan **Logistic Regression**. Pilih yang tanpa keterangan `(SVM)` atau `(Evolutionary)`. Klik **Run**.

![Akurasi Logistic Regression 78,37 persen](../assets/images/bab-08/12-performa-logistic-regression.png)

!!! note "Batas keputusan tidak selalu 0,5"
    Operator ini secara bawaan memakai ambang yang memaksimalkan F-measure. Karena itu ada baris dengan `confidence(Yes)` di atas 0,5 (misalnya 0,557) yang tetap diprediksi `No`.

## Contoh: Siapa yang diprediksi selamat?

Kasus: kita ingin memahami alasan di balik prediksi Decision Tree, bukan hanya angkanya.

```mermaid
flowchart TD
    A{"Sex?"} -->|"Female"| B{"Saudara/pasangan lebih dari 3?"}
    A -->|"Male"| C["Cabang lain: tarif, umur, keluarga"]
    B -->|"Ya"| D["No"]
    B -->|"Tidak"| E{"Passenger Class?"}
    E --> F["First, Second, Third: diperiksa lebih lanjut"]
```

Dua baris pada data uji:

| Penumpang | Jalur di pohon | Prediksi | Confidence |
|---|---|---|---|
| Perempuan, 63 tahun, kelas satu | `Female`, saudara ≤ 3,5, `First`, orang tua/anak ≤ 1,5 | `Yes` | 0,978 |
| Laki-laki, 39 tahun, kelas satu | cabang `Male` | `No` | 0,829 |

**Cara membacanya:** daun untuk baris pertama berisi `{Yes=88, No=2}` dari data latih, dan $88/90 = 0{,}978$. Jadi `confidence` pohon adalah porsi data latih di daun tersebut. Daun `{Yes=61, No=54}` pada perempuan kelas tiga hampir seimbang, sehingga prediksinya jauh kurang meyakinkan.

### Perbandingan keempat model

| Algoritma | Akurasi | `Yes` yang ditemukan (dari 150) | `No` yang ditemukan (dari 243) |
|---|---|---|---|
| Decision Tree | 79,90% | 104 | 210 |
| Logistic Regression | 78,37% | 78 | 230 |
| k-NN (`k` = 5) | 77,10% | 99 | 204 |
| Naive Bayes | 76,59% | 84 | 217 |

Selisih akurasinya kecil, dan hanya berasal dari **satu** pembagian data. Ini belum cukup untuk menyatakan satu algoritma terbaik. Bab 9 memakai Cross Validation untuk perbandingan yang lebih adil.

## Kesalahan umum

| Masalah | Penyebab | Cara mengatasi |
|---|---|---|
| Algoritma menolak data tanpa label | **Set Role** belum dipasang | Jadikan `Survived` sebagai `label` |
| Akurasi terlalu tinggi | Ada atribut yang membocorkan jawaban | Periksa atribut yang baru diketahui setelah kejadian |
| Hasil berubah tiap dijalankan | Random seed tidak dikunci | Aktifkan `use local random seed` |
| Performa k-NN buruk | Skala atribut tidak disamakan | Pasang **Normalize** |
| Data uji masih punya nilai kosong | Preprocessing model tidak diterapkan | Sambungkan `pre` ke **Apply Model** |

## Latihan

### Latihan 1 (mudah): Mengubah pembagian data

Ubah rasio Decision Tree menjadi `0.8` dan `0.2`. Berapa jumlah data uji dan akurasinya?

### Latihan 2 (sedang): Memilih k

Jalankan k-NN dengan `k` = `1` dan `k` = `15`. Bandingkan dengan `k` = `5`.

### Latihan 3 (menantang): Data leakage

Masukkan `Life Boat` ke dalam atribut **Logistic Regression**. Apa yang terjadi pada akurasi, dan bolehkah model itu dipakai?

## Jawaban

??? success "Jawaban Latihan 1"
    **Langkah:** ubah `partitions` pada **Split Data**, lalu **Run**.

    ![Akurasi Decision Tree dengan pembagian 80 dan 20](../assets/images/bab-08/13-latihan-performa-split-80.png)

    **Hasil:** 262 data uji, akurasi **77,48%**. Lebih banyak data latih tidak membuat angkanya naik di sini, karena data ujinya juga berbeda. Satu pembagian saja mudah dipengaruhi keberuntungan.

??? success "Jawaban Latihan 2"
    ![Akurasi k-NN dengan k sama dengan 1](../assets/images/bab-08/14-latihan-performa-knn1.png)

    ![Akurasi k-NN dengan k sama dengan 15](../assets/images/bab-08/15-latihan-performa-knn15.png)

    | `k` | Akurasi |
    |---|---|
    | 1 | 71,25% |
    | 5 | 77,10% |
    | 15 | 80,66% |

    `k` = 1 hanya mengikuti satu tetangga, sehingga peka terhadap data yang menyimpang. Jangan memilih `k` hanya dari data uji, karena itu juga bentuk "mengintip". Cara yang benar dibahas di Bab 9 dan 16.

??? success "Jawaban Latihan 3"
    **Langkah:**

    1. Tambahkan `Life Boat` pada subset **Select Attributes**.
    2. Sebelum **Split Data**, tambahkan **Replace Missing Values** kedua: `attribute filter type` = `single`, `attribute` = `Life Boat`, `default` = `value`, `replenishment value` = `Tidak ada`. Nilai tetap seperti ini tidak dipelajari dari data, jadi boleh diisi sebelum pembagian.
    3. Gunakan **Logistic Regression**.

    ![Proses dengan atribut Life Boat](../assets/images/bab-08/16-latihan-proses-lifeboat.png)

    ![Akurasi melonjak menjadi 97,71 persen](../assets/images/bab-08/17-latihan-performa-lifeboat.png)

    **Hasil:** akurasi melonjak dari 78,37% menjadi **97,71%**. Model ini **tidak boleh dipakai**: penumpang yang tercatat di sekoci hampir pasti selamat, sedangkan informasi itu belum ada ketika kita ingin memprediksi.

    !!! note "Bagaimana dengan Decision Tree?"
        Saat dicoba, Decision Tree bawaan (`gain ratio`) hanya memakai `Life Boat` pada satu cabang kecil dan akurasinya 79,39%. Leakage tidak selalu terlihat dari lonjakan angka, jadi periksa juga asal setiap atribut.

## Ringkasan

- Pisahkan data latih dan data uji sebelum mempelajari apa pun dari data.
- **Apply Model** dipakai untuk preprocessing maupun prediksi.
- k-NN memerlukan normalisasi, Decision Tree dan Naive Bayes tidak.
- Bandingkan akurasi dengan tebakan paling sederhana.
- Buang atribut yang tidak akan tersedia saat model dipakai.

Di [Bab 9](bab-09-evaluasi-model.md), Anda akan mengevaluasi model dengan precision, recall, AUC, dan Cross Validation.
