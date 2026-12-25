# Bab 5: Pembersihan Data

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Nama operator dan parameter bisa berbeda pada versi lain.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. menemukan *missing value* dan memutuskan cara menanganinya;
2. mengisi nilai kosong dengan **Replace Missing Values** dan **Impute Missing Values**;
3. menyeragamkan nilai dengan **Map** dan **Replace**;
4. menghapus baris ganda dengan **Remove Duplicates** tanpa membuang data yang sah;
5. menandai data menyimpang dengan **Detect Outlier (Distances)**.

## Konsep

### Mengapa data perlu dibersihkan?

Banyak algoritma tidak bisa bekerja dengan nilai kosong, dan nilai yang salah menghasilkan model yang salah. Pada CRISP-DM, pembersihan data termasuk tahap *Data Preparation*.

```mermaid
flowchart LR
    A["Periksa Statistics"] --> B["Isi nilai kosong"]
    B --> C["Seragamkan nilai"]
    C --> D["Hapus baris ganda"]
    D --> E["Periksa outlier"]
```

### Istilah

| Istilah | Arti |
|---|---|
| **Missing value** | Nilai yang kosong. Ditampilkan sebagai `?` |
| **Imputasi** | Mengisi nilai kosong dengan nilai perkiraan |
| **Duplikat** | Baris yang nilainya sama pada atribut yang dibandingkan |
| **Outlier** | Baris yang letaknya jauh dari baris-baris lain |
| **Regular expression** | Pola untuk mencocokkan teks. `[./]` berarti "karakter titik atau garis miring" |

## Persiapan

- **Dataset:** `//Samples/data/Titanic`, berisi 1.309 penumpang dengan 12 atribut.
- **Extension:** tidak ada.
- **Bab prasyarat:** [Bab 3](bab-03-mengelola-data.md) untuk tipe data, dan [Bab 4](bab-04-eksplorasi-data.md) untuk tab **Statistics** dan **Visualizations**.

## Langkah detail

### Bagian A: Memeriksa data

**Langkah 1.** Pada panel **Repository**, buka **Samples**, lalu **data**, lalu klik dua kali **Titanic**.

![Tabel data Titanic dengan beberapa sel berisi tanda tanya](../assets/images/bab-05/01-data-titanic.png)

Tanda `?` berarti nilainya kosong.

**Langkah 2.** Klik **Statistics**, lalu perhatikan kolom **Missing**.

![Statistik Titanic dengan jumlah nilai kosong per atribut](../assets/images/bab-05/02-statistik-titanic.png)

| Atribut | Kosong | Persentase | Keputusan di bab ini |
|---|---|---|---|
| `Cabin` | 1.014 | 77,5% | Dibiarkan, terlalu banyak yang kosong untuk diisi |
| `Life Boat` | 823 | 62,9% | Dibiarkan |
| `Age` | 263 | 20,1% | Diisi rata-rata |
| `Port of Embarkation` | 2 | 0,2% | Diisi nilai terbanyak |
| `Passenger Fare` | 1 | 0,1% | Diisi rata-rata |

!!! warning "Life Boat jangan dipakai untuk memprediksi keselamatan"
    Nomor sekoci baru diketahui setelah kejadian, sehingga membocorkan jawaban. Di Bab 8, atribut ini perlu dibuang.

### Bagian B: Mengisi nilai kosong

**Langkah 3.** Klik **Design**, buat proses baru, lalu pilih **Blank Process**.

**Langkah 4.** Tarik **Titanic** dari `//Samples/data/` ke kanvas.

**Langkah 5.** Cari `replace missing values` di panel **Operators**, lalu tarik **Replace Missing Values** ke kanvas.

**Langkah 6.** Sambungkan `out` pada **Retrieve Titanic** ke `exa` pada **Replace Missing Values**.

**Langkah 7.** Atur parameternya:

| Parameter | Nilai |
|---|---|
| `attribute filter type` | `subset` |
| `default` | `average` |

![Replace Missing Values dengan filter subset dan default average](../assets/images/bab-05/03-proses-replace-missing.png)

!!! note "Screenshot memperlihatkan proses lengkap"
    Screenshot di Bagian B diambil setelah semua operator terpasang. Operator **Map**, **Replace**, dan **Remove Duplicates** Anda tambahkan pada langkah berikutnya.

**Langkah 8.** Klik **Select Attributes...**, pindahkan `Age`, `Passenger Fare`, dan `Port of Embarkation` ke daftar kanan, lalu klik **Apply**.

