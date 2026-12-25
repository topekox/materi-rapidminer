# Bab 7: Penggabungan dan Ringkasan

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Nama operator dan parameter bisa berbeda pada versi lain.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. menggabungkan dua tabel berdasarkan kolom kunci dengan **Join**;
2. meringkas data per kelompok dengan **Aggregate** dan mengurutkannya dengan **Sort**;
3. mengubah baris menjadi kolom dengan **Pivot**;
4. menyambung dua tabel yang kolomnya sama dengan **Append**.

## Konsep

### Mengapa perlu digabung dan diringkas?

Data sering tersimpan di beberapa tabel. Tabel transaksi mencatat siapa membeli apa, sedangkan harga barang ada di tabel produk. Total belanja baru bisa dihitung setelah keduanya digabung.

```mermaid
flowchart LR
    T["Transactions"] --> J["Join"]
    P["Products"] --> J
    J --> G["Generate Attributes: Total"]
    G --> A["Aggregate"]
    A --> S["Sort"]
```

### Istilah

| Istilah | Arti |
|---|---|
| **Kunci (key)** | Kolom yang dipakai untuk mencocokkan baris dari dua tabel |
| **Agregasi** | Meringkas banyak baris menjadi satu nilai, misalnya jumlah atau rata-rata |
| **Pivot** | Menjadikan nilai pada suatu kolom sebagai kolom-kolom baru |
| **Append** | Menumpuk baris dari tabel kedua di bawah tabel pertama |

### Jenis Join

| `join type` | Baris yang dipertahankan |
|---|---|
| `inner` | Hanya yang kuncinya ada di **kedua** tabel |
| `left` | Semua baris tabel kiri. Yang tidak cocok diisi `?` |
| `right` | Semua baris tabel kanan |
| `outer` | Semua baris dari kedua tabel |

**Join** menambah **kolom**, sedangkan **Append** menambah **baris**.

## Persiapan

- **Dataset:** `//Samples/data/Transactions` dan `//Samples/data/Products`.

| Tabel | Baris | Atribut |
|---|---|---|
| `Transactions` | 2.328 | `Customer ID`, `Product ID`, `Amount` |
| `Products` | 178 | `Product ID`, `Product Name`, `Product Category`, `Price` |

- **Extension:** tidak ada.
- **Bab prasyarat:** [Bab 6](bab-06-transformasi-data.md) untuk **Generate Attributes** dan **Filter Examples**.

## Langkah detail

### Bagian A: Menggabungkan dua tabel

**Langkah 1.** Buat proses baru, lalu tarik **Transactions** dan **Products** dari `//Samples/data/` ke kanvas.

**Langkah 2.** Tarik operator **Join**. Sambungkan `out` **Retrieve Transactions** ke port `lef` (left) dan `out` **Retrieve Products** ke port `rig` (right).

**Langkah 3.** Atur `join type` = `inner` dan hapus centang `use id attribute as key`.

**Langkah 4.** Klik **Edit List** pada `key attributes`, pilih `Product ID` di kedua sisi, lalu klik **Apply**.

![Kunci Join Product ID di kiri dan kanan](../assets/images/bab-07/02-kunci-join.png)

**Langkah 5.** Tarik **Generate Attributes**, sambungkan port `joi` ke port `tab`, lalu buat atribut berikut.

| column name | function expressions |
|---|---|
| `Total` | `Amount*Price` |

Jika port `tab` keluaran **Generate Attributes** disambungkan ke `res` lalu dijalankan, tampak tabel gabungannya.

![Tabel gabungan berisi 2.328 baris dengan kolom Total](../assets/images/bab-07/07-hasil-join.png)

Jumlahnya tetap 2.328 baris. Artinya setiap transaksi menemukan produknya.

!!! tip "Selalu periksa jumlah baris setelah Join"
    Jika baris berkurang, ada kunci yang tidak cocok. Jika bertambah, kunci di tabel kanan tidak unik.

### Bagian B: Meringkas per kategori

**Langkah 6.** Lepaskan sambungan ke `res`, lalu tambahkan **Aggregate** dan **Sort** setelah **Generate Attributes**.

![Proses Join, Generate Attributes, Aggregate, dan Sort](../assets/images/bab-07/01-proses-join-agregasi.png)

**Langkah 7.** Pilih **Aggregate**. Pada `group by attributes`, klik **Select Attributes...** dan pilih `Product Category`.

