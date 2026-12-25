# Bab 3: Mengelola Data

!!! info "Versi yang dipakai"
    Langkah dan screenshot di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Nama menu dan tampilan wizard bisa berbeda pada versi lain.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. mengimpor file Excel dengan wizard **Import Data**;
2. memilih tipe data yang tepat untuk setiap kolom;
3. menentukan kolom mana yang menjadi `id` dan `label`;
4. mengatur role lewat wizard dan lewat operator **Set Role**;
5. menyimpan data ke repository, lalu memakainya kembali di proses lain.

## Konsep

### Mengapa data perlu diimpor?

File Excel dibuat untuk dibaca manusia. AI Studio memerlukan dua keterangan tambahan yang tidak tertulis jelas di Excel:

- **Tipe data:** isi kolom ini berupa angka, kategori, atau tanggal?
- **Role:** kolom ini dipakai untuk apa? Bahan prediksi, nomor pengenal, atau jawaban yang ingin ditebak?

Saat diimpor, data disalin ke repository bersama kedua keterangan itu. Proses berikutnya cukup mengambil data dari repository.

```mermaid
flowchart LR
    A["File Excel"] --> B["Import Data: tipe dan role"]
    B --> C["Repository: pelanggan"]
    C --> D["Set Role: label"]
    D --> E["Store: pelanggan_berlabel"]
```

!!! note "Salinan, bukan tautan"
    Data di repository adalah salinan. Jika file Excel diubah setelah diimpor, data di repository tidak ikut berubah. Anda perlu mengimpornya lagi.

### Tipe data

| Tipe | Isi | Contoh |
|---|---|---|
| **integer** | Bilangan bulat | Umur: 34 |
| **real** | Bilangan desimal | Berat: 52,5 |
| **polynominal** | Kategori, jumlah pilihannya bebas | Kota: Bandung, Medan, Surabaya |
| **binominal** | Kategori dengan tepat dua pilihan | Berhenti: ya, tidak |
| **date** | Tanggal | 13 Januari 2025 |
| **time** | Jam | 14:30 |
| **date_time** | Tanggal dan jam | 13 Januari 2025, 14:30 |

Tipe menentukan apa yang bisa dilakukan pada kolom itu. Rata-rata hanya bermakna untuk angka, sedangkan kategori dihitung frekuensinya.

!!! tip "Tidak semua angka adalah jumlah"
    Kode pos `40115` ditulis dengan angka, tetapi rata-rata kode pos tidak bermakna. Kolom seperti ini lebih tepat bertipe **polynominal**.

### Role

**Role** adalah peran sebuah atribut dalam analisis.

| Role | Arti | Dipakai model sebagai bahan prediksi? |
|---|---|---|
| **regular** | Atribut biasa. Ini nilai bawaan | Ya |
| **id** | Pengenal unik tiap baris | Tidak |
| **label** | Jawaban yang ingin diprediksi | Tidak, ini yang ditebak |

Atribut dengan role selain *regular* disebut **special attribute**. Di Results View, kolom `id` berwarna biru dan kolom `label` berwarna hijau.

**Mengapa `id` harus ditandai?** Nomor pelanggan 1001 tidak menjelaskan mengapa seseorang berhenti berlangganan. Jika dibiarkan *regular*, model bisa menghafal nomor itu alih-alih mempelajari polanya.

**Mengapa `label` harus ditandai?** Tanpa label, algoritma klasifikasi dan regresi tidak tahu kolom mana yang harus diprediksi.

### Dua cara mengatur role

| Cara | Kapan dipakai |
|---|---|
| **Change Role** di wizard import | Role sudah pasti dan berlaku untuk semua analisis, misalnya `id` |
| Operator **Set Role** di proses | Role bergantung pada tujuan analisis, misalnya `label` |

Bab ini memakai keduanya: `id` diatur di wizard, `label` diatur dengan **Set Role**.

## Persiapan