![Tiga atribut terpilih pada jendela Select Attributes](../assets/images/bab-05/04-pilih-atribut-missing.png)

Untuk atribut angka, `average` berarti rata-rata. Untuk atribut kategori seperti `Port of Embarkation`, nilai yang dipakai adalah yang **paling sering muncul**.

### Bagian C: Menyeragamkan nilai

**Map** mengganti nilai utuh dengan nilai lain. **Replace** mengganti sebagian teks yang cocok dengan sebuah pola.

**Langkah 9.** Tambahkan **Map**, lalu sambungkan `exa` keluaran **Replace Missing Values** ke `exa` pada **Map**.

**Langkah 10.** Atur `attribute filter type` ke `single` dan `attribute` ke `Sex`.

![Parameter operator Map](../assets/images/bab-05/05-parameter-map.png)

**Langkah 11.** Klik **Edit List** pada `value mappings`, tambahkan dua baris dengan **Add Entry**, lalu klik **Apply**.

| old values | new value |
|---|---|
| `Male` | `Laki-laki` |
| `Female` | `Perempuan` |

![Daftar pemetaan Male menjadi Laki-laki dan Female menjadi Perempuan](../assets/images/bab-05/06-daftar-pemetaan.png)

**Langkah 12.** Tambahkan **Replace**, lalu sambungkan `exa` keluaran **Map** ke `exa` pada **Replace**.

**Langkah 13.** Atur parameternya untuk menghapus titik dan garis miring pada nomor tiket:

| Parameter | Nilai |
|---|---|
| `attribute filter type` | `single` |
| `attribute` | `Ticket Number` |
| `replace what` | `[./]` |
| `replace by` | dikosongkan |

![Parameter operator Replace pada Ticket Number](../assets/images/bab-05/07-parameter-replace.png)

Dengan begitu, penulisan seperti `CA.` dan `CA` menjadi sama.

### Bagian D: Menghapus baris ganda

**Langkah 14.** Tambahkan **Remove Duplicates**, lalu sambungkan `exa` keluaran **Replace** ke `exa` pada **Remove Duplicates**.

**Langkah 15.** Biarkan `attribute filter type` bernilai `all`. Dua baris dianggap ganda hanya jika **semua** atributnya sama.

![Parameter Remove Duplicates dengan filter all](../assets/images/bab-05/08-parameter-remove-duplicates.png)

**Langkah 16.** Sambungkan `exa` keluaran **Remove Duplicates** ke `res`, simpan proses dengan nama `bab-05-pembersihan`, lalu klik **Run**.

![Data Titanic setelah dibersihkan](../assets/images/bab-05/09-hasil-pembersihan-data.png)

Jenis kelamin sudah berbahasa Indonesia, dan umur baris ke-16 yang tadinya kosong kini 29,881. Atribut yang diolah berpindah ke kolom depan.

**Langkah 17.** Klik **Statistics** untuk memastikan hasilnya.

![Statistik setelah pembersihan, Age tidak lagi memiliki nilai kosong](../assets/images/bab-05/10-hasil-pembersihan-statistik.png)

| Pemeriksaan | Sebelum | Sesudah |
|---|---|---|
| `Age` kosong | 263 | 0 |
| `Passenger Fare` kosong | 1 | 0 |
| `Port of Embarkation` kosong | 2 | 0 |
| Penumpang dari Southampton | 914 | 916 |
| Jumlah baris | 1.309 | 1.309 |

Jumlah baris tidak berubah, artinya tidak ada dua baris yang sama persis.

### Bagian E: Mendeteksi outlier

Outlier dicari pada atribut angka, jadi dibuat proses terpisah yang hanya memakai `Age` dan `Passenger Fare`.

**Langkah 18.** Buat proses baru, lalu tarik **Titanic** ke kanvas.

**Langkah 19.** Tambahkan **Select Attributes**. Atur `type` ke `include attributes`, `attribute filter type` ke `a subset`, lalu pilih `Age` dan `Passenger Fare`.

![Proses outlier dengan Select Attributes](../assets/images/bab-05/11-proses-outlier-select.png)

**Langkah 20.** Tambahkan **Replace Missing Values** dengan parameter bawaan (`all`, `average`), karena jarak tidak bisa dihitung dari nilai kosong.

