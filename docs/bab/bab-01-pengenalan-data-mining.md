# Bab 1: Pengenalan Data Mining

!!! info "Versi yang dipakai"
    Langkah dan screenshot di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Nama menu dan jumlah operator bisa berbeda pada versi lain.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. menjelaskan apa itu data mining dan kapan ia berguna;
2. membedakan data mining dari machine learning, BI, data science, dan AI;
3. memakai istilah example, atribut, label, dan model dengan tepat;
4. membedakan supervised dan unsupervised learning;
5. menentukan apakah sebuah masalah termasuk klasifikasi, regresi, clustering, atau asosiasi;
6. menjelaskan enam tahap CRISP-DM dan menerapkannya pada sebuah kasus;
7. membuka dataset contoh di AI Studio dan mengenali labelnya.

## Konsep

### Apa itu data mining?

**Data mining** adalah proses menemukan pola yang berguna dari data, lalu memakainya untuk memahami keadaan atau mengambil keputusan.

Bayangkan toko dengan ribuan transaksi. Pertanyaan "berapa total penjualan bulan lalu?" cukup dijawab dengan menjumlahkan data. Itu laporan biasa. Pertanyaan "pelanggan mana yang kemungkinan berhenti berbelanja bulan depan?" tidak punya jawaban yang tersimpan di tabel mana pun. Jawabannya harus diperkirakan dari pola, dan di sinilah data mining bekerja.

| Laporan biasa | Data mining |
|---|---|
| Berapa pelanggan yang berhenti tahun lalu? | Siapa yang kemungkinan berhenti berikutnya? |
| Produk apa yang paling laku? | Produk apa yang sering dibeli bersamaan? |
| Berapa rata-rata harga rumah di kota ini? | Berapa perkiraan harga rumah dengan ciri tertentu? |

Pola dari data adalah **perkiraan**, bukan kepastian. Karena itu setiap hasil perlu dievaluasi sebelum dipakai.

### Data mining, machine learning, BI, data science: apa bedanya?

Istilah-istilah ini terdengar mirip karena **sama-sama mengolah data** dan sering memakai alat yang sama. Bedanya ada pada **tujuan** dan **cakupan**. Batasnya tidak tegas, dan sumber yang berbeda bisa mendefinisikannya sedikit berbeda.

| Istilah | Fokus utama | Pertanyaan khas | Hasil |
|---|---|---|---|
| **Statistika** | Meringkas data dan menarik kesimpulan beserta ketidakpastiannya | "Apakah perbedaan ini nyata atau kebetulan?" | Ringkasan, pengujian, perkiraan |
| **Business Intelligence (BI)** | Memantau kinerja organisasi | "Apa yang terjadi, di mana, dan berapa?" | Laporan dan dashboard |
| **Data analytics** (analisis data) | Menganalisis data untuk menjawab pertanyaan tertentu | "Mengapa penjualan turun?" | Temuan dan rekomendasi |
| **Data mining** | Menemukan pola tersembunyi di data | "Pola apa yang ada, dan siapa yang kemungkinan berhenti?" | Model, aturan, kelompok |
| **Machine learning** (ML) | Metode agar komputer belajar dari contoh | "Bagaimana membuat prediksi yang akurat pada data baru?" | Algoritma dan model |
| **Data science** (sains data) | Seluruh proses memperoleh nilai dari data | "Masalah apa yang bisa diselesaikan dengan data, dan bagaimana?" | Solusi dari data mentah sampai dipakai |
| **Artificial intelligence** (AI) | Membuat mesin melakukan tugas yang butuh kecerdasan | "Bagaimana mesin memahami, memutuskan, atau membuat sesuatu?" | Sistem cerdas |
| **Deep learning** | Cabang ML dengan jaringan saraf berlapis banyak | "Bagaimana belajar dari gambar, suara, atau teks?" | Model jaringan saraf |

Ada dua istilah lain yang juga sering muncul:

