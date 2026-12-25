# Bab 6: Transformasi Data

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Nama operator dan parameter bisa berbeda pada versi lain.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. menyaring baris dengan **Filter Examples** dan memilih kolom dengan **Select Attributes**;
2. membuat atribut baru dengan **Generate Attributes**;
3. mengelompokkan angka menjadi kategori dengan **Discretize**;
4. menyamakan skala dengan **Normalize**;
5. mengubah kategori menjadi angka dengan **Nominal to Numerical**.

## Konsep

### Apa itu transformasi data?

**Transformasi data** mengubah bentuk data agar lebih berguna bagi analisis atau algoritma. Pembersihan di [Bab 5](bab-05-pembersihan-data.md) memperbaiki nilai yang bermasalah, sedangkan transformasi mengubah susunan dan representasinya.

```mermaid
flowchart LR
    A["Filter Examples: pilih baris"] --> B["Select Attributes: pilih kolom"]
    B --> C["Generate Attributes: kolom baru"]
    C --> D["Discretize: angka ke kategori"]
    D --> E["Normalize: samakan skala"]
    E --> F["Nominal to Numerical: kategori ke angka"]
```

### Istilah

| Istilah | Arti |
|---|---|
| **Atribut turunan** | Atribut baru yang dihitung dari atribut lain |
| **Diskretisasi** | Mengubah angka menjadi beberapa kelompok |
| **Normalisasi** | Mengubah skala angka tanpa mengubah urutannya |
| **Dummy coding** | Satu kolom 0/1 untuk setiap nilai kategori |

### Dua cara normalisasi

| Metode | Rumus | Hasil |
|---|---|---|
| **Range transformation** | $\dfrac{x - min}{max - min}$ | Nilai antara 0 dan 1 |
| **Z-transformation** | $\dfrac{x - rata\text{-}rata}{simpangan\ baku}$ | Rata-rata 0, simpangan baku 1 |

## Persiapan

- **Dataset:** `//Samples/data/Titanic`.
- **Extension:** tidak ada.
- **Bab prasyarat:** [Bab 3](bab-03-mengelola-data.md) untuk tipe data, dan [Bab 5](bab-05-pembersihan-data.md) untuk nilai kosong.

## Langkah detail

Semua operator disusun dalam satu proses berurutan.

**Langkah 1.** Buat proses baru, lalu tarik **Titanic** dari `//Samples/data/` ke kanvas.

**Langkah 2.** Cari dan tarik operator berikut secara berurutan, lalu sambungkan keluaran setiap operator ke masukan operator berikutnya:

1. **Filter Examples**
2. **Select Attributes**
3. **Generate Attributes**
4. **Discretize by User Specification**
5. **Normalize**
6. **Nominal to Numerical**

![Tujuh operator tersambung berurutan dari Retrieve Titanic sampai Nominal to Numerical](../assets/images/bab-06/01-proses-transformasi.png)

Sebagian besar port bernama `exa`. Pada **Generate Attributes**, port datanya bernama `tab`. Di screenshot, **Discretize by User Specification** tampil dengan nama pendek **Discretize**.

### Bagian A: Memilih baris dan kolom

**Langkah 3.** Pilih **Filter Examples**, lalu klik **Add Filters...**.

**Langkah 4.** Buat tiga syarat dengan **Add Entry**, pilih **Match all**, lalu klik **OK**.

| Atribut | Perbandingan |
|---|---|
| `Age` | `is not missing` |
| `Passenger Fare` | `is not missing` |
| `Port of Embarkation` | `is not missing` |

![Tiga syarat filter is not missing](../assets/images/bab-06/02-dialog-filter.png)

**Match all** berarti baris dipertahankan hanya jika memenuhi semua syarat. **Match any** cukup salah satu.

**Langkah 5.** Pilih **Select Attributes**. Atur `type` = `exclude attributes` dan `attribute filter type` = `a subset`, lalu pilih `Cabin`, `Life Boat`, `Name`, dan `Ticket Number`.

![Select Attributes dengan type exclude attributes](../assets/images/bab-06/03-parameter-select-attributes.png)

Dengan `exclude attributes`, atribut yang dipilih justru **dibuang**.

### Bagian B: Membuat atribut jumlah anggota keluarga

**Langkah 6.** Pilih **Generate Attributes**, lalu klik **Edit List** pada `function descriptions`.

**Langkah 7.** Isi satu baris, lalu klik **Apply**.

| column name | function expressions |
|---|---|
| `Family Size` | `[No of Siblings or Spouses on Board]+[No of Parents or Children on Board]+1` |

![Rumus Family Size](../assets/images/bab-06/04-rumus-family-size.png)

Nama atribut yang mengandung spasi ditulis di dalam kurung siku. Angka `+1` menghitung penumpang itu sendiri.

