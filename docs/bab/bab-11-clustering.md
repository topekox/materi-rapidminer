# Bab 11: Clustering

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Nama operator, parameter, dan angka hasil bisa berbeda pada versi lain.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. membedakan clustering dari klasifikasi;
2. mengelompokkan data dengan **k-Means**, **DBSCAN**, dan **Agglomerative Clustering**;
3. membaca tabel centroid;
4. menilai cluster dengan **Cluster Distance Performance** dan Davies-Bouldin;
5. memilih jumlah cluster dengan metode elbow.

## Konsep

**Clustering** mengelompokkan baris yang mirip **tanpa label**. Klasifikasi belajar dari jawaban yang sudah ada, sedangkan clustering mencari kelompoknya sendiri. **Cluster** adalah satu kelompok hasil.

| Algoritma | Cara kerja singkat | Jumlah cluster |
|---|---|---|
| **k-Means** | Menaruh `k` pusat, memasukkan tiap baris ke pusat terdekat, lalu menggeser pusat sampai stabil | Ditentukan di awal |
| **DBSCAN** | Menyambung daerah yang padat. Baris di daerah sepi menjadi *noise* | Ditemukan sendiri |
| **Agglomerative** | Menggabungkan pasangan terdekat berulang kali sampai menjadi satu pohon | Dipilih saat memotong pohon |

Istilah lain:

- **Centroid:** pusat cluster, yaitu rata-rata seluruh anggotanya.
- **Noise:** baris yang tidak masuk cluster mana pun.
- **Avg. within centroid distance:** rata-rata kuadrat jarak baris ke centroid-nya. Makin kecil, cluster makin rapat.
- **Davies-Bouldin:** perbandingan antara lebar cluster dan jarak antar cluster. Makin kecil makin baik.

!!! warning "Nilai ditampilkan negatif"
    Jika parameter `maximize` tidak dicentang, **Cluster Distance Performance** mengalikan hasilnya dengan -1. `Davies Bouldin: -0.834` berarti indeksnya 0,834.

## Persiapan

- **Dataset:** `//Samples/data/Iris` (150 baris, atribut `a1` sampai `a4`). Kolom `label` dan `id` berperan khusus, sehingga tidak dipakai untuk mengelompokkan.
- **Extension:** tidak perlu memasang tambahan.
- **Bab prasyarat:** [Bab 6](bab-06-transformasi-data.md) untuk **Normalize** dan [Bab 7](bab-07-penggabungan-dan-ringkasan.md) untuk **Pivot**.

Label spesies sengaja tetap disimpan. Kita hanya melihatnya **setelah** clustering, untuk memeriksa hasil. Pada data nyata, label seperti ini biasanya tidak ada.

### Preprocessing yang diperlukan

| Langkah | Parameter | Alasan |
|---|---|---|
| **Normalize** | `method = Z-transformation` | k-Means, DBSCAN, dan Agglomerative memakai jarak. Atribut berentang lebar akan mendominasi |
| Tidak perlu **Select Attributes** | - | `label` dan `id` adalah atribut khusus yang diabaikan |
| Tidak perlu mengisi nilai kosong | - | Iris lengkap |
| Tidak perlu **Nominal to Numerical** | - | Semua atribut sudah angka |

Clustering di bab ini tidak memiliki data uji, sehingga **Normalize** boleh dipelajari dari seluruh data. Jika model kelak dipakai pada data baru, gunakan model preprocessing dari port `pre`, seperti pada [Bab 6](bab-06-transformasi-data.md).

Perlu atau tidaknya normalisasi bergantung pada data. Latihan 2 menunjukkannya.

## Langkah detail

### Bagian A: k-Means

**Langkah 1.** Buat proses baru, lalu tarik **Iris** dari `//Samples/data/` ke kanvas.

**Langkah 2.** Tambahkan **Normalize** dengan `method = Z-transformation`. Sambungkan `out` milik Iris ke `exa` milik Normalize.

