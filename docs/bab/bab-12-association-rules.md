# Bab 12: Association Rules

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Nama operator, parameter, dan angka hasil bisa berbeda pada versi lain.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. menjelaskan support, confidence, dan lift;
2. mengubah data transaksi ke bentuk yang dibaca **FP-Growth**;
3. membuat aturan dengan **Create Association Rules**;
4. memilih aturan yang layak dipakai, bukan sekadar angkanya paling tinggi.

## Konsep

**Association rules** mencari barang yang sering muncul bersama. Bentuk aturannya `[A] --> [B]`, dibaca "jika membeli A, cenderung juga membeli B".

| Istilah | Arti |
|---|---|
| **Transaksi** | Satu nota belanja |
| **Item** | Satu jenis barang |
| **Itemset** | Kumpulan item, misalnya {A, B} |
| **Premise** | Bagian "jika" (A) |
| **Conclusion** | Bagian "maka" (B) |

| Ukuran | Rumus | Arti |
|---|---|---|
| **Support** | transaksi berisi A dan B / semua transaksi | Seberapa sering pasangan itu terjadi |
| **Confidence** | transaksi berisi A dan B / transaksi berisi A | Dari yang membeli A, berapa bagian membeli B |
| **Lift** | confidence / support B | Berapa kali lebih sering daripada kebetulan |

Lift di atas 1 berarti A dan B muncul bersama lebih sering daripada jika keduanya tidak berhubungan. Lift sekitar 1 berarti tidak ada hubungan.

!!! warning "Aturan bukan sebab-akibat"
    `[A] --> [B]` hanya berarti keduanya sering muncul bersama. Aturan itu tidak membuktikan bahwa membeli A menyebabkan orang membeli B.

**FP-Growth** mencari itemset yang sering muncul. **Create Association Rules** lalu menyusunnya menjadi aturan.

## Persiapan

- **Dataset:** data transaksi dari template bawaan **Market Basket Analysis** (784 baris, 493 nota). Kolomnya `Invoice`, `product 1`, `Orders`, dan `Sales value`.
- **Extension:** tidak perlu memasang tambahan.
- **Bab prasyarat:** [Bab 7](bab-07-penggabungan-dan-ringkasan.md) untuk **Aggregate**.

!!! note "Mengapa bukan `//Samples/data/Transactions`?"
    Data itu hanya berisi nomor pelanggan, nomor produk, dan jumlah. Template **Market Basket Analysis** sudah dilengkapi nama produk, nomor nota, dan proses contoh.

Satu baris data mentah berisi satu produk pada satu nota.

![Data transaksi mentah, satu produk per baris](../assets/images/bab-12/10-data-transaksi.png)

### Preprocessing yang diperlukan

| Langkah | Parameter | Alasan |
|---|---|---|
| **Aggregate** | `group by = Invoice`, `product 1` digabung dengan `concatenation` | FP-Growth membutuhkan satu baris per transaksi |
| **Rename** | `concat(product 1)` menjadi `Products` | Nama kolom lebih jelas |
| **Set Role** | `Invoice = id` | Nomor nota bukan item |
| Tidak perlu **Normalize** | - | Tidak ada jarak yang dihitung. Hanya ada atau tidaknya item |
| Tidak perlu mengubah ke tabel 0/1 | - | FP-Growth membaca daftar item dalam satu kolom |

Kolom `Orders` dan `Sales value` tidak dipakai. Aturan hanya melihat apakah suatu produk ada di nota, bukan jumlah atau harganya.

Jika data Anda diolah dengan cara lain menjadi tabel item (satu kolom per produk, berisi true atau false), pilih `input format = items in dummy coded columns`. Tabel seperti itu dapat dibuat dengan **Pivot** ([Bab 7](bab-07-penggabungan-dan-ringkasan.md)).

## Langkah detail

### Bagian A: Membuka template

**Langkah 1.** Klik ikon **New Process**, lalu pilih **Market Basket Analysis**.

![Pilihan template Market Basket Analysis](../assets/images/bab-12/01-pilih-template.png)

**Langkah 2.** Proses terisi otomatis: **Load Transactions**, **Aggregate**, **Rename**, **Set Role**, **FP-Growth**, dan **Create Association Rules**.

![Proses bawaan Market Basket Analysis](../assets/images/bab-12/02-proses-template.png)

Ikon peringatan pada **Load Transactions** bisa muncul. Di versi ini proses tetap berjalan.

