# Proyek 3: Segmentasi Pelanggan

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Angka bisa berbeda pada versi lain.

Teknik: RFM dan clustering. Bekal: [Bab 5](../bab/bab-05-pembersihan-data.md), [Bab 6](../bab/bab-06-transformasi-data.md), [Bab 7](../bab/bab-07-penggabungan-dan-ringkasan.md), dan [Bab 11](../bab/bab-11-clustering.md).

## Masalah

Sebuah toko mengirim promosi yang sama ke semua pelanggan. Pemiliknya ingin membagi pelanggan menjadi beberapa **kelompok** berdasarkan kebiasaan belanja, supaya tiap kelompok diperlakukan berbeda. Belum ada label kelompok, jadi ini tugas **clustering**.

Cara meringkas kebiasaan belanja yang umum dipakai adalah **RFM**:

| Ukuran | Arti | Cara menghitung di proyek ini |
|---|---|---|
| **Recency** | Seberapa baru belanja terakhir | Jumlah hari dari transaksi terakhir sampai 1 Januari 2026 (kecil = baru saja belanja) |
| **Frequency** | Seberapa sering | Jumlah transaksi selama 2025 |
| **Monetary** | Seberapa besar | Total belanja selama 2025, dalam ribu rupiah |

```mermaid
flowchart LR
    A["Transaksi"] --> B["Bersihkan"]
    B --> C["Hitung RFM"]
    C --> D["Logaritma dan Normalize"]
    D --> E["k-Means"]
    E --> F["Profil segmen"]
```

## Data

!!! warning "Data sintetis"
    Data proyek ini **dibuat oleh program** untuk latihan, bukan data pelanggan nyata. Data `Transactions` bawaan aplikasi tidak dipakai karena tidak punya kolom tanggal, sehingga Recency tidak bisa dihitung.

- Unduh [transaksi_toko.csv](../assets/data/transaksi_toko.csv): transaksi sepanjang 2025
- Program pembuatnya: [buat_data_transaksi.py](../assets/data/buat_data_transaksi.py). Sebaiknya dibaca setelah proyek selesai, karena di dalamnya ada kelompok yang sebenarnya.

| Atribut | Arti |
|---|---|
| `id_transaksi` | Nomor transaksi |
| `id_pelanggan` | Nomor pelanggan |
| `tanggal` | Tanggal transaksi |
| `total_belanja` | Nilai transaksi (ribu rupiah). Nilai negatif berarti retur |

### Mengimpor

1. Klik **Import Data**, pilih **My Computer**, lalu pilih `transaksi_toko.csv`.
2. Pastikan **Column Separator** = `Comma ","`.
3. Pada langkah kolom, pastikan `tanggal` bertipe *date* dengan **Date format** `yyyy-MM-dd`, dan `total_belanja` bertipe *integer*.

    ![Tipe kolom saat mengimpor transaksi](../assets/images/proyek-03/01-import-kolom.png)

4. Simpan sebagai `//Local Repository/data/transaksi_toko`.

Buka datanya, lalu lihat **Statistics**.

![Statistik data transaksi](../assets/images/proyek-03/02-statistik-transaksi.png)

Ada 3.160 baris. Nilai minimum `total_belanja` **negatif** (retur), dan sebagian `id_transaksi` muncul dua kali (tercatat ganda).

## Persiapan

Buat proses `p3-rfm`:

| No | Operator | Pengaturan | Alasan |
|---|---|---|---|
| 1 | **Retrieve** | `transaksi_toko` | |
| 2 | **Remove Duplicates** | bawaan (semua atribut) | Baris ganda membuat frekuensi dan total terlalu besar |
| 3 | **Filter Examples** | `total_belanja` > `0` | Retur bukan kunjungan belanja |
| 4 | **Generate Attributes** | `selisih_hari` (rumus di bawah) | Bahan untuk Recency |
| 5 | **Aggregate** | `group by` = `id_pelanggan`; `selisih_hari` = `minimum`, `id_transaksi` = `count`, `total_belanja` = `sum` | Satu baris per pelanggan |
| 6 | **Rename** | menjadi `recency`, `frequency`, `monetary` | Nama yang mudah dibaca |
| 7 | **Store** | `//Local Repository/data/p3-rfm` | Dipakai proses berikutnya |

Rumus `selisih_hari`:

```text
date_diff(tanggal, date_parse_str("2026-01-01T00:00:00Z"), DATE_UNIT_DAY)
```

Selisih **terkecil** milik seorang pelanggan adalah transaksi terakhirnya.

![Proses menghitung RFM](../assets/images/proyek-03/03-proses-rfm.png)

Jalankan. Hasilnya satu baris untuk tiap pelanggan.

![Tabel RFM](../assets/images/proyek-03/04-tabel-rfm.png)

| Tahap | Jumlah baris |
|---|---|
| Data mentah | 3.160 |
| Setelah hapus duplikat | 3.135 |
| Setelah buang retur | 3.115 |
| Setelah diringkas | 400 pelanggan |