**Langkah 3.** Tambahkan **k-Means**. Atur `k = 3`, `max runs = 10`, dan centang `determine good start values`. Sambungkan `exa` milik Normalize ke `exa` milik k-Means.

**Langkah 4.** Tambahkan **Cluster Distance Performance** dan atur `main criterion = Davies Bouldin`. Sambungkan dua port `clu` milik k-Means ke port `clu` dan `exa` yang sesuai pada Performance. Port atas membawa model, port bawah membawa data.

**Langkah 5.** Tambahkan **Pivot** untuk membandingkan cluster dengan spesies:

- `group by attributes = label`;
- `column grouping attribute = cluster`;
- `aggregation attributes`: `a1` dengan fungsi `count`.

Sambungkan `exa` milik Performance ke `inp` milik Pivot.

**Langkah 6.** Sambungkan `per` dan `clu` milik Performance serta `out` dan `ori` milik Pivot ke `res`.

![Proses k-Means dengan Normalize, Cluster Distance Performance, dan Pivot](../assets/images/bab-11/01-proses-kmeans.png)

**Langkah 7.** Simpan sebagai `bab-11-kmeans`, lalu klik **Run**.

### Membaca hasil k-Means

Data hasil memiliki kolom baru `cluster`.

![Data Iris dengan kolom cluster](../assets/images/bab-11/02-hasil-cluster.png)

Tab **ExampleSet (Pivot)** menyilangkan spesies dengan cluster. Tanda `?` berarti tidak ada baris.

![Tabel silang spesies dan cluster k-Means](../assets/images/bab-11/03-tabel-silang-kmeans.png)

| Spesies | `cluster_0` | `cluster_1` | `cluster_2` |
|---|---|---|---|
| Iris-setosa | 50 | 0 | 0 |
| Iris-versicolor | 0 | 39 | 11 |
| Iris-virginica | 0 | 17 | 33 |

Setosa terpisah sempurna. Versicolor dan virginica saling bercampur. Jika tiap cluster dianggap mewakili spesies terbanyaknya, 122 dari 150 baris cocok.

Nomor cluster hanya nama. `cluster_0` tidak berarti lebih baik atau lebih kecil daripada `cluster_1`.

Pada tab **Cluster Model**, buka **Centroid Table**.

![Tabel centroid tiga cluster](../assets/images/bab-11/04-tabel-centroid.png)

Nilainya dalam satuan z. Angka positif berarti di atas rata-rata data, angka negatif berarti di bawahnya.

| Cluster | Ciri |
|---|---|
| `cluster_0` | `a3` dan `a4` sangat rendah, `a2` tinggi |
| `cluster_1` | `a2` rendah, atribut lain sekitar rata-rata |
| `cluster_2` | `a1`, `a3`, dan `a4` tinggi |

Bagian **Plot** menampilkan centroid yang sama sebagai garis.

![Plot garis centroid](../assets/images/bab-11/05-plot-centroid.png)

Tab **PerformanceVector**, bagian **Description**, menampilkan ukuran kualitas.

![Ukuran kualitas cluster k-Means](../assets/images/bab-11/06-performa-kmeans.png)

Avg. within centroid distance bernilai 0,935 dan Davies-Bouldin 0,834 (tanda negatif diabaikan).

### Bagian B: Memilih `k` dengan metode elbow

Di dunia nyata jumlah kelompok tidak diketahui. Kita coba beberapa nilai `k`, lalu mencatat hasilnya.

**Langkah 8.** Buat proses baru berisi **Retrieve Iris**, **Normalize**, **Loop Parameters**, dan **Log to Data**. Sambungkan berurutan: port `out` milik Loop Parameters masuk ke `thr` milik Log to Data. Isi `log name = Log`, lalu sambungkan `exa` milik Log to Data ke `res`.

