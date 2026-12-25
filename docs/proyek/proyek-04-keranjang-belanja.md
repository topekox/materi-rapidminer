# Proyek 4: Analisis Keranjang Belanja

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Angka bisa berbeda pada versi lain.

Teknik: association rules. Bekal: [Bab 5](../bab/bab-05-pembersihan-data.md), [Bab 7](../bab/bab-07-penggabungan-dan-ringkasan.md), dan [Bab 12](../bab/bab-12-association-rules.md).

## Masalah

Sebuah swalayan ingin tahu produk mana yang sering dibeli **bersamaan**, untuk menata rak, menyusun paket promo, dan menyarankan produk di kasir. Tidak ada target yang diprediksi, jadi yang dicari adalah **aturan asosiasi**.

Istilah *support*, *confidence*, dan *lift* dijelaskan di [Bab 12](../bab/bab-12-association-rules.md). Singkatnya, untuk aturan `[A] --> [B]`:

| Ukuran | Pertanyaan yang dijawab |
|---|---|
| Support | Seberapa sering A dan B muncul bersama di seluruh nota? |
| Confidence | Dari nota yang berisi A, berapa bagian yang juga berisi B? |
| Lift | Apakah lebih sering daripada kebetulan? Di atas 1 berarti ya |

```mermaid
flowchart LR
    A["Baris nota"] --> B["Seragamkan nama"]
    B --> C["Satu baris per nota"]
    C --> D["FP-Growth"]
    D --> E["Aturan"]
    E --> F["Pilih dan tindak lanjuti"]
```

## Data

!!! warning "Data sintetis"
    Data proyek ini **dibuat oleh program** untuk latihan, bukan data penjualan nyata. Data keranjang belanja di [Bab 12](../bab/bab-12-association-rules.md) tidak dipakai lagi karena kecil dan nama produknya hanya `Product 11`, `Product 12`, dan seterusnya.

- Unduh [nota_swalayan.csv](../assets/data/nota_swalayan.csv): 3.000 nota
- Program pembuatnya: [buat_data_swalayan.py](../assets/data/buat_data_swalayan.py). Sebaiknya dibaca setelah proyek selesai, karena di dalamnya ada kebiasaan belanja yang sengaja ditanam.

| Atribut | Arti |
|---|---|
| `no_nota` | Nomor nota |
| `nama_produk` | Nama produk seperti yang diketik kasir |
| `jumlah` | Jumlah barang |

### Mengimpor

1. Klik **Import Data**, pilih **My Computer**, lalu pilih `nota_swalayan.csv`.
2. Pastikan **Column Separator** = `Comma ","`.
3. Pada langkah kolom, pastikan `no_nota` dan `nama_produk` bertipe *polynominal*, dan `jumlah` bertipe *integer*.

    ![Tipe kolom saat mengimpor nota](../assets/images/proyek-04/01-import-kolom.png)

4. Simpan sebagai `//Local Repository/data/nota_swalayan`.

![Statistik data nota](../assets/images/proyek-04/02-statistik-nota.png)

Ada 8.138 baris. Perhatikan `nama_produk`: tercatat **57 ejaan**, padahal produknya hanya 19. Contohnya `gula pasir`, `Gula Pasir`, dan `GULA PASIR`.

## Persiapan

| No | Operator | Pengaturan | Alasan |
|---|---|---|---|
| 1 | **Retrieve** | `nota_swalayan` | |
| 2 | **Generate Attributes** | `produk` = `lower(trim(nama_produk))` | Huruf kecil semua, tanpa spasi di ujung |
| 3 | **Aggregate** | `use default aggregation` tidak dicentang; `produk` = `concatenation`; `group by` = `no_nota` | FP-Growth butuh satu baris per nota |
| 4 | **Rename** | `concat(produk)` menjadi `daftar_produk` | Nama lebih jelas |
| 5 | **Set Role** | `no_nota` = `id` | Nomor nota bukan item |

Langkah yang tidak diperlukan:

- **Normalize**, karena tidak ada jarak yang dihitung.
- Memakai kolom `jumlah`, karena aturan hanya melihat ada atau tidaknya produk pada nota.

## Model

