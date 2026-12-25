# Bab 20: Deployment dan Dokumentasi

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Tampilan dan angka hasil bisa berbeda pada versi lain.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. menyimpan model beserta preprocessing-nya dengan **Store**;
2. memanggil model dengan **Retrieve** dan menskor data baru dengan **Apply Model**;
3. mengekspor hasil prediksi ke file CSV;
4. mencatat asal-usul model;
5. melakukan pemantauan sederhana terhadap data baru.

## Konsep

| Istilah | Arti |
|---|---|
| **Deployment** | Memakai model yang sudah jadi untuk data baru |
| **Skoring** | Memberi prediksi pada data yang belum punya label |
| **Store / Retrieve** | Menyimpan objek ke repository, lalu memanggilnya lagi |
| **Anotasi** | Catatan yang menempel pada objek |
| **Drift** | Data baru mulai berbeda dari data latih |

Proses deployment sebaiknya dipisah menjadi dua. **Proses latih** jarang dijalankan. **Proses skoring** dijalankan setiap ada data baru, dan tidak melatih apa pun.

```mermaid
flowchart LR
    subgraph L["Proses latih"]
        A["Titanic Training"] --> B["Cross Validation"] --> C["Annotate"] --> D["Store"]
    end
    subgraph S["Proses skoring"]
        E["Retrieve model"] --> G["Apply Model"]
        F["Titanic Unlabeled"] --> G
        G --> H["Store dan Write CSV"]
    end
    D -.-> E
```

## Persiapan

- **Dataset:** `//Samples/data/Titanic Training` (916 baris, label `Survived`) dan `//Samples/data/Titanic Unlabeled` (392 baris, tanpa label). Keduanya punya 6 atribut yang sama: `Age`, `Passenger Class`, `Sex`, `No of Siblings or Spouses on Board`, `No of Parents or Children on Board`, `Passenger Fare`.
- **Extension:** tidak perlu memasang tambahan.
- **Bab prasyarat:** [Bab 9](bab-09-evaluasi-model.md) untuk Cross Validation dan [Bab 16](bab-16-optimasi-validasi.md) untuk **Group Models**.

Data latih saat ini tidak punya nilai kosong. **Replace Missing Values** tetap dipasang supaya model yang disimpan bisa mengisi `Age` atau `Passenger Fare` yang kosong pada data baru.

## Langkah detail

### Bagian A: melatih dan menyimpan model

**Langkah 1.** Susun proses berikut:

- **Retrieve** `Titanic Training` port `out` ke **Cross Validation** port `exa`;
- **Cross Validation** port `mod` ke **Annotate** port `inp`;
- **Annotate** port `out` ke **Store** port `inp`;
- **Store** port `thr` dan **Cross Validation** port `per` ke `res`.

![Proses latih: Cross Validation, Annotate, Store](../assets/images/bab-20/01-proses-latih.png)

**Langkah 2.** Pada **Cross Validation**, atur `number of folds = 10`, `sampling type = stratified sampling`, dan `local random seed = 1992`.

**Langkah 3.** Klik dua kali **Cross Validation**. Di bagian **Training**, pasang:

- **Replace Missing Values** (`attribute filter type = subset`, `Age` dan `Passenger Fare`, `default = average`);
- **Logistic Regression**;
- **Group Models**: port `pre` dari Replace Missing Values masuk lebih dulu, lalu `mod` dari Logistic Regression.

Di bagian **Testing**, pasang **Apply Model** dan **Performance (Binominal Classification)** dengan `accuracy` dan `AUC`.

![Isi Cross Validation](../assets/images/bab-20/02-di-dalam-cross-validation.png)

**Langkah 4.** Pada **Annotate**, tambahkan anotasi `Comment` berisi algoritma, data latih, dan seed.

**Langkah 5.** Pada **Store**, isi `repository entry = //Local Repository/data/bab-20-model-titanic`.