![Proses elbow dengan Loop Parameters dan Log to Data](../assets/images/bab-11/07-proses-elbow.png)

**Langkah 9.** Klik dua kali **Loop Parameters**. Di dalamnya, pasang **k-Means**, **Cluster Distance Performance**, dan **Log**. Sambungkan `inp` ke `exa` milik k-Means, kedua port `clu` ke Performance seperti Langkah 4, `per` milik Performance ke `thr` milik Log, lalu `thr` milik Log ke port `out` di batas kanan.

![Isi Loop Parameters](../assets/images/bab-11/09-isi-loop-parameters.png)

**Langkah 10.** Pada operator **Log**, klik **Edit List** dan isi tiga kolom.

| column name | Operator | Jenis | Nilai |
|---|---|---|---|
| `k` | Clustering | parameter | `k` |
| `avg_within_distance` | Performance | value | `avg_within_distance` |
| `DaviesBouldin` | Performance | value | `DaviesBouldin` |

![Daftar kolom Log](../assets/images/bab-11/10-kolom-log.png)

**Langkah 11.** Kembali ke proses utama. Pilih **Loop Parameters**, klik **Edit Parameter Settings**, pilih `Clustering.k`, lalu atur `Min = 2`, `Max = 8`, `Steps = 6`.

![Rentang k dari 2 sampai 8](../assets/images/bab-11/08-rentang-k.png)

**Langkah 12.** Klik **Run**. Hasilnya satu baris untuk tiap `k`. Nilai pada Log tidak diberi tanda negatif.

![Tabel hasil untuk k 2 sampai 8](../assets/images/bab-11/11-tabel-elbow.png)

| `k` | Avg. within distance | Davies-Bouldin |
|---|---|---|
| 2 | 1,482 | **0,598** |
| 3 | 0,935 | 0,834 |
| 4 | 0,759 | 0,874 |
| 5 | 0,603 | 0,939 |
| 6 | 0,531 | 1,049 |
| 7 | 0,512 | 0,797 |
| 8 | 0,454 | 0,783 |

**Langkah 13.** Buka **Visualizations**. Pilih `Plot type = Line`, `X-Axis column = k`, dan `Value columns = avg_within_distance`.

![Grafik elbow](../assets/images/bab-11/12-grafik-elbow.png)

Jarak selalu turun ketika `k` naik, jadi nilai terkecil bukan jawabannya. Cari **siku**, yaitu titik ketika penurunan mulai melambat. Di sini sikunya di `k = 3`.

Davies-Bouldin justru paling kecil pada `k = 2`. Kedua ukuran boleh berbeda pendapat. Putuskan dengan mempertimbangkan apakah cluster-nya berguna dan bisa dijelaskan.

### Bagian C: DBSCAN

**Langkah 14.** Buat proses baru: **Retrieve Iris**, **Normalize**, **DBSCAN**, **Pivot** (diatur seperti Langkah 5). Sambungkan Iris ke Normalize, lalu ke DBSCAN. Atur `epsilon = 0.6`. Klik **Show advanced parameters**, lalu atur `minimal points = 5`.

- `epsilon`: radius lingkungan sebuah baris.
- `minimal points`: jumlah baris minimum agar lingkungan disebut padat.

Sambungkan `exa` milik DBSCAN ke Pivot, serta `mod` milik DBSCAN dan `out` milik Pivot ke `res`.

![Proses DBSCAN](../assets/images/bab-11/13-proses-dbscan.png)

!!! note "Ada dua operator DBSCAN"
    Pakai **DBSCAN**. Operator **DBSCAN (Deprecated)** adalah versi lama dan tidak disarankan.

**Langkah 15.** Klik **Run**.

![Tabel silang DBSCAN](../assets/images/bab-11/14-tabel-silang-dbscan.png)

