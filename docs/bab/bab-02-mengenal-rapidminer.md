# Bab 2: Mengenal RapidMiner

!!! info "Versi yang dipakai"
    Langkah dan screenshot di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Nama menu, letak panel, dan jumlah operator bisa berbeda pada versi lain.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. memasang AI Studio dan memeriksa lisensi yang aktif;
2. menyebutkan fungsi panel Repository, Operators, Process, Parameters, dan Help;
3. membuat proses dengan menarik data ke kanvas dan menyambungkan port;
4. menyimpan dan menjalankan proses;
5. membaca jumlah baris, atribut, dan kelas dari Results View.

## Konsep

### Apa itu RapidMiner?

**RapidMiner** adalah aplikasi untuk mengolah data dan membuat model tanpa harus menulis kode. Aplikasi desktopnya dulu bernama *RapidMiner Studio*, dan kini dikenal sebagai *AI Studio*. Di materi ini kita menyebutnya **AI Studio**.

Pekerjaan disusun seperti jalur perakitan di pabrik: bahan masuk, melewati beberapa mesin, lalu keluar sebagai hasil.

| Istilah | Arti | Perumpamaan |
|---|---|---|
| **Operator** | Kotak yang mengerjakan satu tugas, misalnya mengambil data | Satu mesin |
| **Port** | Titik masuk atau keluar data pada operator | Lubang masuk dan keluar mesin |
| **Koneksi** | Garis yang menghubungkan dua port | Ban berjalan |
| **Parameter** | Pengaturan sebuah operator | Tombol pengatur mesin |
| **Process** | Rangkaian operator yang saling tersambung | Seluruh jalur perakitan |
| **Repository** | Tempat menyimpan data, proses, dan hasil | Gudang |

```mermaid
flowchart LR
    A["Repository: data Iris"] --> B["Operator: Retrieve Iris"]
    B -- "out ke res" --> C["Results: tabel dan statistik"]
```

### Lima panel utama

| Panel | Letak bawaan | Fungsi |
|---|---|---|
| **Repository** | Kiri atas | Membuka data dan proses |
| **Operators** | Kiri bawah | Mencari operator berdasarkan kategori atau nama |
| **Process** | Tengah | Kanvas untuk menyusun proses |
| **Parameters** | Kanan atas | Mengatur operator yang sedang dipilih |
| **Help** | Kanan bawah | Menjelaskan operator yang sedang dipilih |

Isi panel **Parameters** dan **Help** berubah mengikuti operator yang Anda pilih. Jika tidak ada operator yang dipilih, yang tampil adalah pengaturan proses secara keseluruhan.

### Views

Deretan tombol **Views** di bagian atas mengganti tampilan kerja:

| View | Kegunaan |
|---|---|
| **Design** | Menyusun proses |
| **Results** | Melihat hasil |
| **Turbo Prep** | Menyiapkan data secara visual (Bab 19) |
| **Auto Model** | Membuat model secara otomatis (Bab 19) |
| **Interactive Analysis** | Analisis interaktif, tidak dibahas di bab ini |

### Dua repository bawaan

- **Samples:** data dan proses contoh. Isinya hanya bisa dibaca.
- **Local Repository:** tempat menyimpan pekerjaan Anda di komputer sendiri. Di dalamnya tersedia folder `Connections`, `data`, dan `processes`.

Alamat di repository ditulis dengan dua garis miring, misalnya `//Samples/data/Iris`.

## Persiapan

- **Dataset:** `Iris`, `Golf`, dan `Sonar` dari `//Samples/data/`.
- **Extension:** tidak ada.
- **Bab prasyarat:** [Bab 1](bab-01-pengenalan-data-mining.md), terutama istilah example, atribut, dan label.

### Memasang AI Studio