- **Dataset:** unduh dua file berikut. Seluruh isinya **data fiktif** yang dibuat untuk latihan.
    - [pelanggan.xlsx](../assets/data/bab-03/pelanggan.xlsx): 30 pelanggan, dipakai pada langkah detail
    - [rumah.xlsx](../assets/data/bab-03/rumah.xlsx): 20 rumah, dipakai pada Latihan 2
- **Extension:** tidak ada.
- **Bab prasyarat:** [Bab 2](bab-02-mengenal-rapidminer.md), terutama menarik data ke kanvas, menyambungkan port, dan menyimpan proses.

Isi `pelanggan.xlsx`:

| Kolom | Arti | Tipe | Role |
|---|---|---|---|
| `id_pelanggan` | Nomor pelanggan | integer | **id** |
| `jenis_kelamin` | P atau L | polynominal | regular |
| `umur` | Umur dalam tahun | integer | regular |
| `kota` | Kota tempat tinggal | polynominal | regular |
| `tanggal_daftar` | Tanggal mendaftar | date | regular |
| `total_belanja` | Total belanja dalam rupiah | integer | regular |
| `jumlah_keluhan` | Banyaknya keluhan | integer | regular |
| `berhenti` | Berhenti berlangganan? ya atau tidak | binominal | **label** |

## Langkah detail

### Bagian A: Mengimpor file Excel

**Langkah 1.** Pada panel **Repository**, klik **Import Data**.

![Halaman pertama wizard Import Data dengan pilihan My Computer dan Database](../assets/images/bab-03/01-import-pilih-sumber.png)

**Langkah 2.** Klik **My Computer**, karena filenya tersimpan di komputer.

**Langkah 3.** Buka folder tempat Anda menyimpan unduhan, lalu klik `pelanggan.xlsx`.

![File pelanggan.xlsx terpilih dan dikenali sebagai Excel](../assets/images/bab-03/02-import-pilih-file.png)

Di kanan bawah tertulis `The selected file will be imported as: Excel`. Jika jenisnya keliru, klik **Change**.

**Langkah 4.** Klik **Next**.

**Langkah 5.** Periksa sel yang akan diimpor.

![Pemilihan sheet, rentang sel, dan baris judul](../assets/images/bab-03/03-import-pilih-sel.png)

| Pengaturan | Nilai | Arti |
|---|---|---|
| **Sheet** | `Pelanggan` | Lembar yang diambil |
| **Cell range** | `A:H` | Kolom A sampai H |
| **Define header row** | dicentang, `1` | Baris 1 berisi nama kolom, bukan data |

Angka ditampilkan seperti `1001.000`. Ini hanya tampilan di halaman ini, karena tipe kolom baru ditentukan di halaman berikutnya.

**Langkah 6.** Klik **Next**.

### Bagian B: Mengatur tipe dan role di wizard

**Langkah 7.** Periksa tipe yang ditebak AI Studio. Tipe tertulis miring di bawah nama kolom.

![Halaman Format your columns dengan tipe setiap kolom](../assets/images/bab-03/04-import-format-kolom.png)

Tanda `?` menunjukkan **missing value**, yaitu sel yang kosong. Misalnya, `umur` pelanggan 1007 dan `kota` pelanggan 1012. Biarkan dulu, penanganannya dibahas di Bab 5.

**Langkah 8.** Klik ikon roda gigi di samping nama kolom `id_pelanggan`.

![Menu kolom berisi Change Type, Change Role, Rename column, dan Exclude column](../assets/images/bab-03/05-import-menu-kolom.png)

| Menu | Fungsi |
|---|---|
| **Change Type** | Mengganti tipe data |
| **Change Role** | Mengganti role |
| **Rename column** | Mengganti nama kolom |
| **Exclude column** | Tidak mengikutsertakan kolom |

**Langkah 9.** Klik **Change Role**.

**Langkah 10.** Isi dengan `id`, lalu klik **OK**.

![Dialog Change role berisi id](../assets/images/bab-03/06-import-role-id.png)

Kolom `id_pelanggan` menjadi biru dan tulisan *id* muncul di bawah tipenya.

**Langkah 11.** Klik ikon roda gigi pada kolom `berhenti`, lalu arahkan ke **Change Type**.