- **Big data** bukan metode, melainkan keadaan data yang sangat besar, cepat bertambah, atau beragam bentuknya sehingga sulit diolah dengan cara biasa.
- **Data engineering** membangun jalur dan tempat penyimpanan data, agar data tersedia dan bisa dipercaya untuk semua kegiatan di atas.

#### Hubungan antar istilah

```mermaid
flowchart TB
    subgraph AI["Artificial Intelligence"]
        subgraph ML["Machine Learning"]
            DL["Deep Learning"]
        end
    end
    ST["Statistika"] --> DM["Data Mining"]
    ML -->|"menyediakan algoritma"| DM
    DB["Basis data"] --> DM
    DM --> DS["Data Science"]
    DS --- BI["BI dan data analytics"]
```

Cara membaca diagram:

- **Deep learning** bagian dari **machine learning**, dan machine learning bagian dari **AI**. Tidak semua AI memakai ML, misalnya sistem yang hanya mengikuti aturan buatan manusia.
- **Data mining** meminjam dari statistika, machine learning, dan basis data.
- **Data science** adalah payung yang lebih luas: data mining termasuk di dalamnya, bersama pengumpulan data, pemrograman, penyajian hasil, dan penerapan.
- **BI** dan **data analytics** beririsan dengan data science. BI lebih banyak melihat apa yang sudah terjadi, walaupun alat BI modern juga bisa membuat prediksi.

#### Satu toko, banyak istilah

Sebuah toko daring punya data transaksi. Kegiatan yang berbeda diberi nama yang berbeda:

| Kegiatan | Istilah yang paling pas |
|---|---|
| Menyalin data dari aplikasi kasir ke satu gudang data setiap malam | Data engineering |
| Menampilkan dashboard penjualan per kota | BI |
| Menyelidiki mengapa penjualan bulan lalu turun | Data analytics |
| Menguji apakah diskon benar-benar menaikkan penjualan | Statistika |
| Menemukan bahwa roti sering dibeli bersama selai | Data mining |
| Melatih model yang memperkirakan pelanggan mana akan berhenti | Machine learning (sebagai metode), data mining (sebagai kegiatan) |
| Mengenali jenis produk dari foto | Deep learning |
| Merancang semua itu dari masalah toko sampai hasilnya dipakai | Data science |

#### Data mining dan machine learning: yang paling sering tertukar

**Persamaannya:** keduanya belajar dari data dan memakai banyak algoritma yang sama, seperti Decision Tree dan k-Means.

**Perbedaannya:**

| | Data mining | Machine learning |
|---|---|---|
| **Tujuan** | Menghasilkan pengetahuan yang berguna bagi manusia | Membuat mesin bekerja baik pada data baru |
| **Cakupan** | Termasuk memahami masalah, menyiapkan data, dan menafsirkan hasil | Berpusat pada algoritma, pelatihan, dan kemampuan prediksi |
| **Contoh hasil** | "Pelanggan yang sering mengeluh cenderung berhenti" | Sistem yang memberi skor risiko pada setiap pelanggan baru |

Anda mungkin juga menemui istilah **KDD** (*Knowledge Discovery in Databases*). Dalam istilah ini, data mining adalah satu langkah di dalam proses penemuan pengetahuan yang lebih panjang. Dalam percakapan sehari-hari, "data mining" sering dipakai untuk seluruh prosesnya, seperti pada materi ini.

!!! tip "Posisi materi ini"
    Di AI Studio Anda akan banyak mengerjakan **data mining** dengan algoritma **machine learning**, mengikuti langkah CRISP-DM. Keduanya adalah bekal penting untuk data science. Deep learning dikenalkan di [Bab 14](bab-14-svm-neural-network.md).

### Istilah dasar

Perhatikan potongan data penumpang Titanic berikut, yang diambil dari dataset `Titanic Training`:

| Survived | Age | Passenger Class | Sex |
|---|---|---|---|
| Yes | 29 | First | Female |
| No | 2 | First | Female |
| No | 30 | First | Male |