![Parameter operator Aggregate](../assets/images/bab-07/03-parameter-aggregate.png)

**Langkah 8.** Klik **Edit List** pada `aggregation attributes`, isi dua baris, lalu klik **Apply**.

| aggregation attribute | aggregation functions |
|---|---|
| `Total` | `sum` |
| `Amount` | `sum` |

![Daftar agregasi sum Total dan sum Amount](../assets/images/bab-07/04-daftar-agregasi.png)

**Langkah 9.** Pilih **Sort**, klik **Edit List** pada `sort by`, lalu isi `sum(Total)` dengan urutan `descending`.

![Daftar pengurutan sum Total descending](../assets/images/bab-07/05-daftar-sort.png)

**Langkah 10.** Sambungkan **Sort** ke `res`, simpan proses dengan nama `bab-07-kategori`, lalu klik **Run**.

![Sepuluh kategori diurutkan menurut total penjualan](../assets/images/bab-07/06-hasil-agregasi-kategori.png)

### Bagian C: Pivot per pelanggan

Tujuannya satu baris per pelanggan dan satu kolom per kategori.

**Langkah 11.** Buat salinan proses, hapus **Aggregate** dan **Sort**, lalu tambahkan **Pivot**. Sambungkan port `tab` ke port `inp`.

**Langkah 12.** Atur parameternya.

| Parameter | Nilai |
|---|---|
| `group by attributes` | `Customer ID` |
| `column grouping attribute` | `Product Category` |
| `aggregation attributes` | `Total` dengan fungsi `sum` |

![Parameter operator Pivot](../assets/images/bab-07/08-parameter-pivot.png)

**Langkah 13.** Sambungkan port `out` ke `res`, lalu klik **Run**.

![Hasil Pivot dengan satu kolom per kategori](../assets/images/bab-07/09-hasil-pivot.png)

Hasilnya **587 baris** (satu per pelanggan) dan 11 atribut: `Customer ID` serta `sum(Total)_1` sampai `sum(Total)_10`. Angka di belakang adalah nomor kategori.

!!! note "Arti tanda `?`"
    Tanda `?` berarti pelanggan itu tidak pernah membeli di kategori tersebut. Untuk perhitungan lanjutan, isi dengan 0 memakai **Replace Missing Values** (`default` = `zero`), seperti di [Bab 5](bab-05-pembersihan-data.md).

### Bagian D: Menyambung baris dengan Append

Kita pecah `Transactions` menjadi dua bagian, lalu satukan lagi.

**Langkah 14.** Buat proses baru, lalu tarik **Transactions** dua kali.

**Langkah 15.** Pasang satu **Filter Examples** di belakang masing-masing. Pada yang pertama buat syarat `Amount` `≥` `4`, pada yang kedua `Amount` `<` `4`.

**Langkah 16.** Tarik **Append**, lalu sambungkan keluaran kedua filter ke dua port `exa` miliknya. Port keluarannya bernama `mer`.

![Proses Append dari dua Filter Examples](../assets/images/bab-07/10-proses-append.png)

**Langkah 17.** Sambungkan `mer` ke `res`, lalu klik **Run**.

![Hasil Append berisi 2.328 baris](../assets/images/bab-07/11-hasil-append.png)

Jumlahnya kembali **2.328** baris. Urutannya berubah: baris dengan `Amount` 4 dan 5 berada di atas.

!!! warning "Syarat Append"
    Kedua tabel harus memiliki atribut dengan nama dan tipe yang sama.

## Contoh: Kategori mana penyumbang penjualan terbesar?

Kasus: toko ingin menentukan kategori yang diprioritaskan untuk persediaan. Proses `bab-07-kategori` di Bagian B menjawabnya.

| Peringkat | Kategori | Total penjualan | Porsi | Unit terjual |
|---|---|---|---|---|
| 1 | 8 | 248.655,92 | 13,9% | 905 |
| 2 | 3 | 221.642,24 | 12,4% | 761 |
| 3 | 1 | 220.509,07 | 12,3% | 774 |
| 4 | 10 | 211.752,69 | 11,8% | 981 |

Total seluruh kategori adalah 1.787.281,37 dari 6.994 unit. Dataset tidak menyebutkan mata uangnya.

**Cara membacanya:** kategori 10 paling banyak terjual (981 unit), tetapi hanya peringkat keempat dalam nilai penjualan. Kategori "terlaris" bergantung pada ukurannya: unit atau nilai. Data ini juga tidak memuat biaya, jadi belum bisa dipakai untuk menilai keuntungan.