### Bagian B: Memeriksa pengaturan

**Langkah 3.** Klik **Aggregate**. `use default aggregation` tidak dicentang, `aggregation attributes` berisi `product 1` dengan fungsi `concatenation`, dan `group by attributes` berisi `Invoice`.

![Parameter Aggregate](../assets/images/bab-12/03-parameter-aggregate.png)

**Langkah 4.** Klik **FP-Growth** dan periksa parameternya.

| Parameter | Nilai | Arti |
|---|---|---|
| `input format` | `item list in a column` | Daftar item ada di satu kolom |
| `item separators` | <code>&#124;</code> | Pemisah antar item |
| `min requirement` | `support` | Batas memakai support |
| `min support` | `0.005` | Minimal 0,5% nota, atau sekitar 3 dari 493 |

![Parameter FP-Growth](../assets/images/bab-12/04-parameter-fp-growth.png)

**Langkah 5.** Klik **Create Association Rules**. `criterion = confidence` dan `min confidence = 0.1`.

![Parameter Create Association Rules](../assets/images/bab-12/05-parameter-create-rules.png)

### Bagian C: Menjalankan dan melihat data

**Langkah 6.** Untuk melihat data hasil penggabungan, sambungkan port `exa` di keluaran **FP-Growth** ke `res`.

**Langkah 7.** Simpan sebagai `bab-12-basket`, lalu klik **Run**.

Sekarang tiap nota menjadi satu baris, dan produknya dipisahkan `|`.

![Data setelah digabung per nota](../assets/images/bab-12/11-data-tergabung.png)

Produk yang tercatat dua kali pada satu nota, seperti `Product 10|Product 10`, tetap dihitung sebagai satu item.

### Membaca itemset

Tab **FrequentItemSets** memuat 47 itemset dengan ukuran sampai 3 item.

![Daftar frequent itemset](../assets/images/bab-12/06-frequent-itemsets.png)

`Product 11` ada pada 13,8% nota, dan `Product 12` pada 13,6%. Satu item bernama `product 1` berhuruf kecil. Pada data sendiri, seragamkan penulisan nama agar satu barang tidak terhitung sebagai dua item.

### Membaca aturan

Tab **AssociationRules** menampilkan tabel aturan.

![Tampilan awal tabel aturan](../assets/images/bab-12/07-aturan-tampilan-awal.png)

!!! warning "Tidak semua aturan langsung tampil"
    Penggeser **Min. Criterion Value** di kiri bawah menyembunyikan aturan ber-confidence rendah. Di gambar ini nomor aturan mulai dari 18. Geser ke paling kiri untuk melihat seluruh 38 aturan.

**Langkah 8.** Geser **Min. Criterion Value** ke paling kiri.

**Langkah 9.** Geser tabel ke kanan sampai kolom **Lift** terlihat, lalu klik judulnya sampai tanda panah mengarah ke bawah. Kolom bisa diseret mendekati **Confidence** agar mudah dibaca.

![Aturan diurutkan berdasarkan lift](../assets/images/bab-12/08-aturan-urut-lift.png)

Bagian **Description** menampilkan seluruh aturan sebagai teks.

![Aturan dalam bentuk teks](../assets/images/bab-12/09-aturan-teks.png)

## Contoh: Rekomendasi produk

Kasus: toko ingin menawarkan produk kedua di kasir.

Ambil aturan `[Product 15] --> [Product 12]`.

| Ukuran | Nilai | Cara membacanya |
|---|---|---|
| Support | 0,047 | 4,7% nota berisi keduanya |
| Confidence | 0,639 | 63,9% pembeli Product 15 juga membeli Product 12 |
| Lift | 4,701 | Sekitar 4,7 kali lebih sering daripada kebetulan |

Bandingkan dengan `[Product 11, Product 19] --> [Product 20]`. Confidence-nya 1 dan lift-nya 9,667, tetapi support-nya 0,006, yaitu hanya 3 nota. Tiga kejadian terlalu sedikit untuk dipercaya.

```mermaid
flowchart TD
    A["Data: satu produk per baris"] --> B["Aggregate: satu nota per baris"]
    B --> C["FP-Growth: itemset yang sering"]
    C --> D["Create Association Rules"]
    D --> E{"Support cukup dan lift di atas 1?"}
    E -- "ya" --> F["Uji sebagai rekomendasi"]
    E -- "tidak" --> G["Abaikan"]
```