| Istilah | Arti | Pada tabel di atas |
|---|---|---|
| **Dataset** | Kumpulan data yang dianalisis. Di AI Studio disebut *ExampleSet*. | Seluruh tabel |
| **Example** | Satu baris, mewakili satu objek | Satu penumpang |
| **Atribut** | Satu kolom, mewakili satu ciri objek | `Age`, `Sex` |
| **Label** | Atribut khusus yang ingin diprediksi | `Survived` |
| **Model** | Pola hasil belajar dari data, dipakai untuk memprediksi atau menjelaskan | Belum ada, dibuat mulai Bab 8 |

Di AI Studio, atribut biasa disebut **regular attribute**. Atribut dengan peran khusus, seperti `label` dan `id`, disebut **special attribute**.

### Supervised dan unsupervised

Pembeda utamanya adalah ada tidaknya label saat model belajar.

- **Supervised learning** belajar dari data yang sudah ada jawabannya. Seperti belajar dengan soal dan kunci jawaban: model melihat ciri penumpang *beserta* keterangan selamat atau tidak, lalu mencari hubungannya.
- **Unsupervised learning** belajar tanpa jawaban. Seperti merapikan tumpukan foto tanpa petunjuk: Anda mengelompokkan yang mirip, lalu memberi arti pada tiap kelompok.

```mermaid
flowchart TD
    A["Data mining"] --> B["Supervised: ada label"]
    A --> C["Unsupervised: tanpa label"]
    B --> D["Klasifikasi: label kategori"]
    B --> E["Regresi: label angka"]
    C --> F["Clustering: mencari kelompok"]
    C --> G["Asosiasi: mencari item yang muncul bersama"]
```

### Empat jenis tugas

#### Klasifikasi

Memprediksi **kategori** yang pilihannya sudah diketahui sebelumnya.

- Pertanyaan khas: "Termasuk kategori mana?"
- Contoh: email spam atau bukan, penumpang selamat atau tidak, spesies bunga.
- Jika kategorinya dua, disebut klasifikasi biner. Jika lebih dari dua, disebut multikelas.
- Dipraktikkan di Bab 8 dan 9.

#### Regresi

Memprediksi **angka** yang besarnya bermakna.

- Pertanyaan khas: "Berapa nilainya?"
- Contoh: harga rumah, suhu besok, jumlah penjualan.
- Prediksi dinilai dari jaraknya ke nilai asli. Meleset 5 juta lebih baik daripada meleset 50 juta. Pada klasifikasi biasa, tebakan umumnya hanya dinilai benar atau salah.

#### Clustering

Membentuk **kelompok** dari objek yang mirip, tanpa kategori yang ditetapkan sebelumnya.

- Pertanyaan khas: "Kelompok apa saja yang ada di data ini?"
- Contoh: segmentasi pelanggan, pengelompokan dokumen.
- Algoritma hanya memberi nama seperti `cluster_0`. Artinya, misalnya "pelanggan hemat", harus ditafsirkan oleh Anda.

#### Asosiasi

Mencari **item yang sering muncul bersama** dalam satu transaksi.

- Pertanyaan khas: "Jika membeli A, apa lagi yang biasanya dibeli?"
- Contoh: susunan rak toko, rekomendasi paket produk.
- Hasilnya berupa aturan "jika … maka …". Aturan ini menunjukkan kemunculan bersama, bukan sebab-akibat.

| | Klasifikasi | Regresi | Clustering | Asosiasi |
|---|---|---|---|---|
| Perlu label? | Ya | Ya | Tidak | Tidak |
| Hasil | Kategori | Angka | Kelompok | Aturan |
| Contoh | Selamat atau tidak | Harga rumah | Segmen pelanggan | Keranjang belanja |
| Dataset contoh | `Titanic Training` | `Polynomial` | `Iris` tanpa label | `Transactions` |

### Cara memilih jenis tugas

Mulailah dari **pertanyaan yang ingin dijawab**, bukan dari algoritmanya.