**Langkah 6.** Simpan proses sebagai `bab-20-latih-model`, lalu jalankan. Hasil Cross Validation: accuracy **79,37% ± 4,04** dan AUC **0,837 ± 0,043**.

![Confusion matrix hasil Cross Validation](../assets/images/bab-20/03-performa-model.png)

**Langkah 7.** Buka tab **GroupedModel** dan pilih **Logistic Regression Model**. Di dalam satu objek ada dua model: `ValueReplenishment` (pengisi nilai kosong) dan Logistic Regression.

![Model gabungan dan koefisiennya](../assets/images/bab-20/04-model-gabungan.png)

Kelas positif di sini `No` (tertulis di hasil AUC). Jadi koefisien positif, misalnya `Sex.Male = 2,701`, mendorong prediksi ke arah **tidak selamat**.

**Langkah 8.** Buka **Local Repository → data**. Model sudah tersimpan.

![Model tersimpan di repository](../assets/images/bab-20/05-model-tersimpan.png)

### Bagian B: memeriksa catatan model

**Langkah 9.** Buat proses baru: **Retrieve** model port `out` ke **Annotations to Data** (port masukan `object`), lalu keluaran `annotations` ke `res`. Simpan sebagai `bab-20-catatan` dan jalankan.

![Anotasi model](../assets/images/bab-20/06-catatan-model.png)

`Comment` adalah catatan Anda. `Source` menunjukkan lokasi objek.

### Bagian C: menskor data baru

**Langkah 10.** Buat proses baru:

- **Retrieve** model ke **Apply Model** port `mod`;
- **Retrieve** `Titanic Unlabeled` ke **Apply Model** port `unl`;
- **Apply Model** port `lab` ke **Store** (`//Local Repository/data/bab-20-prediksi`);
- **Store** port `thr` ke **Write CSV**;
- **Write CSV** port `thr` ke `res`.

**Langkah 11.** Pada **Write CSV**, pilih `csv file` di folder Anda sendiri, misalnya `prediksi-titanic.csv`, dan isi `column separator = ,`. Simpan proses sebagai `bab-20-skoring`.

![Proses skoring](../assets/images/bab-20/07-proses-skoring.png)

**Langkah 12.** Jalankan. Setiap baris mendapat `prediction(Survived)`, `confidence(Yes)`, dan `confidence(No)`.

![Hasil prediksi 392 penumpang](../assets/images/bab-20/08-hasil-prediksi.png)

**Langkah 13.** Buka tab **Statistics**: 113 diprediksi `Yes` dan 279 `No`.

![Statistik hasil prediksi](../assets/images/bab-20/09-statistik-prediksi.png)

!!! note "Ambang keputusan tidak selalu 0,5"
    Baris pertama punya `confidence(Yes) = 0,604` tetapi diprediksi `No`. Pada hasil ini, `confidence(Yes)` tertinggi di antara prediksi `No` adalah 0,621, dan yang terendah di antara prediksi `Yes` adalah 0,628. Logistic Regression di AI Studio menentukan ambang sendiri. Ada 27 penumpang dengan `confidence(Yes)` di atas 0,5 yang tetap diprediksi `No`.

## Contoh: pemantauan dan catatan model

Titanic Unlabeled tidak punya label, jadi accuracy tidak bisa dihitung. Yang bisa dipantau adalah apakah data baru masih mirip data latih.

| Ukuran | Data latih (916) | Data baru (392) |
|---|---|---|
| Rata-rata `Age` | 29,93 | 29,68 |
| Rata-rata `Passenger Fare` | 33,56 | 32,67 |
| Proporsi perempuan | 35,2% | 36,7% |
| Proporsi kelas tiga | 53,6% | 55,4% |
| Proporsi diprediksi `Yes` | 28,6% | 28,8% |

Cara membacanya:

- Selisihnya kecil, jadi belum ada tanda drift.
- Proporsi `Yes` hasil prediksi dibandingkan dengan **hasil prediksi** pada Cross Validation (262 dari 916), bukan dengan proporsi sebenarnya (349 dari 916, atau 38,1%). Model ini memang cenderung melewatkan sebagian penumpang yang selamat (recall `Yes` 60,46%).
- Jika kelak label sebenarnya tersedia, hitung ulang accuracy dan AUC lalu bandingkan dengan angka saat latih.

Catatan model sebaiknya ditulis bersama proyek, misalnya seperti ini:

| Butir | Isi |
|---|---|
| Nama | `bab-20-model-titanic` |
| Tujuan | Memperkirakan keselamatan penumpang Titanic (untuk belajar) |
| Algoritma | Logistic Regression dengan pengisian rata-rata |
| Data latih | `Titanic Training`, 916 baris, 6 atribut |
| Evaluasi | 10 fold, seed 1992: accuracy 79,37%, AUC 0,837 |
| Keterbatasan | Recall `Yes` 60,46%; hanya berlaku untuk data serupa |
| Latih ulang bila | Data baru jauh berbeda atau skor turun |
| Versi aplikasi | AI Studio Educational 2609 |

## Kesalahan umum

| Gejala | Penyebab | Cara mengatasi |
|---|---|---|
| `Attributes do not match` | Kolom data baru tidak sama dengan data latih | Samakan nama dan jumlah atribut |
| Data baru gagal karena nilai kosong | Model disimpan tanpa preprocessing | Gabungkan dengan **Group Models** sebelum **Store** |
| Model lama tertimpa | Nama di **Store** sama | Beri versi pada nama, misalnya `-v2` |
| **Retrieve** gagal | Proses latih belum pernah dijalankan | Jalankan proses latih dulu |
| `No` padahal `confidence(Yes)` di atas 0,5 | Ambang model bukan 0,5 | Baca kolom `prediction`, jangan menebak dari confidence |

## Latihan

**Latihan 1 (mudah).** Dari 392 penumpang, berapa persen yang diprediksi selamat?

**Latihan 2 (sedang).** Bandingkan rata-rata `No of Siblings or Spouses on Board` pada data latih dan data baru. Apakah cukup untuk menyimpulkan ada drift?

**Latihan 3 (menantang).** Pasang **Select Attributes** (`exclude attributes`, `Sex`) di antara `Titanic Unlabeled` dan **Apply Model**. Apa yang terjadi, dan mengapa itu baik?

## Jawaban

??? success "Jawaban Latihan 1"
    113 dari 392, yaitu **28,8%**. Angkanya terlihat di tab **Statistics** pada `prediction(Survived)`.

??? success "Jawaban Latihan 2"
    Data latih **0,514**, data baru **0,464**. Selisih 0,05 pada atribut yang bernilai 0 sampai 8 tergolong kecil, dan atribut lain juga mirip. Belum cukup untuk menyebut drift. Ulangi perbandingan setiap ada kiriman data baru dan lihat arahnya.

??? success "Jawaban Latihan 3"
    ![Proses uji tanpa kolom Sex](../assets/images/bab-20/10-latihan-tanpa-sex.png)

    Proses berhenti dengan pesan **Attributes do not match**: *"The input ExampleSet does not match the training ExampleSet. Missing Attribute: 'Sex'."*

    Ini baik: lebih aman berhenti daripada menghasilkan prediksi yang salah tanpa disadari. Nilai kosong di dalam kolom bisa diisi oleh model, tetapi kolom yang hilang harus diperbaiki di sumber datanya.

## Ringkasan

- Pisahkan proses latih dan proses skoring.
- Simpan preprocessing dan model sebagai satu objek dengan **Group Models** dan **Store**.
- **Retrieve** dan **Apply Model** menskor data baru; **Write CSV** mengekspor hasilnya.
- Catat asal-usul model dan keterbatasannya.
- Tanpa label baru, pantau kemiripan data dan proporsi prediksi.

Berikutnya adalah Bagian 5: proyek akhir.