| Spesies | Noise | `cluster_0` | `cluster_1` |
|---|---|---|---|
| Iris-setosa | 6 | 44 | 0 |
| Iris-versicolor | 13 | 0 | 37 |
| Iris-virginica | 21 | 0 | 29 |

DBSCAN hanya menemukan dua cluster. Versicolor dan virginica membentuk satu daerah padat tanpa celah. Sebanyak 40 baris dianggap noise.

### Bagian D: Agglomerative Clustering

**Langkah 16.** Buat proses baru: **Retrieve Iris**, **Normalize**, **Agglomerative Clustering**, **Flatten Clustering**, **Pivot**. Sambungkan Iris ke Normalize, lalu `exa` milik Normalize ke Agglomerative Clustering. Atur Pivot seperti Langkah 5.

**Langkah 17.** Atur `mode = AverageLink`. Artinya jarak dua cluster adalah rata-rata jarak semua pasangan anggotanya.

**Langkah 18.** Sambungkan `clu` ke `hie` dan `exa` ke `exa` pada **Flatten Clustering**. Atur `number of clusters = 3`, lalu sambungkan `exa` hasilnya ke **Pivot**, dan `out` milik Pivot ke `res`.

![Proses Agglomerative Clustering](../assets/images/bab-11/15-proses-agglomerative.png)

**Langkah 19.** Klik **Run**.

![Tabel silang Agglomerative](../assets/images/bab-11/16-tabel-silang-agglomerative.png)

| Spesies | `cluster_0` | `cluster_1` | `cluster_2` |
|---|---|---|---|
| Iris-setosa | 50 | 0 | 0 |
| Iris-versicolor | 0 | 50 | 0 |
| Iris-virginica | 0 | 47 | 3 |

Walau diminta tiga cluster, hampir semua versicolor dan virginica tetap menyatu. Cluster ketiga hanya berisi tiga baris.

## Contoh: Membandingkan tiga algoritma

Kasus: seorang peneliti ingin tahu apakah ukuran bunga membentuk kelompok alami.

| Algoritma | Cluster terbentuk | Noise | Temuan |
|---|---|---|---|
| k-Means (`k = 3`) | 50, 56, 44 | 0 | Tiga kelompok yang cukup seimbang |
| DBSCAN (0,6 dan 5) | 44, 66 | 40 | Dua daerah padat |
| Agglomerative (AverageLink) | 50, 97, 3 | 0 | Dua kelompok besar dan sisa kecil |

```mermaid
flowchart TD
    A["Siapkan data dan Normalize"] --> B{"Jumlah kelompok diketahui?"}
    B -- "ya" --> C["k-Means"]
    B -- "tidak" --> D["Elbow, DBSCAN, atau Agglomerative"]
    C --> E["Baca centroid dan ukuran cluster"]
    D --> E
    E --> F["Beri nama kelompok sesuai cirinya"]
```

**Cara membacanya:** ketiganya sepakat bahwa setosa adalah kelompok tersendiri. Pemisahan versicolor dan virginica hanya muncul pada k-Means, sehingga batas keduanya perlu dianggap lemah. Tidak ada satu algoritma yang selalu paling benar.

## Kesalahan umum

| Masalah | Penyebab | Cara mengatasi |
|---|---|---|
| Nilai Davies-Bouldin negatif | `maximize` tidak dicentang | Abaikan tanda negatifnya |
| Memilih `k` dengan jarak terkecil | Jarak selalu turun saat `k` naik | Cari siku pada grafik |
| `cluster_0` dianggap sama dengan spesies pertama | Nomor cluster hanya nama | Periksa isi tiap cluster |
| DBSCAN menghasilkan banyak noise | `epsilon` terlalu kecil | Naikkan `epsilon` bertahap |
| Label ikut dipakai mengelompokkan | Role `label` sudah dilepas | Biarkan role khusus, atau buang dengan **Select Attributes** |
| Parameter `minimal points` tidak terlihat | Termasuk parameter lanjutan | Klik **Show advanced parameters** |