### Bagian C: Mengelompokkan umur

**Langkah 8.** Pilih **Discretize**. Atur `attribute filter type` = `single` dan `attribute` = `Age`.

![Parameter Discretize pada atribut Age](../assets/images/bab-06/05-parameter-discretize.png)

**Langkah 9.** Klik **Edit List** pada `classes`, isi tiga baris, lalu klik **Apply**.

| class names | upper limit | Artinya |
|---|---|---|
| `Anak` | `12.0` | sampai 12 tahun |
| `Dewasa` | `59.0` | di atas 12 sampai 59 tahun |
| `Lansia` | `Infinity` | di atas 59 tahun |

![Daftar kelas umur Anak, Dewasa, dan Lansia](../assets/images/bab-06/06-daftar-kelas-umur.png)

Batas kelompok ini dipilih untuk latihan. Sesuaikan dengan kebutuhan analisis Anda.

### Bagian D: Menyamakan skala dan mengubah kategori

**Langkah 10.** Pilih **Normalize**. Atur `attribute filter type` = `subset`, lalu pilih `Passenger Fare` dan `Family Size`.

**Langkah 11.** Klik **Show advanced parameters**, lalu atur `method` = `range transformation`, `min` = `0.0`, dan `max` = `1.0`.

![Parameter Normalize dengan method range transformation](../assets/images/bab-06/07-parameter-normalize.png)

**Langkah 12.** Pilih **Nominal to Numerical**. Atur `attribute filter type` = `subset`, pilih `Sex` dan `Port of Embarkation`, lalu pastikan `coding type` = `dummy coding`.

![Parameter Nominal to Numerical dengan dummy coding](../assets/images/bab-06/08-parameter-nominal-to-numerical.png)

**Langkah 13.** Sambungkan keluaran terakhir ke `res`, simpan proses dengan nama `bab-06-transformasi`, lalu klik **Run**.

![Data hasil transformasi](../assets/images/bab-06/09-hasil-transformasi-data.png)

**Langkah 14.** Klik **Statistics** untuk memeriksa hasilnya.

![Statistik data hasil transformasi](../assets/images/bab-06/10-hasil-transformasi-statistik.png)

| Yang diperiksa | Hasil |
|---|---|
| Jumlah baris | 1.043, dari 1.309 |
| Jumlah atribut | 12 |
| `Passenger Fare` | 0 sampai 1 |
| `Family Size` | 0 sampai 1 |
| `Age` | Dewasa 911, Anak 94, Lansia 38 |
| `Sex` | menjadi `Sex = Female` dan `Sex = Male` |
| `Port of Embarkation` | menjadi tiga kolom |

!!! warning "Membuang baris ada harganya"
    Filter di bab ini membuang 266 baris, sekitar 20% data. Alternatifnya adalah mengisi nilai kosong seperti di Bab 5.

!!! note "Membaca angka setelah normalisasi"
    `Family Size` 0,3 berarti 4 orang, karena rentang aslinya 1 sampai 11: $(4-1)/(11-1) = 0{,}3$. Jika angka aslinya masih ingin dibaca, simpan salinannya sebelum **Normalize**.

!!! note "Normalisasi dan data leakage"
    Nilai minimum, maksimum, rata-rata, dan simpangan baku dipelajari dari data. Saat membuat model, hitung hanya dari data latih. Caranya dibahas di Bab 9 dan 16.

## Contoh: Apakah bepergian sendiri berkaitan dengan keselamatan?

Kasus: kita ingin tahu apakah penumpang yang sendirian lebih sering selamat atau tidak.

```mermaid
flowchart LR
    A["Retrieve Titanic"] --> B["Generate Attributes: Family Size dan Status"]
    B --> C["Aggregate: hitung per Status dan Survived"]
```

Atribut `Status` dibuat dengan rumus pada Latihan 2. Lalu **Aggregate** menghitung (`count`) atribut `Name`, dikelompokkan menurut `Status` dan `Survived`. **Aggregate** dibahas lengkap di Bab 7.

![Hasil agregasi empat baris menurut Survived dan Status](../assets/images/bab-06/14-contoh-hasil-agregasi.png)

| Status | Selamat | Tidak selamat | Jumlah | Persentase selamat |
|---|---|---|---|---|
| Sendiri | 239 | 551 | 790 | 30,3% |
| Bersama Keluarga | 261 | 258 | 519 | 50,3% |

**Cara membacanya:** penumpang yang bersama keluarga lebih banyak selamat secara persentase. Ini belum berarti keluarga **menyebabkan** selamat. Jenis kelamin, umur, atau kelas penumpang bisa ikut berperan, dan belum diperiksa di sini.

## Kesalahan umum