!!! warning "Belum diverifikasi"
    Langkah pemasangan ini ringkasan umum, bukan hasil pemasangan ulang pada versi 2609. Ikuti [dokumentasi instalasi resmi](https://docs.rapidminer.com/latest/studio/installation) jika tampilannya berbeda.

1. Buat atau masuk ke akun RapidMiner, lalu unduh pemasang yang sesuai dengan sistem operasi Anda.
2. Pasang aplikasinya:
    - **Windows:** jalankan berkas pemasang dan ikuti petunjuknya.
    - **macOS:** buka berkas unduhan, lalu tarik ikon AI Studio ke folder **Applications**.
3. Buka aplikasinya dan masuk dengan akun Anda agar lisensinya dikenali.

Sebagai gambaran, [persyaratan sistem versi 10.3](https://docs.rapidminer.com/10.3/studio/installation/system-requirements.html) menyarankan prosesor quad-core, RAM 16 GB, dan ruang kosong lebih dari 100 GB. Angka untuk versi 2609 belum diverifikasi.

### Memeriksa lisensi

1. Buka menu **Settings**, lalu pilih **Manage Licenses...**.
2. Baca bagian **Active Licenses**. Di sana tertulis jenis lisensi, batas pemakaian, nama pemegang, dan masa berlaku.
3. Klik **Close**.

Pada lisensi **Educational** yang dipakai untuk materi ini tertulis *Unlimited data rows* dan *Unlimited logical processor(s)*. Lisensi lain bisa memiliki batas berbeda, jadi periksa milik Anda.

Jika lisensi Anda belum muncul, jendela yang sama menyediakan dua tombol:

- **Sync licenses from your account:** mengambil lisensi dari akun Anda.
- **Enter License:** memasukkan kunci lisensi secara manual.

!!! example "Screenshot sengaja tidak ditampilkan"
    Jendela **Manage Licenses** memuat nama pemegang lisensi. Berhati-hatilah juga saat membagikan tangkapan layar jendela ini.

## Langkah detail

Anda akan membuat proses pertama: mengambil data Iris dan menampilkannya.

### Bagian A: Mengenali antarmuka

**Langkah 1.** Buka AI Studio dan pastikan **Design** aktif pada deretan *Views*.

![Design View dengan panel Repository, Operators, Process, Parameters, dan Help](../assets/images/bab-02/01-antarmuka-design.png)

Cocokkan kelima panel dengan tabel di bagian Konsep. Pada kanvas **Process** terdapat dua port bawaan:

- `inp` di kiri, yaitu masukan untuk seluruh proses. Port ini tidak dipakai di bab ini.
- `res` di kanan, singkatan dari *result*. Apa pun yang disambungkan ke sini akan tampil di Results View.

### Bagian B: Menyusun proses

**Langkah 2.** Pada panel **Repository**, buka **Samples**, lalu **data**.

**Langkah 3.** Tarik **Iris** ke kanvas **Process**, lalu lepaskan.

![Operator Retrieve Iris berada di kanvas dan panel Parameters menampilkan repository entry](../assets/images/bab-02/03-retrieve-iris.png)

Muncul operator bernama **Retrieve Iris**. Perhatikan tiga hal:

- Panel **Parameters** menampilkan `repository entry` bernilai `//Samples/data/Iris`. Inilah alamat data yang diambil.
- Panel **Help** menampilkan penjelasan operator **Retrieve**.
- Judul jendela berubah menjadi `<new process*>`. Tanda `*` berarti ada perubahan yang belum disimpan.

!!! tip "Tarik, jangan klik dua kali"
    Klik dua kali pada dataset akan langsung membukanya di Results View, seperti di Bab 1, tanpa membuat operator. Untuk menyusun proses, **tarik** datanya ke kanvas.

**Langkah 4.** Tarik garis dari port `out` pada **Retrieve Iris** ke port `res` di tepi kanan kanvas.

![Port out pada Retrieve Iris tersambung ke port res](../assets/images/bab-02/04-port-tersambung.png)

Setelah tersambung, muncul port `res` kedua di bawahnya. Port cadangan ini dipakai jika Anda ingin menampilkan lebih dari satu hasil.

**Langkah 5.** Arahkan kursor ke port `res` yang tersambung dan tunggu sebentar.

![Metadata port berisi jumlah example 150 dan enam atribut beserta tipe dan jumlah missing value](../assets/images/bab-02/05-metadata-port.png)

Kotak ini berisi **metadata**, yaitu keterangan tentang data: 150 example dan 6 atribut. Metadata sudah bisa dibaca **sebelum** proses dijalankan, sehingga berguna untuk memeriksa apakah data yang mengalir sudah sesuai.

### Bagian C: Menyimpan dan menjalankan

**Langkah 6.** Buka menu **File**, lalu pilih **Save Process as...**.

**Langkah 7.** Buka **Local Repository**, lalu klik folder **processes**.

**Langkah 8.** Isi **Name** dengan `bab-02-iris`.

![Jendela Repository Browser dengan folder processes terpilih dan nama bab-02-iris](../assets/images/bab-02/06-simpan-proses.png)

**Langkah 9.** Pastikan baris **Location** menunjukkan `//Local Repository/processes/bab-02-iris`, lalu klik **OK**.

![Judul jendela menampilkan lokasi proses yang sudah tersimpan](../assets/images/bab-02/07-proses-tersimpan.png)

Judul jendela kini menampilkan lokasi proses dan tanda `*` hilang. Artinya, semua perubahan sudah tersimpan.

**Langkah 10.** Klik tombol **Run** (segitiga biru) pada toolbar.

![Results View menampilkan 150 example data Iris](../assets/images/bab-02/08-hasil-data-iris.png)

AI Studio berpindah ke **Results** dan membuka tab **ExampleSet (Retrieve Iris)**. Baca keterangan di bawah tabel: `ExampleSet (150 examples, 2 special attributes, 4 regular attributes)`.

**Langkah 11.** Klik **Statistics** di sisi kiri.

**Langkah 12.** Klik panah di kiri atribut **label** untuk membuka rinciannya.

![Statistik Iris dengan rincian label yang terdiri atas tiga kelas berjumlah sama](../assets/images/bab-02/09-statistik-iris.png)

Ketiga batang pada grafik sama tinggi. Setiap spesies memiliki 50 example.

### Bagian D: Mencari operator dan membaca Help

**Langkah 13.** Klik **Design** untuk kembali ke kanvas. Tanda centang hijau pada **Retrieve Iris** menunjukkan operator itu sudah selesai dijalankan.

**Langkah 14.** Pada panel **Operators**, ketik `decision tree` di kotak pencarian, lalu tekan ++enter++.

**Langkah 15.** Klik sekali **Decision Tree** pada hasil pencarian.

![Hasil pencarian decision tree di panel Operators dan penjelasannya di panel Help](../assets/images/bab-02/02-cari-operator.png)

Panel **Help** menampilkan penjelasan operator tersebut:

| Bagian | Isi |
|---|---|
| **Tags** | Kata kunci, misalnya *Classification* dan *Regression* |
| **Synopsis** | Ringkasan fungsi dalam satu atau dua kalimat |
| **Jump to Tutorial Process** | Tautan ke proses contoh |
| **Description** | Penjelasan lengkap |

Dari *Synopsis* terlihat bahwa Decision Tree dapat dipakai untuk klasifikasi dan regresi, dua istilah yang sudah Anda pelajari di Bab 1. Operatornya belum perlu ditambahkan ke kanvas.

**Langkah 16.** Klik tanda silang di kotak pencarian untuk menampilkan kembali semua kategori.

## Contoh: Membaca profil data Iris

Kasus: Anda menerima data bunga dari rekan kerja dan perlu menjelaskannya secara singkat sebelum dianalisis.

```mermaid
flowchart LR
    A["Retrieve Iris"] -- "out ke res" --> B["Results"]
    B --> C["Data: 150 baris"]
    B --> D["Statistics: tipe, rentang, kelas"]
```

Hasil dari proses `bab-02-iris`:

| Pertanyaan | Jawaban | Dilihat dari |
|---|---|---|
| Berapa baris? | 150 | Keterangan di bawah tabel |
| Berapa atribut reguler? | 4: `a1`, `a2`, `a3`, `a4` | Keterangan di bawah tabel |
| Berapa special attribute? | 2: `id` dan `label` | Warna kolom biru dan hijau |
| Berapa kelas? | 3: Iris-setosa, Iris-versicolor, Iris-virginica | Statistics, atribut `label` |
| Berapa isi tiap kelas? | Masing-masing 50 | Statistics, atribut `label` |
| Ada missing value? | Tidak ada | Statistics, kolom *Missing* |

Rentang nilai tiap atribut:

| Atribut | Min | Max | Average |
|---|---|---|---|
| `a1` | 4,300 | 7,900 | 5,843 |
| `a2` | 2 | 4,400 | 3,054 |
| `a3` | 1 | 6,900 | 3,759 |
| `a4` | 0,100 | 2,500 | 1,199 |

**Cara membacanya:**

- **Kelasnya seimbang.** Jika kita selalu menebak satu spesies, tebakan benar hanya 50 dari 150, atau sekitar 33,3%. Itulah baseline-nya.
- **`a3` paling lebar rentangnya**, dari 1 sampai 6,9. Ini petunjuk awal bahwa `a3` mungkin membedakan spesies. Dugaan ini diperiksa di Bab 4.
- **Metadata menyebut 6 atribut, sedangkan tabel menyebut 4 atribut reguler.** Keduanya benar, karena 6 = 4 atribut reguler + 2 special attribute.

!!! note "Arti a1 sampai a4"
    Dataset contoh ini tidak menyertakan nama asli atributnya. Pada data Iris yang umum dikenal, urutannya adalah panjang sepal, lebar sepal, panjang petal, dan lebar petal, dalam sentimeter.

## Kesalahan umum

| Masalah | Penyebab | Cara mengatasi |
|---|---|---|
| Data terbuka di Results, tetapi kanvas tetap kosong | Dataset diklik dua kali | Kembali ke **Design**, lalu tarik dataset ke kanvas |
| Data tidak tampil di Results setelah **Run** | Port `out` belum tersambung ke `res` | Sambungkan `out` ke `res`, lalu jalankan lagi |
| Tidak bisa menyimpan ke **Samples** | Folder contoh hanya bisa dibaca | Simpan ke **Local Repository** |
| Hasil pencarian operator tidak muncul | Pencarian belum dijalankan | Tekan ++enter++ setelah mengetik |
| Panel Parameters menampilkan pengaturan yang tidak dikenal | Operator belum dipilih | Klik operator di kanvas terlebih dahulu |
| Panel hilang | Panel tertutup | Buka menu **View**, lalu **Show Panel**, dan pilih nama panelnya |
| Susunan panel berantakan | Panel tergeser | Buka menu **View**, lalu **Restore Default View** |
| Ada tanda `*` pada judul jendela | Perubahan belum disimpan | Pilih **File**, lalu **Save Process** |

## Latihan

### Latihan 1 (mudah): Profil data Golf

Buat proses baru yang mengambil `//Samples/data/Golf`, sambungkan ke `res`, lalu jalankan. Jawab:

1. Berapa jumlah example dan atribut regulernya?
2. Atribut mana yang menjadi label, dan berapa isi tiap kelasnya?
3. Berapa rata-rata `Temperature`?

### Latihan 2 (sedang): Profil data Sonar

Ulangi untuk `//Samples/data/Sonar` dan simpan prosesnya sebagai `bab-02-sonar`. Jawab:

1. Berapa jumlah example, atribut reguler, dan kelasnya?
2. Berapa baseline-nya jika kita selalu menebak kelas terbanyak?
3. Metadata pada port akan menyebut berapa atribut? Mengapa angkanya berbeda dari jumlah atribut reguler?

### Latihan 3 (menantang): Dua hasil dalam satu proses

Buat satu proses yang menampilkan `Iris` **dan** `Golf` sekaligus dalam sekali **Run**. Jelaskan operator yang dipakai, port yang disambungkan, dan hasil yang Anda harapkan. Gunakan juga panel **Help** untuk mencari tahu fungsi operator **Filter Examples**.

## Jawaban

??? success "Jawaban Latihan 1"
    **Langkah:**

    1. Pilih **File**, lalu **New Process**. Jika jendela sambutan muncul, pilih **Blank Process**.
    2. Tarik **Golf** dari `//Samples/data/` ke kanvas.
    3. Sambungkan `out` pada **Retrieve Golf** ke `res`.
    4. Klik **Run**, lalu buka **Statistics**.

    ![Statistik Golf dengan Play sebagai label dan empat atribut reguler](../assets/images/bab-02/10-statistik-golf.png)

    **Hasil:**

    1. Ada **14 example** dan **4 atribut reguler**: `Outlook`, `Temperature`, `Humidity`, dan `Wind`.
    2. Labelnya **`Play`**, dengan `yes` sebanyak 9 dan `no` sebanyak 5.
    3. Rata-rata `Temperature` adalah **73,571**.

    Screenshot di atas diambil dengan membuka dataset langsung dari Repository, sehingga nama tabnya `ExampleSet (//Samples/data/Golf)`. Jika dijalankan lewat proses, nama tabnya mengikuti nama operator, tetapi angkanya sama karena datanya sama.

??? success "Jawaban Latihan 2"
    **Langkah:** sama seperti Latihan 1 dengan data **Sonar**. Simpan lewat **File**, lalu **Save Process as...**, di folder `processes` dengan nama `bab-02-sonar`.

    ![Statistik Sonar dengan class sebagai label dan 60 atribut reguler](../assets/images/bab-02/11-statistik-sonar.png)

    **Hasil:**

    1. Ada **208 example**, **60 atribut reguler**, dan **2 kelas**: `Mine` sebanyak 111 dan `Rock` sebanyak 97.
    2. Kelas terbanyak adalah `Mine`, jadi baseline-nya 111 / 208 ≈ **53,4%**.
    3. Metadata menghitung semua atribut, termasuk label: 60 + 1 = **61**. Angka yang sama terlihat pada tulisan *Filter (61 / 61 attributes)* di Statistics.

??? success "Jawaban Latihan 3"
    **Langkah:**

    1. Pilih **File**, lalu **New Process**. Jika jendela sambutan muncul, pilih **Blank Process**.
    2. Tarik **Iris** dan **Golf** ke kanvas. Muncul dua operator, **Retrieve Iris** dan **Retrieve Golf**.
    3. Sambungkan `out` pada **Retrieve Iris** ke port `res` pertama.
    4. Sambungkan `out` pada **Retrieve Golf** ke port `res` kedua, yang muncul setelah port pertama terpakai.
    5. Klik **Run**.

    ```mermaid
    flowchart LR
        A["Retrieve Iris"] -- "out" --> C["res pertama"]
        B["Retrieve Golf"] -- "out" --> D["res kedua"]
    ```

    **Hasil yang diharapkan (belum diverifikasi):** Results View membuka dua tab, satu berisi 150 example Iris dan satu lagi 14 example Golf. Kedua operator tidak saling tersambung karena datanya memang tidak berhubungan.

    **Filter Examples:** ketik namanya di panel **Operators**, tekan ++enter++, lalu klik hasilnya dan baca *Synopsis* di panel **Help**. Operator ini memilih baris yang memenuhi syarat tertentu, dan dipraktikkan di Bab 6.

## Ringkasan

- Proses di AI Studio tersusun dari operator yang dihubungkan lewat port.
- **Repository** menyimpan data, **Operators** menyediakan alat, **Process** menjadi kanvas, **Parameters** untuk pengaturan, dan **Help** untuk penjelasan.
- Menarik dataset ke kanvas membuat operator **Retrieve**, sedangkan klik dua kali hanya membuka datanya.
- Hasil tampil di Results jika tersambung ke port `res`.
- Metadata memungkinkan Anda memeriksa data sebelum proses dijalankan.
- Data Iris berisi 150 example, 4 atribut reguler, dan 3 kelas yang masing-masing berjumlah 50.

Di [Bab 3](bab-03-mengelola-data.md), Anda akan mengimpor data sendiri dari Excel dan mengatur role atributnya.