## Kesalahan umum

| Masalah | Penyebab | Cara mengatasi |
|---|---|---|
| Hasil **Join** kosong | Kunci yang dipilih tidak sepadan | Periksa `key attributes` |
| Baris bertambah setelah **Join** | Kunci tidak unik di tabel kanan | Hapus duplikat atau agregasikan dulu |
| Tidak bisa memilih kunci sendiri | `use id attribute as key` masih tercentang | Hapus centangnya |
| **Sort** tidak menemukan `Total` | Setelah agregasi namanya `sum(Total)` | Pilih `sum(Total)` |
| **Append** gagal | Atribut kedua tabel berbeda | Samakan nama dan tipe atribut |

## Latihan

### Latihan 1 (mudah): Produk per kategori

Dari `Products`, hitung jumlah produk dan rata-rata harga setiap kategori. Kategori mana yang produknya paling banyak?

### Latihan 2 (sedang): Total belanja per pelanggan

Hitung total belanja setiap pelanggan. Siapa lima pelanggan dengan belanja terbesar?

### Latihan 3 (menantang): Produk yang tidak pernah dibeli 5 unit

Produk mana yang tidak pernah dibeli sebanyak 5 unit dalam satu transaksi?

## Jawaban

??? success "Jawaban Latihan 1"
    **Langkah:** sambungkan **Retrieve Products** ke **Aggregate**. Kelompokkan menurut `Product Category`, lalu isi `Product ID` dengan `count` dan `Price` dengan `average`.

    ![Jumlah produk dan rata-rata harga per kategori](../assets/images/bab-07/12-latihan-produk-per-kategori.png)

    **Hasil:** kategori **10** memiliki produk terbanyak (**26**). Rata-rata harga tertinggi ada di kategori **6** (305,855).

??? success "Jawaban Latihan 2"
    **Langkah:** pakai proses Bagian B, tetapi kelompokkan menurut `Customer ID`. Agregasinya `Total` dengan `sum` dan `Product ID` dengan `count`. Urutkan `sum(Total)` secara `descending`.

    ![Total belanja per pelanggan, terbesar di atas](../assets/images/bab-07/13-latihan-belanja-pelanggan.png)

    **Hasil:** ada 587 pelanggan.

    | Peringkat | `Customer ID` | Total belanja | Jumlah transaksi |
    |---|---|---|---|
    | 1 | 387 | 10.930,45 | 8 |
    | 2 | 522 | 10.234,79 | 8 |
    | 3 | 275 | 10.040,97 | 9 |
    | 4 | 370 | 9.368,72 | 10 |
    | 5 | 362 | 8.695,26 | 9 |

??? success "Jawaban Latihan 3"
    **Langkah:**

    1. Sambungkan **Retrieve Transactions** ke **Filter Examples** dengan syarat `Amount` `=` `5`.
    2. Lanjutkan ke **Aggregate**: kelompokkan menurut `Product ID`, lalu `Amount` dengan `sum`.
    3. **Join** dengan `join type` = `left`: **Products** ke `lef`, hasil agregasi ke `rig`, kunci `Product ID`.
    4. Tambahkan **Filter Examples** dengan syarat `sum(Amount)` `is missing`.

    ![Proses mencari produk yang tidak pernah dibeli 5 unit](../assets/images/bab-07/14-latihan-proses-tak-terjual.png)

    ![Dua belas produk dengan sum Amount kosong](../assets/images/bab-07/15-latihan-produk-tak-pernah-5-unit.png)

    **Hasil:** **12** dari 178 produk. **Join** `left` mempertahankan semua produk, sehingga yang tidak punya pasangan bisa dikenali dari nilai `?`. Dengan `inner`, produk tersebut akan hilang.

## Ringkasan

- **Join** menambah kolom dari tabel lain berdasarkan kunci.
- **Aggregate** meringkas data per kelompok, **Sort** mengurutkannya.
- **Pivot** menjadikan nilai suatu kolom sebagai kolom baru.
- **Append** menumpuk baris dari tabel yang atributnya sama.
- Periksa jumlah baris setiap selesai menggabungkan data.

Bagian 2 selesai. Di [Bab 8](bab-08-klasifikasi.md), Anda akan mulai membuat model klasifikasi.