## Latihan

### Latihan 1 (mudah): Dua cluster

Ubah k-Means menjadi `k = 2`. Spesies apa yang terpisah, dan bagaimana ukuran kualitasnya dibanding `k = 3`?

### Latihan 2 (sedang): Tanpa normalisasi

Jalankan k-Means `k = 3` tanpa **Normalize**. Bandingkan tabel silangnya. Mengapa hasilnya berbeda?

### Latihan 3 (menantang): Menyetel DBSCAN

Naikkan `epsilon` menjadi `1.0`. Apa yang terjadi pada noise dan jumlah cluster? Apa kesimpulan Anda?

## Jawaban

??? success "Jawaban Latihan 1"
    ![Tabel silang k = 2](../assets/images/bab-11/17-latihan-tabel-k2.png)

    Setosa (50 baris) terpisah dari 100 baris versicolor dan virginica.

    ![Ukuran kualitas k = 2](../assets/images/bab-11/18-latihan-performa-k2.png)

    | `k` | Avg. within distance | Davies-Bouldin |
    |---|---|---|
    | 2 | 1,482 | 0,598 |
    | 3 | 0,935 | 0,834 |

    Menurut Davies-Bouldin, `k = 2` lebih baik. Jaraknya lebih besar karena tiap cluster lebih lebar.

??? success "Jawaban Latihan 2"
    Hapus **Normalize**, lalu sambungkan Iris langsung ke k-Means.

    ![Tabel silang tanpa Normalize](../assets/images/bab-11/19-latihan-tanpa-normalize.png)

    | Spesies | `cluster_0` | `cluster_1` | `cluster_2` |
    |---|---|---|---|
    | Iris-setosa | 0 | 50 | 0 |
    | Iris-versicolor | 3 | 0 | 47 |
    | Iris-virginica | 36 | 0 | 14 |

    Yang cocok menjadi 133 baris, lebih banyak daripada 122 dengan normalisasi. Satuan keempat atribut Iris sama, dan `a3` serta `a4` paling membedakan spesies. Normalisasi memberi bobot sama pada semua atribut, termasuk yang kurang membedakan.

    Jangan simpulkan bahwa normalisasi tidak perlu. Jika satuan atribut berbeda, misalnya umur dan pendapatan, normalisasi hampir selalu diperlukan. Selain itu, pada data tanpa label Anda tidak bisa memeriksa kecocokan seperti ini. Jarak sebelum dan sesudah normalisasi juga tidak bisa dibandingkan karena skalanya berbeda.

??? success "Jawaban Latihan 3"
    ![Tabel silang DBSCAN dengan epsilon 1.0](../assets/images/bab-11/20-latihan-dbscan-eps.png)

    | Spesies | Noise | `cluster_0` | `cluster_1` |
    |---|---|---|---|
    | Iris-setosa | 2 | 48 | 0 |
    | Iris-versicolor | 1 | 0 | 49 |
    | Iris-virginica | 5 | 0 | 45 |

    Noise turun dari 40 menjadi 8, tetapi cluster tetap dua. Radius yang lebih besar memasukkan baris pinggiran, bukan memisahkan daerah yang menyatu. Untuk memisahkan versicolor dan virginica, DBSCAN butuh celah kepadatan di antara keduanya.

## Ringkasan

- Clustering mengelompokkan baris tanpa label.
- k-Means butuh `k`, DBSCAN menemukan sendiri dan menandai noise, Agglomerative membentuk pohon.
- Algoritma berbasis jarak umumnya memerlukan normalisasi, tetapi periksa dampaknya.
- Elbow dan Davies-Bouldin membantu memilih `k`, bukan memutuskannya sendirian.
- Cluster baru berguna jika cirinya bisa dijelaskan.

Di [Bab 12](bab-12-association-rules.md), Anda akan mempelajari association rules.