![Submenu Change Type dengan tujuh pilihan tipe data](../assets/images/bab-03/07-import-ubah-tipe.png)

**Langkah 12.** Pilih **binominal**, karena isinya hanya `ya` dan `tidak`.

![Kolom id_pelanggan berwarna biru dan kolom berhenti bertipe binominal](../assets/images/bab-03/08-import-siap.png)

**Langkah 13.** Pastikan di kanan bawah tertulis **no problems**, lalu klik **Next**.

### Bagian C: Menyimpan ke repository

**Langkah 14.** Buka **Local Repository**, lalu klik folder **data**.

**Langkah 15.** Biarkan **Name** berisi `pelanggan`. Nama ini diambil otomatis dari nama file.

![Lokasi penyimpanan di Local Repository, folder data](../assets/images/bab-03/09-import-simpan.png)

**Langkah 16.** Pastikan **Location** menunjukkan `//Local Repository/data/pelanggan`, lalu klik **Finish**.

![Data pelanggan terbuka di Results View](../assets/images/bab-03/10-hasil-import.png)

Data langsung terbuka di Results, dan `pelanggan` muncul di Local Repository. Keterangan di bawah tabel berbunyi `30 examples, 1 special attribute, 7 regular attributes`. Satu-satunya special attribute saat ini adalah `id_pelanggan`.

**Langkah 17.** Klik **Statistics** dan cocokkan hasilnya dengan file Excel.

![Statistik data pelanggan beserta jumlah missing value](../assets/images/bab-03/11-statistik-pelanggan.png)

Biasakan memeriksa tiga hal setelah mengimpor: jumlah baris, tipe setiap kolom, dan jumlah *Missing*.

### Bagian D: Menandai label dengan Set Role

**Langkah 18.** Buka menu **File**, pilih **New Process**, lalu pilih **Blank Process** jika jendela sambutan muncul.

**Langkah 19.** Tarik `pelanggan` dari `//Local Repository/data/` ke kanvas. Muncul operator **Retrieve pelanggan**.

**Langkah 20.** Pada panel **Operators**, ketik `set role`, lalu tekan ++enter++.

**Langkah 21.** Tarik **Set Role** ke kanvas, di kanan **Retrieve pelanggan**.

**Langkah 22.** Sambungkan `out` pada **Retrieve pelanggan** ke `exa` di sisi kiri **Set Role**.

**Langkah 23.** Klik **Set Role**, lalu klik **Edit List (0)...** pada parameter `set roles`.

**Langkah 24.** Pada **attribute name**, pilih `berhenti`.

**Langkah 25.** Pada **target role**, pilih `label`.

![Daftar set roles berisi atribut berhenti dengan target role label](../assets/images/bab-03/13-set-role-daftar.png)

Untuk mengatur beberapa atribut sekaligus, tambahkan baris dengan **Add Entry**.

**Langkah 26.** Klik **Apply**. Tombolnya berubah menjadi **Edit List (1)...**.

**Langkah 27.** Sambungkan `exa` di sisi kanan **Set Role** ke `res`.

![Retrieve pelanggan tersambung ke Set Role lalu ke port res](../assets/images/bab-03/12-set-role-tersambung.png)

!!! note "Port exa dan ori"
    Port `exa` mengeluarkan data yang sudah diubah. Port `ori` mengeluarkan data asli (*original*). Pastikan yang disambungkan adalah `exa`.

**Langkah 28.** Pilih **File**, lalu **Save Process as...**. Simpan di folder `processes` dengan nama `bab-03-set-role`, lalu klik **OK**.

![Penyimpanan proses bab-03-set-role di folder processes](../assets/images/bab-03/14-simpan-proses.png)

**Langkah 29.** Klik **Run**.

![Hasil Set Role: kolom berhenti berwarna hijau di sebelah id_pelanggan](../assets/images/bab-03/15-hasil-set-role.png)

Kolom `berhenti` menjadi hijau dan pindah ke samping `id_pelanggan`. Keterangannya kini `2 special attributes, 6 regular attributes`.