!!! note "Penyederhanaan"
    Di sini retur hanya dibuang. Di toko sungguhan, nilai retur sebaiknya dikurangkan dari `monetary`.

### Menyiapkan untuk k-Means

Dua langkah tambahan dilakukan sebelum clustering:

- **Logaritma** pada Frequency dan Monetary. Sebagian kecil pelanggan belanja jauh lebih banyak daripada yang lain; logaritma merapatkan jarak di ujung atas.
- **Normalize** (`Z-transformation`), karena k-Means menghitung jarak. Tanpa ini, atribut dengan angka besar akan mendominasi.

Keduanya diuji pada bagian Latihan. Di sini tidak ada data uji, jadi urusan *data leakage* seperti pada model prediksi tidak berlaku.

## Model

### Memilih jumlah segmen

Buat proses `p3-elbow`:

1. **Retrieve** `p3-rfm`, lalu **Set Role** `id_pelanggan` = `id`.
2. **Generate Attributes**: `log_frequency` = `ln(frequency)` dan `log_monetary` = `ln(monetary)`.
3. **Select Attributes**: `type = exclude attributes`, `attribute filter type = a subset`, pilih `frequency` dan `monetary`.
4. **Normalize**: `method = Z-transformation`.
5. **Loop Parameters** berisi **k-Means**, **Cluster Distance Performance** (`main criterion = Davies Bouldin`), dan **Log**. Variasikan `k` dengan `Min = 2`, `Max = 8`, `Steps = 6`. Seed k-Means `1992`.
6. **Log to Data**.

Isi **Loop Parameters** dan **Log** sama persis dengan [Bab 11, Bagian B](../bab/bab-11-clustering.md).

![Proses memilih k](../assets/images/proyek-03/05-proses-elbow.png)

![Jarak dan Davies-Bouldin untuk k 2 sampai 8](../assets/images/proyek-03/06-tabel-elbow.png)

| `k` | Avg. within distance | Davies-Bouldin |
|---|---|---|
| 2 | 1,779 | 1,056 |
| 3 | 0,946 | 0,716 |
| **4** | **0,550** | **0,632** |
| 5 | 0,407 | 0,665 |
| 6 | 0,333 | 0,688 |
| 7 | 0,267 | 0,741 |
| 8 | 0,232 | 0,820 |

Penurunan jarak mulai melambat setelah `k = 4`, dan Davies-Bouldin juga paling kecil di sana. Dua ukuran ini sepakat, jadi dipilih **4 segmen**.

### Membentuk segmen

Buat proses `p3-segmen`:

1. **Retrieve** `p3-rfm` → **Set Role** `id_pelanggan` = `id` → **Multiply**.
2. Dari keluaran pertama Multiply: **Generate Attributes** → **Select Attributes** → **Normalize** (sama seperti di atas).
3. **k-Means**: `k = 4`, seed `1992`.
4. **Cluster Distance Performance**: `main criterion = Davies Bouldin`.
5. **Join**: port **left** dari keluaran kedua Multiply (nilai RFM asli), port **right** dari port **exa** milik Performance (label cluster). `join type = inner`, `use id attribute as key` dicentang.
6. **Aggregate**: `group by` = `cluster`; `recency` = `average`, `frequency` = `average`, `monetary` = `average`, dan `monetary` = `count`.
7. Sambungkan hasil **Aggregate** dan port **per** ke **res**.

![Proses segmentasi](../assets/images/proyek-03/07-proses-segmentasi.png)

**Join** diperlukan supaya profil dibaca dalam satuan asli (hari, kali, ribu rupiah), bukan angka hasil normalisasi.

## Evaluasi

![Profil rata-rata tiap segmen](../assets/images/proyek-03/08-profil-segmen.png)

![Ukuran kualitas cluster](../assets/images/proyek-03/09-performa-segmen.png)

Davies-Bouldin 0,632 (tanda negatif diabaikan, lihat [Bab 11](../bab/bab-11-clustering.md)).

| Cluster | Nama segmen | Pelanggan | Recency (hari) | Frequency | Monetary (ribu) | Porsi belanja |
|---|---|---|---|---|---|---|
| `cluster_2` | **Setia bernilai tinggi** | 59 | 16 | 20,2 | 10.150 | 60% |
| `cluster_3` | **Reguler** | 144 | 54 | 7,4 | 1.673 | 24% |
| `cluster_0` | **Lama tidak belanja** | 118 | 243 | 5,9 | 1.149 | 14% |
| `cluster_1` | **Baru atau jarang** | 79 | 32 | 2,0 | 294 | 2% |

Porsi belanja = jumlah pelanggan × rata-rata monetary, dibagi total seluruh segmen. Nama segmen **bukan** keluaran algoritma; kitalah yang memberikannya setelah membaca profil. Nomor cluster bisa berbeda di komputer lain atau dengan seed lain.

Karena datanya sintetis, hasil ini bisa dicocokkan dengan program pembuatnya: kelompok yang ditanam berjumlah 60, 140, 120, dan 80 pelanggan. Pada data nyata tidak ada kunci jawaban seperti itu.