```mermaid
flowchart TD
    A["Apa yang ingin diketahui?"] --> B{"Ada nilai tertentu yang ingin diprediksi?"}
    B -- "Ya" --> C{"Nilainya kategori atau angka?"}
    C -- "Kategori" --> D["Klasifikasi"]
    C -- "Angka" --> E["Regresi"]
    B -- "Tidak" --> F{"Mencari kelompok atau item yang muncul bersama?"}
    F -- "Kelompok" --> G["Clustering"]
    F -- "Item bersama" --> H["Asosiasi"]
```

Untuk klasifikasi dan regresi, ada satu syarat lagi: Anda harus punya data lama yang **sudah berisi jawabannya**. Jika belum, kumpulkan labelnya dulu atau ubah pertanyaannya.

### CRISP-DM

**CRISP-DM** (*Cross-Industry Standard Process for Data Mining*) adalah kerangka kerja enam tahap agar proyek data mining berjalan teratur.

```mermaid
flowchart TD
    A["1. Pemahaman bisnis"] --> B["2. Pemahaman data"]
    B --> A
    B --> C["3. Persiapan data"]
    C --> D["4. Pemodelan"]
    D --> C
    D --> E["5. Evaluasi"]
    E --> A
    E --> F["6. Deployment"]
```

| Tahap | Pertanyaan utama | Hasil |
|---|---|---|
| 1. Pemahaman bisnis | Keputusan apa yang ingin dibantu? | Tujuan dan ukuran keberhasilan |
| 2. Pemahaman data | Data apa yang ada, dan seberapa baik mutunya? | Catatan isi dan masalah data |
| 3. Persiapan data | Apa yang perlu dibersihkan atau diubah? | Data siap pakai |
| 4. Pemodelan | Algoritma apa yang cocok? | Satu atau beberapa model |
| 5. Evaluasi | Apakah hasilnya menjawab tujuan awal? | Keputusan lanjut atau ulang |
| 6. Deployment | Bagaimana hasilnya dipakai dan dipantau? | Model atau laporan yang digunakan |

Panah balik pada diagram itu penting: CRISP-DM **bukan garis lurus**. Hasil pemodelan sering menunjukkan bahwa data perlu diperbaiki, dan evaluasi kadang mengungkap bahwa pertanyaan awalnya kurang tepat.

## Persiapan

- **Aplikasi:** Rapidminer AI Studio sudah terinstal dan bisa dibuka. Instalasi dan antarmuka dibahas rinci di Bab 2.
- **Dataset:** `Titanic`, `Titanic Training`, `Polynomial`, `Iris`, `Transactions`, dan `Deals` dari `//Samples/data/`. Semuanya bawaan aplikasi.
- **Extension:** tidak ada.
- **Bab prasyarat:** tidak ada.

## Langkah detail

Pada praktik ini Anda hanya **melihat** data, lalu menentukan tugas yang cocok. Belum ada operator yang dipakai atau port yang disambungkan.

### Bagian A: Membuka folder dataset

**Langkah 1.** Buka AI Studio. Jika muncul jendela *Welcome*, tutup jendela itu. Pastikan tombol **Design** aktif pada deretan *Views* di atas.

![Tampilan Design AI Studio dengan panel Repository dan Operators di kiri, kanvas Process di tengah, serta Parameters dan Help di kanan](../assets/images/bab-01/00-design-view.png)

Perhatikan panel **Repository** di kiri atas. Panel ini adalah tempat data dan proses disimpan.

**Langkah 2.** Pada panel **Repository**, klik segitiga kecil di kiri **Samples**.

![Folder Samples terbuka dan menampilkan subfolder data, processes, dan Time Series](../assets/images/bab-01/01-folder-samples.png)

Muncul tiga subfolder: `data`, `processes`, dan `Time Series`. Ikon gembok menandakan isinya hanya bisa dibaca, jadi data contoh aman dari perubahan.

**Langkah 3.** Klik segitiga di kiri folder **data**.