### Bagian E: Menyimpan hasil dengan Store

**Set Role** hanya mengubah data yang mengalir di dalam proses. Data `pelanggan` di repository tetap tanpa label. Agar hasilnya bisa dipakai proses lain, simpan dengan operator **Store**.

**Langkah 30.** Klik **Design**, lalu klik area kosong di kanvas supaya tidak ada operator yang terpilih.

**Langkah 31.** Cari `store` di panel **Operators**, lalu tarik **Store** ke kanan **Set Role**.

**Langkah 32.** Sambungkan `exa` pada **Set Role** ke `inp` pada **Store**. Sambungan lama ke `res` terputus otomatis.

**Langkah 33.** Sambungkan `thr` pada **Store** ke `res`. Port `thr` (*through*) meneruskan data yang sama.

**Langkah 34.** Klik **Store**, lalu isi parameter `repository entry` dengan `../data/pelanggan_berlabel`.

![Proses lengkap dengan operator Store dan parameter repository entry](../assets/images/bab-03/17-store.png)

Alamat ini bersifat **relatif** terhadap lokasi proses. Tanda `..` berarti naik satu folder: dari `processes` ke `Local Repository`, lalu masuk ke `data`.

**Langkah 35.** Pilih **File**, lalu **Save Process**.

**Langkah 36.** Klik **Run**.

**Langkah 37.** Klik dua kali `pelanggan_berlabel` di panel **Repository**.

![Data pelanggan_berlabel dibuka dari repository dengan role id dan label](../assets/images/bab-03/18-hasil-store.png)

Warna biru dan hijau tetap ada. Artinya, role ikut tersimpan.

!!! warning "Store menimpa data lama"
    Saat proses dijalankan ulang, **Store** langsung menimpa data dengan nama yang sama tanpa bertanya. Periksa `repository entry` sebelum menekan **Run**.

## Contoh: Menyiapkan data untuk prediksi pelanggan berhenti

Kasus: sebuah toko ingin tahu pelanggan mana yang cenderung berhenti berlangganan. Ini tugas **klasifikasi**, karena yang ditebak adalah kategori. Data harus disiapkan sebelum model dibuat.

```mermaid
flowchart LR
    A["Retrieve pelanggan"] -- "out ke exa" --> B["Set Role: berhenti = label"]
    B -- "exa ke inp" --> C["Store: pelanggan_berlabel"]
    C -- "thr ke res" --> D["Results"]
```

Statistik hasil proses `bab-03-set-role`:

![Statistik setelah Set Role dengan berhenti sebagai label](../assets/images/bab-03/16-statistik-set-role.png)

| Atribut | Role | Tipe | Missing | Ringkasan |
|---|---|---|---|---|
| `id_pelanggan` | id | Integer | 0 | 1001 sampai 1030 |
| `berhenti` | label | Binominal | 0 | ya 18, tidak 12 |
| `jenis_kelamin` | regular | Polynominal | 0 | P 18, L 12 |
| `umur` | regular | Integer | 2 | 19 sampai 56, rata-rata 37,75 |
| `kota` | regular | Polynominal | 1 | Terbanyak Surabaya (15) |
| `tanggal_daftar` | regular | Date-time | 0 | 12 Januari 2024 sampai 2 November 2025 |
| `total_belanja` | regular | Integer | 0 | 70.000 sampai 920.000, rata-rata 605.000 |
| `jumlah_keluhan` | regular | Integer | 0 | 0 sampai 6, rata-rata 3,533 |

**Cara membacanya:**

- **Susunan role sudah tepat untuk klasifikasi**, karena ada satu label dan enam atribut reguler sebagai bahan prediksi.
- **Baseline-nya 60%.** Jika kita selalu menebak `ya`, tebakan benar 18 dari 30. Model yang baik harus lebih tinggi dari itu.
- **Ada tiga sel kosong:** dua di `umur` dan satu di `kota`. Sel ini perlu ditangani sebelum pemodelan.
- **Rata-rata `id_pelanggan` (1015,5) tidak bermakna.** Aplikasi tetap menghitungnya karena tipenya angka.
- **Nilai *Positive* pada `berhenti` adalah `tidak`**, bukan `ya`. Pada data ini, nilai yang muncul lebih dulu (`ya`) tercatat sebagai *Negative*. Hal ini berpengaruh saat menghitung precision dan recall di Bab 9. Latihan 3 membahas cara membaliknya.