## Rekomendasi

| Segmen | Tindakan | Ukuran keberhasilan |
|---|---|---|
| Setia bernilai tinggi | Jaga hubungan: layanan prioritas, akses awal produk baru. Tidak perlu diskon besar | Recency tetap rendah |
| Reguler | Dorong kunjungan lebih sering: program poin, paket hemat | Frequency naik |
| Baru atau jarang | Ajak belanja kedua dan ketiga: voucer dengan batas waktu | Persentase yang kembali belanja |
| Lama tidak belanja | Kampanye mengajak kembali, dengan biaya terbatas | Persentase yang belanja lagi |

Saran tambahan:

1. **59 pelanggan (sekitar 15%) menghasilkan 60% nilai belanja.** Kehilangan mereka berdampak paling besar.
2. Hitung ulang RFM dan segmennya secara berkala, misalnya tiap bulan, karena pelanggan berpindah segmen.
3. Uji tiap tindakan pada sebagian pelanggan dulu, lalu bandingkan dengan yang tidak diberi promosi.

## Kesalahan umum

| Gejala | Penyebab | Solusi |
|---|---|---|
| Segmen hanya berbeda pada Recency | Lupa **Normalize** | Pasang sebelum k-Means |
| `id_pelanggan` ikut dihitung sebagai jarak atau Join gagal | Belum diberi role `id` | Atur dengan **Set Role** |
| Frequency dan Monetary asli ikut dipakai k-Means | Belum dibuang setelah membuat logaritma | Periksa isian **Select Attributes** |
| `ln` menghasilkan nilai aneh atau kosong | Ada nilai nol atau negatif | Buang retur sebelum meringkas |
| Profil berisi angka kecil atau negatif | Meringkas data hasil Normalize | Gabungkan dulu dengan nilai asli lewat **Join** |

## Latihan

### Latihan 1 (mudah)

Toko hanya punya anggaran untuk satu program menjaga pelanggan. Segmen mana yang dipilih, dan angka apa yang mendukungnya?

### Latihan 2 (sedang)

Hapus **Normalize** dari `p3-segmen`, lalu jalankan. Apa yang berubah pada profil segmen, dan mengapa?

### Latihan 3 (menantang)

Kembalikan **Normalize**, tetapi hilangkan logaritma: buang **Generate Attributes** dan **Select Attributes**. Bandingkan segmennya. Mana yang lebih berguna untuk toko?

## Jawaban

??? success "Jawaban Latihan 1"
    **Setia bernilai tinggi**: hanya 59 dari 400 pelanggan, tetapi menyumbang sekitar 60% nilai belanja. Rata-rata belanjanya 10.150 ribu, sekitar enam kali segmen Reguler.

    Jawaban lain bisa diterima jika alasannya jelas, misalnya memilih segmen Lama tidak belanja karena jumlahnya besar (118 pelanggan).

??? success "Jawaban Latihan 2"
    | Cluster | Recency | Frequency | Monetary | Pelanggan |
    |---|---|---|---|---|
    | 0 | 276 | 5,8 | 1.140 | 71 |
    | 1 | 22 | 9,7 | 3.942 | 182 |
    | 2 | 192 | 5,9 | 1.158 | 49 |
    | 3 | 71 | 6,6 | 1.464 | 98 |

    Segmen kini hampir hanya dibedakan oleh **Recency**. Rentang Recency ratusan hari, sedangkan logaritma Frequency dan Monetary hanya beberapa satuan, sehingga Recency mendominasi perhitungan jarak. Pelanggan setia bercampur dengan yang biasa.

??? success "Jawaban Latihan 3"
    | Cluster | Recency | Frequency | Monetary | Pelanggan |
    |---|---|---|---|---|
    | 0 | 16 | 18,8 | 8.067 | 39 |
    | 1 | 242 | 5,9 | 1.147 | 120 |
    | 2 | 45 | 5,6 | 1.212 | 223 |
    | 3 | 15 | 24,2 | 15.345 | 18 |

    Pelanggan bernilai tinggi terpecah menjadi **dua** segmen, sedangkan pelanggan baru **melebur** dengan Reguler menjadi satu segmen besar. Tanpa logaritma, perbedaan di ujung atas Monetary terasa sangat besar bagi k-Means.

    Untuk tujuan toko, versi dengan logaritma lebih berguna karena memisahkan pelanggan baru, yang perlu perlakuan sendiri. Jika tujuannya mencari pelanggan paling bernilai untuk program khusus, versi tanpa logaritma juga masuk akal.

## Ringkasan

- **RFM** meringkas transaksi menjadi tiga ukuran per pelanggan.
- Bersihkan duplikat dan retur **sebelum** meringkas.
- Logaritma dan **Normalize** sangat memengaruhi bentuk segmen.
- Pilih `k` dari elbow dan Davies-Bouldin, lalu pastikan segmennya bisa dijelaskan dan ditindaklanjuti.
- Nama dan tindakan tiap segmen ditentukan oleh manusia.