![Folder data terbuka dan menampilkan dataset contoh seperti Deals, Golf, Iris, Polynomial, Sonar, dan Titanic](../assets/images/bab-01/02-isi-folder-data.png)

Gulir panel ke bawah untuk melihat dataset lain, termasuk `Titanic Training`, `Titanic Unlabeled`, dan `Transactions`.

### Bagian B: Mengamati data Titanic

**Langkah 4.** Klik dua kali **Titanic**. AI Studio berpindah ke tampilan **Results** dan menampilkan isi tabel.

![Tabel dataset Titanic di Results View dengan 1.309 example dan 12 atribut reguler](../assets/images/bab-01/03-data-titanic.png)

Baca keterangan di bawah tabel: `ExampleSet (1,309 examples, 0 special attributes, 12 regular attributes)`.

- Ada 1.309 baris, dan satu baris mewakili satu penumpang.
- Ada 12 atribut.
- *0 special attributes* berarti **belum ada label**. Kolom `Survived` memang ada, tetapi AI Studio belum tahu bahwa kolom itu yang ingin diprediksi.
- Tanda `?` adalah **missing value**, yaitu nilai yang tidak tercatat.

**Langkah 5.** Klik **Statistics** di sisi kiri.

![Statistik atribut Titanic berisi tipe data, jumlah missing value, dan ringkasan nilai](../assets/images/bab-01/04-statistik-titanic.png)

Setiap baris sekarang mewakili satu atribut. Tiga hal yang perlu dilihat:

| Kolom | Arti | Contoh |
|---|---|---|
| **Type** | Jenis nilai | `Age` bertipe Real (angka), `Sex` bertipe Binominal (dua kategori) |
| **Missing** | Jumlah nilai kosong | `Age` 263, `Cabin` 1.014, `Life Boat` 823 |
| **Statistics** | Ringkasan nilai | Rata-rata `Age` 29,881 |

Atribut `Survived` berisi `No` sebanyak 809 dan `Yes` sebanyak 500. Isinya dua kategori, jadi memprediksinya adalah tugas **klasifikasi**.

!!! note "Negative dan Positive bukan penilaian baik atau buruk"
    Pada `Survived`, AI Studio menampilkan `Yes` sebagai *Negative* dan `No` sebagai *Positive*. Itu hanya penanda teknis untuk dua nilai atribut binominal. Pengaruhnya pada evaluasi dibahas di Bab 9.

### Bagian C: Mengenali label

**Langkah 6.** Pada panel **Repository** yang kini berada di kanan, klik dua kali **Titanic Training**.

![Tabel Titanic Training dengan kolom Survived berwarna hijau sebagai label](../assets/images/bab-01/05-data-titanic-training.png)

Kolom `Survived` kini berwarna **hijau**, dan keterangan di bawah menyebut *1 special attribute*. Kolom itu sudah berperan sebagai label.

| | `Titanic` | `Titanic Training` |
|---|---|---|
| Example | 1.309 | 916 |
| Atribut reguler | 12 | 6 |
| Label | Belum ditetapkan | `Survived` |

`Titanic` adalah data mentah, sedangkan `Titanic Training` sudah disiapkan untuk melatih model. Perhatikan baris 11: umurnya 29,881, sama dengan rata-rata `Age` pada Langkah 5. Kemungkinan besar nilai kosongnya telah diisi dengan rata-rata, teknik yang dibahas di Bab 5.

**Langkah 7.** Klik dua kali **Polynomial**.

![Tabel Polynomial dengan kolom label berisi angka desimal](../assets/images/bab-01/06-data-polynomial.png)

Ada 200 example, 5 atribut reguler, dan satu label. Isi labelnya angka seperti 88,016 dan 138,755, jadi tugas yang cocok adalah **regresi**.

**Langkah 8.** Klik dua kali **Iris**.

![Tabel Iris dengan kolom id berwarna biru dan kolom label berwarna hijau berisi nama spesies](../assets/images/bab-01/07-data-iris.png)