Buat proses `p4-aturan`. Setelah lima operator persiapan, tambahkan:

1. **FP-Growth**:

    | Parameter | Nilai |
    |---|---|
    | `input format` | `item list in a column` |
    | `item separators` | <code>&#124;</code> |
    | `min requirement` | `support` |
    | `min support` | `0.02` (paling sedikit 60 nota) |
    | `find min number of itemsets` | tidak dicentang |

2. **Create Association Rules**: `criterion = confidence`, `min confidence = 0.3`.
3. Sambungkan port **rul** dan **ite** ke **res**.

![Proses pencarian aturan](../assets/images/proyek-04/03-proses-aturan.png)

`find min number of itemsets` dimatikan supaya batas support benar-benar dipakai, tidak diturunkan otomatis.

Jalankan.

![Frequent itemset](../assets/images/proyek-04/04-frequent-itemsets.png)

Diperoleh **82 itemset** dengan ukuran sampai 3 produk. Produk terlaris adalah `air mineral`, ada pada 45,8% nota.

Pada tab **AssociationRules** ada **64 aturan**:

1. Geser **Min. Criterion Value** ke paling kiri agar semua aturan tampil.
2. Geser tabel ke kanan, lalu klik judul **Lift** sampai panah mengarah ke bawah.
3. Seret kolom **Lift** mendekati **Confidence**.

![Aturan diurutkan berdasarkan lift](../assets/images/proyek-04/05-aturan-urut-lift.png)

## Evaluasi

### Jebakan confidence

`[roti tawar] --> [air mineral]` punya confidence 0,400: empat dari sepuluh pembeli roti juga membeli air mineral. Kelihatannya kuat, tetapi lift-nya **0,873**, di bawah 1. Air mineral ada pada 45,8% **semua** nota, jadi pembeli roti justru sedikit **lebih jarang** membelinya.

Banyak aturan lain dengan `air mineral` sebagai kesimpulan juga seperti ini. Saring dengan lift sebelum percaya pada confidence.

### Aturan yang dipilih

Kriterianya: lift di atas 2, support minimal 0,02, produk di kedua sisi masuk akal untuk dipromosikan, dan satu aturan untuk tiap kebiasaan.

| Aturan | Nota | Support | Confidence | Lift |
|---|---|---|---|---|
| `[popok bayi] --> [tisu basah]` | 117 | 0,039 | 0,565 | 8,192 |
| `[sabun mandi, pasta gigi] --> [sampo]` | 78 | 0,026 | 0,886 | 6,961 |
| `[roti tawar] --> [selai cokelat]` | 316 | 0,105 | 0,561 | 4,514 |
| `[kopi bubuk] --> [gula pasir]` | 281 | 0,094 | 0,556 | 3,661 |
| `[mi instan] --> [telur]` | 353 | 0,118 | 0,494 | 2,505 |

Kolom **Nota** adalah support × 3.000.

!!! note "Arah aturan penting"
    `[roti tawar] --> [selai cokelat]` punya confidence 0,561, sedangkan `[selai cokelat] --> [roti tawar]` 0,847. Lift dan support keduanya sama. Artinya pembeli selai hampir selalu membeli roti, tetapi tidak sebaliknya.

## Rekomendasi

| Temuan | Tindakan | Cara mengukur hasilnya |
|---|---|---|
| Roti dan selai (lift 4,5; 316 nota) | Letakkan selai di dekat rak roti; paket hemat roti + selai | Confidence roti → selai naik |
| Kopi dan gula (281 nota) | Sarankan gula di dekat rak kopi | Penjualan gula pada nota berisi kopi |
| Mi instan dan telur (353 nota) | Sediakan telur eceran di dekat mi instan | Penjualan telur |
| Popok dan tisu basah (lift 8,2) | Dekatkan keduanya di rak bayi | Confidence popok → tisu naik |
| Sampo, sabun, pasta gigi | Paket perlengkapan mandi | Penjualan paket |
| Air mineral | Jangan dijadikan paket hanya karena confidence; ia dibeli bersama apa saja | |

Saran tambahan:

1. **Jangan memberi diskon untuk keduanya sekaligus** pada pasangan yang sudah sering dibeli bersama. Diskon pada salah satu biasanya cukup.
2. Coba perubahan di satu cabang atau satu periode dulu, lalu bandingkan dengan yang tidak diubah. Aturan asosiasi **bukan bukti sebab-akibat**.
3. Hitung ulang aturan secara berkala, karena kebiasaan belanja bisa berubah, misalnya menjelang hari raya.

## Kesalahan umum

| Gejala | Penyebab | Solusi |
|---|---|---|
| Satu produk muncul sebagai beberapa item | Ejaan tidak seragam | Bersihkan sebelum **Aggregate** |
| Satu item berisi banyak nama produk | `item separators` tidak sama dengan pemisah data | Pakai <code>&#124;</code> |
| Aturan yang tampil lebih sedikit | Penggeser **Min. Criterion Value** menyaring tampilan | Geser ke paling kiri |
| Tidak ada aturan | `min support` atau `min confidence` terlalu tinggi | Turunkan bertahap |
| Ratusan aturan yang mirip | Batas terlalu rendah | Naikkan, lalu saring dengan lift |

## Latihan

### Latihan 1 (mudah)

Aturan `[roti tawar, mentega] --> [selai cokelat]` punya support 0,039, confidence 0,703, dan lift 5,654. Jelaskan ketiga angka itu dalam kalimat biasa.

### Latihan 2 (sedang)

Hapus **Generate Attributes**, lalu pada **Aggregate** dan **Rename** pakai `nama_produk`. Jalankan dan bandingkan dengan hasil semula. Apa dampak ejaan yang tidak seragam?

### Latihan 3 (menantang)

Manajer hanya punya anggaran untuk **satu** perubahan tata letak. Aturan mana yang dipilih? Jelaskan dengan angka, dan sebutkan bagaimana memastikan perubahan itu memang berdampak.

## Jawaban

??? success "Jawaban Latihan 1"
    - Support 0,039: 3,9% nota (sekitar 116 nota) berisi roti tawar, mentega, dan selai cokelat sekaligus.
    - Confidence 0,703: dari pembeli roti dan mentega, sekitar 70% juga membeli selai.
    - Lift 5,654: pembeli roti dan mentega membeli selai sekitar 5,7 kali lebih sering daripada pembeli pada umumnya.

??? success "Jawaban Latihan 2"
    | | Nama dibersihkan | Tanpa dibersihkan |
    |---|---|---|
    | Itemset | 82 | 76 |
    | Aturan | 64 | 60 |
    | `popok bayi --> tisu basah` (support; confidence) | 0,039; 0,565 | 0,033; 0,529 |
    | `roti tawar --> selai cokelat` (support; confidence) | 0,105; 0,561 | 0,092; 0,527 |

    `Roti Tawar` dan `roti tawar` dihitung sebagai barang berbeda, sehingga support dan confidence turun. Ejaan yang jarang tidak mencapai batas support dan hilang dari hasil. Penurunan ini tidak memunculkan pesan galat, jadi mudah terlewat.

??? success "Jawaban Latihan 3"
    Jawaban bisa berbeda asal alasannya jelas. Salah satu pilihan: **selai di dekat rak roti**. Alasannya, pasangan ini muncul di 316 nota (support 0,105) dengan lift 4,5, dan baru 56% pembeli roti membeli selai, sehingga masih ada ruang untuk naik.

    Mi instan dan telur muncul di lebih banyak nota (353), tetapi lift-nya lebih kecil (2,5). Popok dan tisu lift-nya paling tinggi (8,2), tetapi notanya lebih sedikit (117).

    Untuk memastikan dampaknya, catat confidence roti → selai sebelum perubahan, ubah tata letak di satu cabang saja, lalu bandingkan dengan cabang yang tidak diubah pada periode yang sama.

## Ringkasan

- Seragamkan nama produk **sebelum** mencari aturan.
- FP-Growth membutuhkan satu baris per nota.
- Confidence tinggi bisa menipu jika produknya memang laris. Periksa **lift**.
- Pilih aturan yang cukup sering, lift-nya tinggi, dan bisa ditindaklanjuti.
- Aturan asosiasi menunjukkan kebersamaan, bukan sebab-akibat. Uji sebelum diterapkan luas.