!!! note "Date atau Date-time?"
    Di wizard, `tanggal_daftar` bertipe *date*, tetapi Statistics menampilkannya sebagai *Date-time*. Nilai tanggalnya tetap sama.

## Kesalahan umum

| Masalah | Penyebab | Cara mengatasi |
|---|---|---|
| Nama kolom ikut menjadi baris data | **Define header row** tidak dicentang atau nomornya salah | Centang dan isi nomor baris judul |
| Kolom yang diimpor kurang atau salah lembar | **Sheet** atau **Cell range** tidak sesuai | Periksa **Sheet**, lalu klik **Select All** |
| Kolom angka terbaca sebagai polynominal | Ada teks di antara angka, misalnya `20 tahun` | Rapikan di Excel, atau ubah tipenya lewat **Change Type** |
| Data tersimpan di folder yang salah | Folder yang terpilih bukan `data` | Periksa baris **Location** sebelum **Finish** |
| Label tidak berwarna hijau di Results | Role belum diatur, atau yang tersambung adalah port `ori` | Periksa **Edit List** dan sambungkan port `exa` |
| Role hilang saat data dipakai di proses lain | **Set Role** hanya berlaku di dalam proses | Simpan hasilnya dengan **Store** |
| Muncul operator ganda, misalnya **Set Role (2)** | ++enter++ ditekan saat sebuah operator sudah terpilih di hasil pencarian | Hapus operator ganda dengan ++backspace++ |
| **Store** ada di kanvas, tetapi data tidak tersimpan | Garis hanya lewat di belakang operator, tidak tersambung ke `inp` | Tarik sambungan ke `inp` secara manual |

## Latihan

### Latihan 1 (mudah): Menentukan tipe dan role

Sebuah klinik ingin memprediksi apakah pasien akan datang sesuai janji. Tentukan tipe dan role setiap kolom:

| Kolom | Contoh isi |
|---|---|
| `no_rekam_medis` | RM-0231 |
| `umur` | 45 |
| `berat_badan` | 61,5 |
| `poli` | Gigi, Anak, Umum |
| `tanggal_janji` | 3 Maret 2025 |
| `hadir` | ya, tidak |

### Latihan 2 (sedang): Mengimpor data rumah

Impor `rumah.xlsx` ke `//Local Repository/data/rumah`. Tujuannya adalah memprediksi harga rumah.

1. Kolom mana yang menjadi `id` dan mana yang menjadi `label`?
2. Atur kedua role itu langsung di wizard. Berapa jumlah special attribute dan atribut regulernya?
3. Berapa harga terendah, tertinggi, dan rata-ratanya?
4. Apakah ini klasifikasi atau regresi? Jelaskan.

### Latihan 3 (menantang): Membalik nilai positif

Toko ingin fokus pada pelanggan yang **berhenti**, sehingga `ya` seharusnya menjadi nilai *Positive*. Tambahkan operator **Remap Binominals** setelah **Store** pada proses `bab-03-set-role`, lalu atur parameternya.

1. Parameter apa saja yang perlu diisi?
2. Mengapa **include special attributes** harus dicentang?
3. Apakah jumlah `ya` dan `tidak` berubah?

## Jawaban

??? success "Jawaban Latihan 1"
    | Kolom | Tipe | Role | Alasan |
    |---|---|---|---|
    | `no_rekam_medis` | polynominal | id | Unik untuk setiap pasien dan mengandung huruf |
    | `umur` | integer | regular | Bilangan bulat |
    | `berat_badan` | real | regular | Bilangan desimal |
    | `poli` | polynominal | regular | Kategori dengan lebih dari dua pilihan |
    | `tanggal_janji` | date | regular | Tanggal tanpa jam |
    | `hadir` | binominal | label | Dua pilihan, dan inilah yang diprediksi |

    Jika satu pasien bisa memiliki beberapa janji, `no_rekam_medis` tidak lagi unik per baris. Dalam kasus itu, nomor janji lebih tepat dijadikan `id`.