Ada 150 example dan dua special attribute: `id` (biru) sebagai penanda baris dan `label` (hijau) berisi nama spesies.

- Jika ingin **memprediksi spesies**, tugasnya klasifikasi.
- Jika label sengaja diabaikan dan Anda ingin **mencari kelompok alami** dari `a1` sampai `a4`, tugasnya clustering.

Data yang sama bisa dipakai untuk tugas berbeda. **Pertanyaannya yang menentukan.**

**Langkah 9.** Klik dua kali **Transactions**.

![Tabel Transactions dengan kolom Customer ID, Product ID, dan Amount tanpa label](../assets/images/bab-01/08-data-transactions.png)

Ada 2.328 example dengan `Customer ID`, `Product ID`, dan `Amount`, tanpa label. Pertanyaan "produk apa yang sering dibeli oleh pelanggan yang sama?" cocok dijawab dengan **asosiasi**. Datanya perlu diubah bentuk dulu, dan itu dibahas di Bab 7 dan 12.

### Rangkuman pengamatan

| Dataset | Example | Atribut reguler | Label | Tugas yang cocok |
|---|---|---|---|---|
| `Titanic Training` | 916 | 6 | `Survived` (kategori) | Klasifikasi |
| `Polynomial` | 200 | 5 | `label` (angka) | Regresi |
| `Iris` | 150 | 4 | `label` (kategori) | Klasifikasi, atau clustering jika label diabaikan |
| `Transactions` | 2.328 | 3 | Tidak ada | Asosiasi |

## Contoh: Titanic dengan CRISP-DM

Kasus: *berdasarkan ciri penumpang, dapatkah kita memperkirakan siapa yang selamat?*

```mermaid
flowchart LR
    A["Titanic: 1.309 baris"] --> B["Bersihkan dan pilih atribut"]
    B --> C["Tetapkan Survived sebagai label"]
    C --> D["Latih model klasifikasi"]
    D --> E["Uji pada data yang belum dilihat"]
    E --> F["Pakai untuk Titanic Unlabeled"]
```

**1. Pemahaman bisnis.** Tujuannya mengetahui ciri yang berkaitan dengan keselamatan dan memprediksi status penumpang. Ukuran keberhasilan ditetapkan di awal, dan harus lebih baik daripada tebakan sederhana.

Tebakan sederhana itu bisa dihitung dari Langkah 5. Jika semua penumpang ditebak "tidak selamat", tebakan benar untuk 809 dari 1.309 orang:

$$
\frac{809}{1309} \approx 61{,}8\%
$$

Angka ini disebut **baseline**. Model dengan akurasi 62% pada data ini hampir tidak lebih berguna daripada menebak "tidak" terus-menerus.

**2. Pemahaman data.** Dari tampilan Statistics:

| Temuan | Perhitungan | Arti |
|---|---|---|
| `Cabin` sangat banyak kosong | 1.014 / 1.309 ≈ 77,5% | Sulit dipakai langsung |
| `Age` sebagian kosong | 263 / 1.309 ≈ 20,1% | Masih bisa diisi |
| `Name` hampir selalu unik | Nama terbanyak hanya muncul 2 kali | Tidak membentuk pola umum |
| `Life Boat` terkait langsung dengan hasil | Diketahui saat atau setelah evakuasi | Berisiko membocorkan jawaban |

**3. Persiapan data.** Buang atribut yang tidak layak, isi nilai kosong pada `Age`, dan tetapkan `Survived` sebagai label. `Titanic Training` menunjukkan bentuk akhirnya: `Life Boat`, `Cabin`, `Name`, `Ticket Number`, dan `Port of Embarkation` tidak lagi ada.

**4. Pemodelan.** Labelnya kategori, jadi dipilih algoritma klasifikasi seperti Decision Tree. Praktiknya di Bab 8.

**5. Evaluasi.** Uji model pada data yang tidak dipakai saat belajar, lalu bandingkan dengan baseline 61,8%. Hasil model **belum diverifikasi** di bab ini karena modelnya belum dibuat.