**Langkah 21.** Tambahkan **Detect Outlier (Distances)**, lalu sambungkan keempat operator secara berurutan dan akhiri ke `res`.

| Parameter | Nilai | Arti |
|---|---|---|
| `number of neighbors` | `10` | Jarak tiap baris dinilai terhadap 10 tetangga terdekatnya |
| `number of outliers` | `10` | Banyaknya baris yang ditandai |
| `distance function` | `euclidian distance` | Jarak garis lurus |

![Parameter Detect Outlier (Distances)](../assets/images/bab-05/12-parameter-detect-outlier.png)

**Langkah 22.** Simpan proses dengan nama `bab-05-outlier`, lalu klik **Run**. Klik judul kolom `outlier` dua kali agar baris bernilai `true` berada di atas.

![Sepuluh baris bertanda outlier true](../assets/images/bab-05/13-hasil-outlier-data.png)

**Langkah 23.** Klik **Visualizations**, pilih **Scatter / Bubble**, lalu isi **X-Axis column** dengan `Age`, **Value column** dengan `Passenger Fare`, dan **Color** dengan `outlier`.

![Scatter plot umur dan tarif dengan titik outlier berwarna hijau](../assets/images/bab-05/14-scatter-outlier.png)

## Contoh: Membaca hasil outlier Titanic

Sepuluh baris yang ditandai:

| `Passenger Fare` | `Age` | Jumlah baris |
|---|---|---|
| 512,329 | 35, 35, 36, 58 | 4 |
| 263 dan 262,375 | 13, 60, 61, 64 | 4 |
| 221,779 | 67 | 1 |
| 151,550 | 0,917 | 1 |

**Cara membacanya:**

- Sebagian besar outlier bertarif sangat tinggi.
- Banyak penumpang bertarif sekitar 263 **tidak** ditandai, karena mereka saling berdekatan. Yang ditandai berada di ujung umur.
- Bayi 0,917 tahun ditandai karena kombinasi umur dan tarifnya jarang, meskipun masing-masing nilainya wajar.

!!! warning "Outlier belum tentu salah"
    Tarif 512 kemungkinan besar memang tarif kabin mewah. Periksa dulu asal nilainya sebelum membuang baris. Jika memang perlu dibuang, saring dengan **Filter Examples** (Bab 6).

!!! note "Skala memengaruhi jarak"
    Rentang `Passenger Fare` (0 sampai 512) jauh lebih besar daripada `Age` (0 sampai 80), sehingga tarif mendominasi jarak. Cara menyamakan skala dengan **Normalize** dibahas di Bab 6.

!!! note "Pembersihan dan data leakage"
    Rata-rata untuk mengisi nilai kosong dihitung dari data. Saat membuat model, hitung hanya dari data latih. Caranya dibahas di Bab 9 dan 16.

## Kesalahan umum

| Masalah | Penyebab | Cara mengatasi |
|---|---|---|
| Masih ada nilai kosong setelah diproses | Atributnya tidak masuk daftar `subset` | Periksa **Select Attributes...** |
| Map tidak mengubah apa pun | Ejaan atau huruf besar pada `old values` tidak sama dengan datanya | Salin nilai dari tab **Statistics** |
| Replace menghapus terlalu banyak | Karakter khusus seperti `.` di luar kurung siku berarti "karakter apa saja" | Tulis di dalam kurung siku, `[.]` |
| Data sah terhapus sebagai duplikat | Perbandingan hanya memakai satu atribut, misalnya `Name` | Gunakan `all`, atau atribut yang benar-benar unik |
| `Input ExampleSet has no attributes` pada **Impute Missing Values** | `attribute filter type` dibatasi ke atribut yang kosong, sehingga model tidak punya atribut penebak | Atur ke `all` |

## Latihan

### Latihan 1 (mudah): Membaca nilai kosong

1. Atribut Titanic mana yang paling banyak kosong, dan berapa persen?
2. Mengapa `Cabin` tidak diisi dengan nilai terbanyak?

### Latihan 2 (sedang): Duplikat menurut nama

Jalankan **Remove Duplicates** pada Titanic asli dengan `attribute` = `Name`. Sambungkan juga port `dup` ke `res`.

1. Berapa baris yang tersisa dan berapa yang dibuang?
2. Apakah baris yang dibuang benar-benar duplikat?

### Latihan 3 (menantang): Imputasi umur dengan k-NN

