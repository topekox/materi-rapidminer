# Bab 4: Eksplorasi Data

!!! info "Versi yang dipakai"
    Langkah dan screenshot di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Nama menu dan jenis grafik bisa berbeda pada versi lain.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. membaca ringkasan atribut di tab **Statistics**;
2. membuat **histogram** dan **scatter plot** di tab **Visualizations**;
3. mewarnai grafik menurut kelas untuk mencari atribut pembeda;
4. menghitung hubungan antaratribut dengan operator **Correlation Matrix**;
5. menyimpulkan atribut mana yang paling berguna untuk membedakan spesies Iris.

## Konsep

### Apa itu eksplorasi data?

**Eksplorasi data** adalah memeriksa data sebelum membuat model. Pada kerangka CRISP-DM dari [Bab 1](bab-01-pengenalan-data-mining.md), ini bagian dari tahap *Data Understanding*.

Tiga pertanyaan yang dicari jawabannya:

- Bagaimana sebaran nilai setiap atribut?
- Atribut mana yang nilainya berbeda antarkelas?
- Atribut mana yang membawa informasi yang mirip?

```mermaid
flowchart LR
    A["Statistics: ringkasan angka"] --> B["Histogram: sebaran satu atribut"]
    B --> C["Scatter plot: dua atribut"]
    C --> D["Correlation Matrix: semua pasangan"]
```

### Istilah

| Istilah | Arti |
|---|---|
| **Average** | Rata-rata nilai |
| **Deviation** | Simpangan baku, yaitu seberapa jauh nilai tersebar dari rata-rata. Makin besar, makin beragam |
| **Histogram** | Grafik batang yang menghitung banyaknya nilai pada tiap rentang |
| **Bin** | Satu rentang pada histogram |
| **Scatter plot** | Grafik titik. Satu titik mewakili satu example, posisinya ditentukan dua atribut |
| **Korelasi** | Angka dari -1 sampai 1 yang mengukur seberapa kuat dua atribut berubah mengikuti garis lurus |

### Membaca angka korelasi

| Nilai | Artinya |
|---|---|
| Mendekati **1** | Jika satu atribut naik, atribut lainnya cenderung ikut naik |
| Mendekati **-1** | Jika satu atribut naik, atribut lainnya cenderung turun |
| Mendekati **0** | Tidak ada hubungan garis lurus yang jelas |

!!! warning "Korelasi bukan sebab-akibat"
    Dua atribut yang berkorelasi tinggi belum tentu saling menyebabkan. Korelasi hanya menyatakan bahwa keduanya berubah bersama.

## Persiapan

- **Dataset:** `//Samples/data/Iris`, berisi 150 bunga dari tiga spesies dengan empat atribut angka, `a1` sampai `a4`.
- **Extension:** tidak ada.
- **Bab prasyarat:** [Bab 2](bab-02-mengenal-rapidminer.md) untuk menyusun proses, dan [Bab 3](bab-03-mengelola-data.md) untuk tipe data dan role.

## Langkah detail

### Bagian A: Membaca Statistics

**Langkah 1.** Pada panel **Repository**, buka **Samples**, lalu **data**, lalu klik dua kali **Iris**.

![Data Iris di Results View dengan kolom id, label, dan a1 sampai a4](../assets/images/bab-04/01-data-iris.png)

**Langkah 2.** Klik **Statistics** di sisi kiri.

![Statistik enam atribut Iris dengan nilai minimum, maksimum, dan rata-rata](../assets/images/bab-04/02-statistik-iris.png)

Tidak ada *missing value*. Atribut `a3` memiliki rentang paling lebar, dari 1 sampai 6,9.

**Langkah 3.** Klik panah di kiri atribut **a3**.

![Rincian atribut a3 dengan histogram kecil yang memiliki dua kelompok](../assets/images/bab-04/03-histogram-a3.png)

Selain rata-rata (3,759), muncul **Deviation** (1,764) dan histogram kecil. Histogramnya memperlihatkan dua kelompok yang terpisah oleh celah.

!!! tip "Rata-rata bisa menipu"
    Rata-rata `a3` adalah 3,759, padahal hampir tidak ada bunga dengan nilai di sekitar 2,5 dan sangat sedikit di sekitar 3. Lihat juga grafiknya, jangan hanya rata-ratanya.

### Bagian B: Histogram

**Langkah 4.** Klik **Open visualizations** di bawah histogram kecil.

![Histogram a3 berukuran besar di tab Visualizations](../assets/images/bab-04/04-histogram-visualisasi.png)

Panel di kiri grafik mengatur tampilannya:

| Pengaturan | Nilai | Arti |
|---|---|---|
| **Plot type** | `Histogram` | Jenis grafik |
| **Value column** | `a3` | Atribut yang digambar |
| **Color** | `-` | Belum diwarnai |
| **Number of Bins** | `10` | Banyaknya rentang |

**Langkah 5.** Pada **Color**, klik tanda panah, lalu pilih `label`.

![Histogram a3 berwarna menurut tiga spesies](../assets/images/bab-04/05-histogram-a3-per-kelas.png)

Sekarang polanya jelas:

- **Iris-setosa** (biru) berdiri sendiri di nilai kecil.
- **Iris-versicolor** (hijau) dan **Iris-virginica** (jingga) berdekatan, dengan sebagian nilai yang tumpang tindih.

**Langkah 6.** Ganti **Value column** menjadi `a2`.

![Histogram a2 dengan tiga warna yang saling menutupi](../assets/images/bab-04/06-histogram-a2-per-kelas.png)

Ketiga warna menumpuk. Mengetahui nilai `a2` saja hampir tidak cukup untuk menebak spesies. Jadi `a3` jauh lebih berguna daripada `a2`.

!!! note "Batang saling menutupi"
    Batang warna yang digambar belakangan menutupi batang di belakangnya. Karena itu, jangan membaca tinggi batang yang tertutup sebagai nol.

### Bagian C: Scatter plot

**Langkah 7.** Klik **Plot type** untuk melihat pilihan grafik.

![Daftar jenis grafik, antara lain Scatter, Histogram, Boxplot, dan Heatmap](../assets/images/bab-04/07-pilihan-jenis-grafik.png)

**Langkah 8.** Pilih **Scatter / Bubble**.

**Langkah 9.** Pada **X-Axis column**, pilih `a3`.

**Langkah 10.** Klik tombol di bawah **Value columns**. Pada jendela yang muncul, klik dua kali atribut yang sedang terpilih (`a2`) untuk mengeluarkannya, lalu klik dua kali `a4` untuk memasukkannya.

![Jendela Select Attributes dengan a4 pada daftar Selected Attributes](../assets/images/bab-04/08-pilih-atribut-y.png)

**Langkah 11.** Klik **Apply**, lalu pada **Color** pilih `label`.

![Scatter plot a3 lawan a4 dengan tiga kelompok warna](../assets/images/bab-04/09-scatter-a3-a4.png)

Ketiga spesies membentuk tiga kelompok. Setosa terpisah jauh, sedangkan versicolor dan virginica hanya bercampur sedikit di perbatasannya.

**Langkah 12.** Sebagai pembanding, ganti **X-Axis column** menjadi `a1` dan **Value column** menjadi `a2`.

![Scatter plot a1 lawan a2 dengan versicolor dan virginica bercampur](../assets/images/bab-04/10-scatter-a1-a2.png)

Setosa masih terlihat terpisah, tetapi versicolor dan virginica bercampur di banyak tempat.

### Bagian D: Correlation Matrix

**Langkah 13.** Klik **Design**, buat proses baru, lalu pilih **Blank Process**.

**Langkah 14.** Tarik **Iris** dari `//Samples/data/` ke kanvas.

**Langkah 15.** Cari `correlation matrix` di panel **Operators**, lalu tarik **Correlation Matrix** ke kanvas.

**Langkah 16.** Sambungkan `out` pada **Retrieve Iris** ke `exa` pada **Correlation Matrix**.

**Langkah 17.** Sambungkan `mat` pada **Correlation Matrix** ke `res`.

![Retrieve Iris tersambung ke Correlation Matrix, port mat ke res](../assets/images/bab-04/11-proses-correlation-matrix.png)

Biarkan parameternya sesuai bawaan:

| Parameter | Nilai | Arti |
|---|---|---|
| `attribute filter type` | `all attributes` | Semua atribut reguler dihitung |
| `also apply to special attributes` | tidak dicentang | `id` dan `label` tidak ikut |
| `squared correlation` | tidak dicentang | Tanda positif dan negatif tetap terlihat |

!!! note "Port pada Correlation Matrix"
    `mat` mengeluarkan matriks korelasi, `wei` mengeluarkan bobot atribut, dan `exa` meneruskan datanya. Di bab ini hanya `mat` yang dipakai.

**Langkah 18.** Simpan proses di folder `processes` dengan nama `bab-04-korelasi`.

**Langkah 19.** Klik **Run**.

![Tabel matriks korelasi empat atribut Iris](../assets/images/bab-04/12-hasil-matriks-korelasi.png)