**6. Deployment.** Terapkan model pada `Titanic Unlabeled`, yaitu data penumpang yang statusnya belum diketahui. Praktiknya di Bab 20.

!!! tip "Cara membaca contoh ini"
    Tiga dari enam tahap dikerjakan sebelum ada model. Memahami masalah dan data adalah bagian besar dari pekerjaan data mining.

## Kesalahan umum

| Kesalahan | Mengapa keliru | Cara mengatasi |
|---|---|---|
| Menganggap label 0/1 pasti regresi | Angka 0 dan 1 di sini hanya kode kategori "tidak" dan "ya" | Tanyakan apakah selisih angkanya bermakna. Jika tidak, itu klasifikasi |
| Menyamakan clustering dengan klasifikasi | Klasifikasi memakai kategori yang sudah ada, clustering mencari kelompok baru | Periksa apakah ada label untuk dipelajari |
| Memilih algoritma sebelum merumuskan pertanyaan | Hasilnya bisa rapi tetapi tidak menjawab kebutuhan | Tulis pertanyaannya dalam satu kalimat terlebih dahulu |
| Memakai atribut yang baru diketahui setelah kejadian | Model tampak hebat saat diuji, tetapi gagal saat dipakai. Ini disebut *data leakage* | Tanyakan apakah nilainya sudah ada saat prediksi dibuat |
| Menganggap asosiasi sebagai sebab-akibat | Dua produk bisa laku bersama karena faktor lain, misalnya promo | Gunakan sebagai petunjuk, lalu uji |
| Mengira kolom otomatis menjadi label | Pada `Titanic`, `Survived` ada tetapi belum berperan sebagai label | Lihat warna hijau atau jumlah *special attributes*. Penetapan role dibahas di Bab 3 |
| Folder `Samples` tidak terlihat | Panel Repository tertutup | Buka kembali lewat menu **View**. Letak submenunya bisa berbeda antar versi |

## Latihan

### Latihan 1 (mudah): Menentukan jenis tugas

Tentukan jenis tugas untuk setiap masalah dan beri alasannya.

1. Bank ingin mengetahui apakah pemohon kredit akan **lancar** atau **macet**, berdasarkan data peminjam lama.
2. Pengelola gedung ingin memperkirakan **pemakaian listrik (kWh)** bulan depan.
3. Toko daring ingin membagi pelanggan menjadi beberapa segmen, tetapi **belum tahu** segmen apa saja yang ada.

### Latihan 2 (sedang): Mengenali label dan atribut

Buka `//Samples/data/Deals`, lalu buka tab **Statistics**. Jawab:

1. Berapa jumlah example dan atribut regulernya?
2. Atribut mana yang menjadi label, dan apa tipenya?
3. Apakah ada missing value?
4. Apa jenis tugas yang cocok?
5. Berapa baseline-nya jika kita selalu menebak kelas terbanyak?

### Latihan 3 (menantang): Rencana CRISP-DM

Perusahaan telekomunikasi kehilangan pelanggan setiap bulan (*churn*). Tim pemasaran ingin memberi penawaran khusus sebelum pelanggan berhenti. Tersedia data profil, lama berlangganan, tagihan, jumlah keluhan, dan status berhenti pelanggan tahun lalu.

Susun rencana untuk keenam tahap CRISP-DM. Sertakan jenis tugas, label, dan satu atribut yang berisiko menyebabkan data leakage.

## Jawaban

??? success "Jawaban Latihan 1"
    1. **Klasifikasi.** Yang diprediksi adalah kategori (lancar atau macet), dan data peminjam lama sudah berisi jawabannya.
    2. **Regresi.** Yang diprediksi adalah angka yang besarnya bermakna. Karena datanya berurutan menurut waktu, masalah ini juga bisa ditangani sebagai *time series* (Bab 18).
    3. **Clustering.** Kelompoknya belum diketahui dan tidak ada label. Jika segmennya sudah ditetapkan dan tersedia contoh pelanggan tiap segmen, tugasnya berubah menjadi klasifikasi.