| Masalah | Penyebab | Cara mengatasi |
|---|---|---|
| Filter menghasilkan data kosong | Syarat yang saling meniadakan digabung dengan **Match all** | Periksa syaratnya atau pilih **Match any** |
| Atribut yang diinginkan justru hilang | `type` terpilih `exclude attributes` | Ganti ke `include attributes` |
| Rumus **Generate Attributes** error | Nama atribut berspasi tidak diberi kurung siku | Tulis `[Nama Atribut]` |
| Parameter `method` tidak terlihat | Termasuk parameter lanjutan | Klik **Show advanced parameters** |
| `Age` tidak bisa dinormalisasi | Sudah menjadi kategori oleh **Discretize** | Normalisasi sebelum diskretisasi, atau salin atributnya |

## Latihan

### Latihan 1 (mudah): Menyaring penumpang

Berapa penumpang **perempuan** di **kelas tiga**?

### Latihan 2 (sedang): Atribut keluarga

Buat atribut `Family Size`, lalu atribut `Status` yang bernilai `Sendiri` jika `Family Size` = 1 dan `Bersama Keluarga` jika lebih.

1. Berapa rata-rata dan nilai terbesar `Family Size`?
2. Berapa persen penumpang bepergian sendiri?

### Latihan 3 (menantang): Pengaruh normalisasi pada outlier

Ulangi deteksi outlier dari [Bab 5](bab-05-pembersihan-data.md), tetapi sisipkan **Normalize** (`Z-transformation`) sebelum **Detect Outlier (Distances)**. Apakah sepuluh baris yang ditandai sama?

## Jawaban

??? success "Jawaban Latihan 1"
    **Langkah:** tarik **Titanic** dan **Filter Examples**, klik **Add Filters...**, buat dua syarat dengan **Match all**:

    - `Passenger Class` `equals` `Third`
    - `Sex` `equals` `Female`

    **Hasil:** **216** penumpang.

    ![Hasil filter berisi 216 baris](../assets/images/bab-06/11-latihan-hasil-filter.png)

??? success "Jawaban Latihan 2"
    **Langkah:** pada **Generate Attributes**, isi dua baris. Urutannya penting karena `Status` memakai `Family Size`.

    | column name | function expressions |
    |---|---|
    | `Family Size` | `[No of Siblings or Spouses on Board]+[No of Parents or Children on Board]+1` |
    | `Status` | `if([Family Size]==1,"Sendiri","Bersama Keluarga")` |

    ![Dua rumus pada Generate Attributes](../assets/images/bab-06/12-latihan-rumus-status.png)

    **Hasil:** gulir ke bawah pada tab **Statistics**.

    ![Statistik Family Size dan Status](../assets/images/bab-06/13-latihan-statistik-keluarga.png)

    1. Rata-rata **1,884** dan nilai terbesar **11** orang.
    2. 790 dari 1.309, yaitu **60,4%**.

??? success "Jawaban Latihan 3"
    **Langkah:** susun **Titanic**, **Select Attributes** (`Age`, `Passenger Fare`), **Replace Missing Values**, **Normalize**, lalu **Detect Outlier (Distances)**. Pada **Normalize**, pakai `attribute filter type` = `all` dan `method` = `Z-transformation`. Parameter outlier sama seperti Bab 5.

    ![Proses deteksi outlier dengan Normalize](../assets/images/bab-06/15-latihan-proses-normalize-outlier.png)

    Klik **Run**, lalu klik judul kolom `outlier` dua kali.

    ![Sepuluh outlier setelah normalisasi](../assets/images/bab-06/16-latihan-hasil-outlier-normalized.png)

    **Hasil:** tidak sama persis. Delapan baris tetap, dua berganti.

    | Perubahan | Baris | `Age` | `Passenger Fare` |
    |---|---|---|---|
    | Tidak lagi ditandai | 117 | 60 | 263 |
    | Tidak lagi ditandai | 250 | 13 | 262,375 |
    | Baru ditandai | 3 | 2 | 151,550 |
    | Baru ditandai | 287 | 63 | 221,779 |

    Setelah skalanya disamakan, umur ikut lebih menentukan jarak. `Age` dan `Passenger Fare` pada hasil tampil sebagai nilai Z, bukan angka asli.

## Ringkasan

- **Filter Examples** memilih baris, **Select Attributes** memilih kolom.
- **Generate Attributes** membuat atribut baru, misalnya `Family Size`.
- **Discretize** mengubah angka menjadi kategori.
- **Normalize** menyamakan skala, penting untuk metode berbasis jarak.
- **Nominal to Numerical** mengubah kategori menjadi kolom angka.

Di [Bab 7](bab-07-penggabungan-dan-ringkasan.md), Anda akan menggabungkan dan meringkas beberapa tabel.