Isi `Age` yang kosong memakai **Impute Missing Values** berisi **k-NN** (`k` = 5). Gunakan `Age`, `Passenger Class`, `Sex`, `No of Siblings or Spouses on Board`, `No of Parents or Children on Board`, dan `Passenger Fare`. Bandingkan rata-rata dan *Deviation* `Age` antara data asli, isian rata-rata, dan isian k-NN.

## Jawaban

??? success "Jawaban Latihan 1"
    1. `Cabin`, sebanyak 1.014 dari 1.309 baris atau **77,5%**.
    2. Lebih dari tiga perempat nilainya akan menjadi tebakan yang sama, sehingga atributnya tidak lagi menggambarkan keadaan sebenarnya.

??? success "Jawaban Latihan 2"
    **Langkah:** tarik **Titanic** dan **Remove Duplicates**, atur `attribute filter type` = `single` dan `attribute` = `Name`, sambungkan `exa` dan `dup` ke `res`, lalu klik **Run**.

    ![Remove Duplicates dengan port exa dan dup tersambung ke res](../assets/images/bab-05/15-latihan-proses-duplikat.png)

    1. Tersisa **1.307** baris, dan **2** baris dibuang.

        ![Dua baris yang dibuang, Connolly dan Kelly](../assets/images/bab-05/16-latihan-baris-duplikat.png)

    2. **Tidak.** Misalnya, "Connolly, Miss. Kate" yang dibuang berumur 30 tahun dengan tiket 330972, sedangkan yang tersisa berumur 22 tahun dengan tiket 370373. Keduanya orang berbeda yang namanya sama.

        ![Baris Connolly yang tersisa berumur 22 tahun](../assets/images/bab-05/17-latihan-connolly-tersisa.png)

??? success "Jawaban Latihan 3"
    **Langkah:**

    1. Tarik **Titanic**, lalu tambahkan **Select Attributes** (`a subset`) dengan enam atribut pada soal.
    2. Tambahkan **Replace Missing Values** dengan `attribute filter type` = `single`, `attribute` = `Passenger Fare`.
    3. Tambahkan **Impute Missing Values** dengan `attribute filter type` = `all`, lalu sambungkan ke `res`.

        ![Proses imputasi dengan Impute Missing Values](../assets/images/bab-05/18-latihan-proses-impute.png)

    4. Klik dua kali **Impute Missing Values**, tarik **k-NN** ke dalamnya, sambungkan `exa` ke `tra` dan `mod` ke `mod`, lalu isi `k` = `5`.

        ![k-NN di dalam Impute Missing Values](../assets/images/bab-05/19-latihan-isi-impute-knn.png)

    5. Kembali ke proses utama, klik **Run**, lalu buka rincian `Age` di **Statistics**.

    **Hasil:**

    | Data | Rata-rata `Age` | *Deviation* |
    |---|---|---|
    | Asli (263 kosong) | 29,881 | 14,413 |
    | Diisi rata-rata | 29,881 | 12,883 |
    | Diisi k-NN | 29,815 | 13,289 |

    ![Statistik Age data asli](../assets/images/bab-05/22-latihan-age-asli.png)

    ![Statistik Age setelah diisi rata-rata](../assets/images/bab-05/23-latihan-age-rata-rata.png)

    ![Statistik Age setelah diisi k-NN](../assets/images/bab-05/21-latihan-age-knn.png)

    Mengisi dengan rata-rata menumpuk 263 nilai pada satu angka, sehingga sebarannya menyempit. Pada k-NN, *Deviation* menyusut lebih sedikit karena isiannya bervariasi. Ini belum membuktikan bahwa tebakan k-NN lebih akurat, karena umur aslinya tidak diketahui.

    Pada latihan ini atribut tidak dinormalisasi, sehingga `Passenger Fare` berpengaruh besar pada jarak k-NN.

## Ringkasan

- Periksa kolom **Missing** dulu, lalu tentukan per atribut: diisi, dibiarkan, atau dibuang.
- **Replace Missing Values** mengisi dengan satu nilai, sedangkan **Impute Missing Values** menebaknya dengan model.
- **Map** mengganti nilai utuh, **Replace** mengganti potongan teks.
- **Remove Duplicates** dengan satu atribut bisa membuang data yang sah.
- **Detect Outlier (Distances)** hanya menandai baris. Keputusan membuang tetap di tangan Anda.

Di [Bab 6](bab-06-transformasi-data.md), Anda akan menyaring, membuat atribut baru, dan menyamakan skala data.