??? success "Jawaban Latihan 2"
    **Langkah:** pada panel Repository, buka **Samples**, lalu **data**. Klik dua kali **Deals**, kemudian klik **Statistics**.

    ![Statistik Deals dengan Future Customer sebagai label binominal dan tiga atribut reguler](../assets/images/bab-01/09-statistik-deals.png)

    1. Ada **1.000 example** dan **3 atribut reguler**: `Age`, `Gender`, dan `Payment Method`.
    2. Labelnya **`Future Customer`**, bertipe Binominal. Barisnya berwarna hijau dan bertanda *Label*.
    3. **Tidak ada.** Kolom *Missing* bernilai 0 untuk semua atribut.
    4. **Klasifikasi**, karena labelnya terdiri atas dua kategori, `yes` dan `no`.
    5. Kelas terbanyak adalah `no` dengan 527 example, jadi baseline-nya 527 / 1.000 = **52,7%**.

    Baseline ini lebih rendah daripada Titanic (61,8%) karena kedua kelas pada `Deals` hampir seimbang.

??? success "Jawaban Latihan 3"
    Berikut contoh jawaban. Rencana Anda boleh berbeda selama alasannya jelas.

    | Tahap | Rencana |
    |---|---|
    | 1. Pemahaman bisnis | Menemukan pelanggan berisiko **sebelum** berhenti agar bisa diberi penawaran. Keberhasilan diukur dari pelanggan yang berhasil dipertahankan dibandingkan biaya penawaran |
    | 2. Pemahaman data | Memeriksa jumlah pelanggan, missing value, dan perbandingan yang berhenti dengan yang bertahan |
    | 3. Persiapan data | Mengisi nilai kosong, membuat atribut seperti keluhan per bulan, dan menetapkan label |
    | 4. Pemodelan | Mencoba beberapa algoritma klasifikasi, misalnya Decision Tree dan Logistic Regression |
    | 5. Evaluasi | Menguji pada data yang belum dilihat, dengan perhatian pada berapa banyak pelanggan churn yang tertangkap, bukan akurasi saja |
    | 6. Deployment | Membuat daftar pelanggan berisiko setiap bulan untuk tim pemasaran, lalu memantau hasilnya |

    - **Jenis tugas:** klasifikasi biner.
    - **Label:** status berhenti (ya atau tidak).
    - **Risiko data leakage:** misalnya "tanggal penutupan akun" atau "alasan berhenti". Keduanya baru terisi setelah pelanggan berhenti, sehingga tidak tersedia saat prediksi dibutuhkan.

    **Mengapa akurasi saja tidak cukup?** Misalkan hanya 5% pelanggan yang berhenti. Model yang selalu menebak "bertahan" mencapai akurasi 95%, tetapi tidak menemukan satu pun pelanggan berisiko. Masalah ini dibahas di Bab 9 dan 16.

## Ringkasan

- Data mining menemukan pola yang berguna dari data. Hasilnya berupa perkiraan yang perlu dievaluasi.
- Data science adalah payung yang luas; data mining fokus menemukan pola, machine learning menyediakan metodenya, dan BI memantau apa yang sudah terjadi.
- Satu baris disebut example, satu kolom disebut atribut, dan atribut yang ingin diprediksi disebut label.
- Ada label kategori berarti **klasifikasi**, dan ada label angka berarti **regresi**.
- Tanpa label, mencari kelompok berarti **clustering**, dan mencari item yang muncul bersama berarti **asosiasi**.
- Jenis tugas ditentukan oleh pertanyaan, bukan oleh datanya saja.
- CRISP-DM terdiri atas enam tahap yang boleh diulang: pemahaman bisnis, pemahaman data, persiapan data, pemodelan, evaluasi, dan deployment.
- Hitung baseline sebelum menilai sebuah model.

Di Bab 2, Anda akan mengenal antarmuka AI Studio secara lengkap dan menjalankan proses pertama dengan data Iris.