??? success "Jawaban Latihan 2"
    **Langkah:**

    1. Klik **Import Data**, lalu **My Computer**, dan pilih `rumah.xlsx`.
    2. Klik **Next** dua kali sampai halaman *Format your columns*.
    3. Klik roda gigi `kode_rumah`, pilih **Change Role**, isi `id`, lalu klik **OK**.
    4. Klik roda gigi `harga_juta`, pilih **Change Role**, isi `label`, lalu klik **OK**.
    5. Klik **Next**, pilih folder **data** di Local Repository, lalu klik **Finish**.
    6. Buka **Statistics**.

    ![Statistik data rumah dengan kode_rumah sebagai id dan harga_juta sebagai label](../assets/images/bab-03/19-latihan-rumah.png)

    **Hasil:**

    1. `kode_rumah` menjadi **id** dan `harga_juta` menjadi **label**.
    2. Ada **2 special attribute** dan **4 atribut reguler**: `luas_bangunan`, `jumlah_kamar`, `lokasi`, dan `usia_bangunan`. Jumlah barisnya 20.
    3. Harga terendah **375 juta**, tertinggi **1.400 juta**, dan rata-ratanya **859,3 juta**.
    4. **Regresi**, karena labelnya berupa angka, bukan kategori.

??? success "Jawaban Latihan 3"
    **Langkah:**

    1. Buka proses `bab-03-set-role`.
    2. Cari `remap binominals`, lalu tarik **Remap Binominals** ke kanvas.
    3. Sambungkan `thr` pada **Store** ke `exa` di sisi kiri **Remap Binominals**.
    4. Sambungkan `exa` di sisi kanan **Remap Binominals** ke `res`.
    5. Atur parameternya:

        | Parameter | Nilai |
        |---|---|
        | `attribute filter type` | `all` |
        | `include special attributes` | dicentang |
        | `negative value` | `tidak` |
        | `positive value` | `ya` |

    6. Klik **Run**, lalu buka **Statistics**.

    ![Proses dengan Remap Binominals dan parameternya](../assets/images/bab-03/20-latihan-remap.png)

    ![Statistik setelah Remap Binominals: Negative tidak, Positive ya](../assets/images/bab-03/21-hasil-remap.png)

    **Hasil:**

    1. Yang diisi adalah `negative value`, `positive value`, dan `include special attributes`.
    2. `berhenti` memiliki role `label`, jadi termasuk special attribute. Pilihan atribut hanya mencakup atribut reguler, kecuali kotak itu dicentang.
    3. **Tidak berubah.** Tetap `ya` 18 dan `tidak` 12. Yang berubah hanya penandaan mana yang positif dan negatif.

    Nilai `all` aman di sini karena `berhenti` satu-satunya atribut binominal. Karena operator ini diletakkan setelah **Store**, hasilnya tidak ikut tersimpan di `pelanggan_berlabel`.

## Ringkasan

- **Import Data** menyalin file ke repository lewat lima halaman: sumber, file, sel, format kolom, dan lokasi simpan.
- **Tipe data** menjelaskan isi kolom, sedangkan **role** menjelaskan kegunaannya.
- `id` mengenali baris, `label` adalah jawaban yang diprediksi, dan sisanya atribut *regular*.
- Role bisa diatur di wizard atau dengan operator **Set Role**.
- **Set Role** tidak mengubah data di repository. Gunakan **Store** untuk menyimpan hasilnya.
- Setelah mengimpor, selalu periksa jumlah baris, tipe, dan missing value.

Di [Bab 4](bab-04-eksplorasi-data.md), Anda akan menjelajahi data lebih dalam dengan statistik, grafik, dan korelasi.