**Langkah 20.** Klik **Matrix Visualization** di sisi kiri.

![Peta warna matriks korelasi, merah untuk korelasi tinggi](../assets/images/bab-04/13-visualisasi-matriks-korelasi.png)

Warna merah berarti korelasi mendekati 1, dan biru berarti mendekati -1.

## Contoh: Mencari atribut pembeda spesies Iris

Kasus: seorang peneliti hanya sempat mengukur dua dari empat ukuran bunga di lapangan. Ukuran mana yang sebaiknya dipilih?

```mermaid
flowchart LR
    A["Histogram per kelas"] --> B["Calon: a3 dan a4"]
    B --> C["Scatter plot: cek pemisahan"]
    C --> D["Correlation Matrix: cek kemiripan"]
    D --> E["Kesimpulan"]
```

Matriks korelasi hasil proses `bab-04-korelasi`:

| | `a1` | `a2` | `a3` | `a4` |
|---|---|---|---|---|
| **`a1`** | 1 | -0,109 | 0,872 | 0,818 |
| **`a2`** | -0,109 | 1 | -0,421 | -0,357 |
| **`a3`** | 0,872 | -0,421 | 1 | 0,963 |
| **`a4`** | 0,818 | -0,357 | 0,963 | 1 |

**Cara membacanya:**

- **`a3` dan `a4` berkorelasi 0,963.** Keduanya naik bersama hampir mengikuti garis lurus, sehingga informasinya banyak yang sama.
- **`a1` juga berkorelasi kuat dengan `a3` (0,872).**
- **`a2` paling berbeda dari yang lain**, tetapi histogramnya menunjukkan ia lemah dalam membedakan spesies. Berbeda belum tentu berguna.
- **Diagonal selalu 1**, karena setiap atribut berkorelasi sempurna dengan dirinya sendiri.

**Kesimpulan:** `a3` dan `a4` memisahkan spesies paling jelas. Jika hanya boleh mengukur dua, pilih keduanya. Karena informasinya mirip, satu di antaranya pun sudah memberi gambaran yang baik.

!!! note "Kesimpulan ini masih dugaan"
    Grafik memberi petunjuk, bukan bukti bahwa model akan akurat. Akurasi baru bisa diukur setelah model dibuat dan diuji di Bab 8 dan 9. Cara memilih atribut secara otomatis dibahas di Bab 15.

!!! note "Arti a1 sampai a4"
    Dataset contoh ini tidak menyertakan nama asli atributnya. Pada data Iris yang umum dikenal, urutannya adalah panjang sepal, lebar sepal, panjang petal, dan lebar petal, dalam sentimeter.

## Kesalahan umum

| Masalah | Penyebab | Cara mengatasi |
|---|---|---|
| Grafik hanya satu warna | **Color** belum diisi | Pilih `label` pada **Color** |
| Scatter plot hanya menampilkan deretan titik menurut nomor baris | **X-Axis column** masih `-` | Pilih atribut untuk sumbu X |
| Pilihan **Value column** berupa tombol, bukan daftar | Grafik itu bisa menerima beberapa kolom sekaligus | Klik tombolnya, lalu pindahkan atribut yang diinginkan |
| `label` tidak muncul di matriks korelasi | Ia special attribute dan berupa kategori | Ini wajar. Gunakan grafik berwarna untuk membandingkan antarkelas |
| Hasil korelasi tidak muncul | Yang tersambung bukan port `mat` | Sambungkan `mat` ke `res` |
| Muncul operator yang tidak diinginkan setelah mencari | ++enter++ ditekan saat operator lain masih terpilih di daftar | Hapus dengan ++backspace++ |

## Latihan

### Latihan 1 (mudah): Profil atribut a4

1. Berapa nilai minimum, maksimum, rata-rata, dan *Deviation* dari `a4`?
2. Buat histogram `a4` yang diwarnai menurut `label`. Spesies mana yang terpisah sepenuhnya?

### Latihan 2 (sedang): Membandingkan pasangan atribut

Perhatikan scatter plot `a1` lawan `a2` dan `a3` lawan `a4`.

1. Pasangan mana yang lebih baik untuk membedakan spesies? Jelaskan.
2. Spesies mana yang paling sulit dibedakan?
3. Korelasi `a3` dan `a4` adalah 0,963. Apa artinya jika Anda ingin mengurangi jumlah atribut?

### Latihan 3 (menantang): Menyusun aturan dari data

Gunakan operator **Aggregate** untuk mencari nilai minimum dan maksimum `a3` dan `a4` pada tiap spesies. Lalu jawab:

1. Buat satu aturan sederhana yang mengenali **Iris-setosa** tanpa salah.
2. Pada rentang berapa versicolor dan virginica tumpang tindih?
3. Mungkinkah membuat aturan satu atribut yang memisahkan versicolor dan virginica tanpa salah?

## Jawaban

??? success "Jawaban Latihan 1"
    **Langkah:**

    1. Buka **Iris**, klik **Statistics**, lalu klik panah di kiri **a4**.

        ![Rincian statistik a3 dan a4](../assets/images/bab-04/18-latihan-statistik-a4.png)

    2. Klik **Visualizations**, pilih **Histogram**, isi **Value column** dengan `a4` dan **Color** dengan `label`.

        ![Histogram a4 berwarna menurut spesies](../assets/images/bab-04/14-latihan-histogram-a4.png)

    **Hasil:**

    1. Minimum **0,1**, maksimum **2,5**, rata-rata **1,199**, dan *Deviation* **0,763**.
    2. **Iris-setosa** terpisah sepenuhnya. Semua nilainya lebih kecil daripada nilai dua spesies lain.

??? success "Jawaban Latihan 2"
    1. **`a3` dan `a4`.** Ketiga spesies membentuk kelompok yang hampir terpisah. Pada `a1` dan `a2`, versicolor dan virginica bercampur.
    2. **Iris-versicolor dan Iris-virginica.**
    3. Keduanya membawa informasi yang banyak sama, sehingga salah satu berpeluang dibuang tanpa banyak kehilangan informasi. Peluang itu tetap perlu diuji dengan membandingkan hasil model, seperti di Bab 15.

??? success "Jawaban Latihan 3"
    **Langkah:**

    1. Buat proses baru, tarik **Iris** ke kanvas.
    2. Cari `aggregate`, lalu tarik **Aggregate** ke kanvas.
    3. Sambungkan `out` ke `exa`, lalu `exa` di sisi kanan **Aggregate** ke `res`.
    4. Klik **Edit List (0)...** pada `aggregation attributes`, tambahkan tiga baris dengan **Add Entry**, lalu isi empat baris berikut.

        ![Daftar agregasi minimum dan maksimum untuk a3 dan a4](../assets/images/bab-04/15-latihan-daftar-agregasi.png)

    5. Klik **Apply**.
    6. Klik **Select Attributes...** pada `group by attributes`, pindahkan `label` ke daftar kanan, lalu klik **Apply**.

        ![Proses Retrieve Iris dan Aggregate](../assets/images/bab-04/16-latihan-proses-aggregate.png)

    7. Klik **Run**.

        ![Hasil Aggregate berupa tiga baris, satu per spesies](../assets/images/bab-04/17-latihan-hasil-aggregate.png)

    **Hasil:**

    | Spesies | Min `a3` | Max `a3` | Min `a4` | Max `a4` |
    |---|---|---|---|---|
    | Iris-setosa | 1 | 1,9 | 0,1 | 0,6 |
    | Iris-versicolor | 3 | 5,1 | 1 | 1,8 |
    | Iris-virginica | 4,5 | 6,9 | 1,4 | 2,5 |

    1. **Jika `a3` < 2,5, maka Iris-setosa.** Nilai `a3` terbesar pada setosa 1,9, sedangkan nilai terkecil pada spesies lain 3. Aturan ini benar untuk ke-50 setosa dan tidak menangkap spesies lain.
    2. Pada `a3` antara **4,5 dan 5,1**, dan pada `a4` antara **1,4 dan 1,8**.
    3. **Tidak**, baik dengan `a3` maupun `a4` saja, karena rentang keduanya tumpang tindih. Atribut `a1` dan `a2` juga bercampur, terlihat pada scatter plot di Langkah 12.

    Operator **Aggregate** dibahas lebih lengkap di Bab 7.

## Ringkasan

- **Statistics** memberi ringkasan cepat: rentang, rata-rata, simpangan baku, dan *missing value*.
- **Histogram** menunjukkan sebaran satu atribut, sedangkan **scatter plot** menunjukkan hubungan dua atribut.
- Mewarnai grafik menurut `label` memperlihatkan atribut mana yang membedakan kelas.
- **Correlation Matrix** mengukur kemiripan antaratribut angka.
- Pada data Iris, `a3` dan `a4` paling jelas membedakan spesies, dan keduanya berkorelasi 0,963.
- Setosa mudah dipisahkan, sedangkan versicolor dan virginica tumpang tindih.

Bagian 1 selesai. Di [Bab 5](bab-05-pembersihan-data.md), Anda akan membersihkan data yang kosong, ganda, dan menyimpang.