**Cara membacanya:** periksa support lebih dulu, lalu lift, lalu confidence. Arah aturan juga penting: `[Product 15] --> [Product 12]` memiliki confidence 0,639, sedangkan arah sebaliknya hanya 0,343. Lift keduanya sama.

## Kesalahan umum

| Masalah | Penyebab | Cara mengatasi |
|---|---|---|
| Tidak ada aturan sama sekali | `min support` atau `min confidence` terlalu tinggi | Turunkan bertahap |
| Aturan terlihat lebih sedikit dari seharusnya | Penggeser **Min. Criterion Value** menyaring tampilan | Geser ke paling kiri |
| Tiap gabungan nama dianggap satu item | `item separators` tidak sesuai | Samakan dengan pemisah di data |
| Confidence tinggi tetapi tidak berguna | Conclusion memang sangat laris | Periksa lift |
| Lift tinggi tetapi rapuh | Support terlalu kecil | Tetapkan jumlah nota minimum |

## Latihan

### Latihan 1 (mudah): Menaikkan support

Ubah `min support` menjadi `0.01`. Berapa itemset dan aturan yang tersisa?

### Latihan 2 (sedang): Menghitung sendiri

Dari 493 nota, 36 berisi Product 15, 67 berisi Product 12, dan 23 berisi keduanya. Hitung support, confidence, dan lift untuk `[Product 15] --> [Product 12]`, lalu cocokkan dengan tabel.

### Latihan 3 (menantang): Lima aturan terkuat

Pilih lima aturan terkuat untuk rekomendasi. Tentukan sendiri kriterianya dan jelaskan alasannya.

## Jawaban

??? success "Jawaban Latihan 1"
    Itemset turun dari 47 menjadi 32, dan ukuran terbesarnya tinggal 2.

    ![Itemset dengan min support 0.01](../assets/images/bab-12/12-latihan-itemsets-support.png)

    Aturan turun dari 38 menjadi 15.

    ![Aturan dengan min support 0.01](../assets/images/bab-12/13-latihan-aturan-support.png)

    Aturan dengan bukti sangat sedikit, termasuk yang confidence-nya 1, hilang.

??? success "Jawaban Latihan 2"
    - Support = 23 / 493 = 0,047
    - Confidence = 23 / 36 = 0,639
    - Lift = 0,639 / (67 / 493) = 4,70

    Ketiganya cocok dengan baris `[Product 15] --> [Product 12]`.

??? success "Jawaban Latihan 3"
    **Percobaan pertama:** `criterion = lift` dengan `min criterion value = 3.0` menghasilkan 20 aturan.

    ![Aturan dengan kriteria lift minimal 3](../assets/images/bab-12/14-latihan-aturan-lift.png)

    Ini belum cukup. Kriteria lift tidak memakai `min confidence`, sehingga aturan dengan confidence 0,044 ikut lolos. Sebagian besar juga hanya didukung sekitar 3 nota.

    **Kriteria yang dipakai:** support minimal 0,01 (sekitar 5 nota), urut menurut lift, dan untuk pasangan yang berkebalikan ambil arah dengan confidence tertinggi.

    | No. | Aturan | Support | Confidence | Lift |
    |---|---|---|---|---|
    | 1 | `[Product 27] --> [Product 20]` | 0,014 | 0,500 | 4,833 |
    | 2 | `[Product 15] --> [Product 12]` | 0,047 | 0,639 | 4,701 |
    | 3 | `[Product 31] --> [Product 12]` | 0,010 | 0,417 | 3,066 |
    | 4 | `[Product 20] --> [Product 11]` | 0,034 | 0,333 | 2,417 |
    | 5 | `[Product 19] --> [Product 20]` | 0,012 | 0,250 | 2,417 |

    Aturan nomor 2 paling meyakinkan karena support-nya paling besar. Aturan lain layak diuji dulu dalam skala kecil. Kriteria Anda boleh berbeda selama alasannya jelas.

## Ringkasan

- Support mengukur seberapa sering, confidence seberapa pasti, lift seberapa lebih dari kebetulan.
- FP-Growth membutuhkan satu baris per transaksi, misalnya lewat **Aggregate**.
- Periksa penggeser tampilan sebelum menyimpulkan jumlah aturan.
- Aturan dengan support sangat kecil jangan dipercaya, walau confidence dan lift-nya tinggi.
- Aturan menunjukkan kebersamaan, bukan sebab-akibat.

Di [Bab 13](bab-13-ensemble.md), Anda akan mempelajari metode ensemble.
