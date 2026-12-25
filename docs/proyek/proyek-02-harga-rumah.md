# Proyek 2: Prediksi Harga Rumah

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Angka bisa berbeda pada versi lain.

Teknik: regresi dan seleksi fitur. Bekal: [Bab 6](../bab/bab-06-transformasi-data.md), [Bab 10](../bab/bab-10-regresi.md), [Bab 13](../bab/bab-13-ensemble.md), dan [Bab 15](../bab/bab-15-seleksi-fitur.md).

## Masalah

Sebuah agen properti ingin **taksiran awal harga jual** rumah yang baru masuk, supaya penentuan harga tidak hanya mengandalkan perasaan. Taksiran harus disertai gambaran seberapa besar melesetnya.

```mermaid
flowchart LR
    A["rumah_harga"] --> B["Set Role"]
    B --> C["Cross Validation"]
    C --> D["Bandingkan model"]
    D --> E["Taksir rumah_baru"]
```

## Data

!!! warning "Data sintetis"
    Data proyek ini **dibuat oleh program** untuk latihan, bukan harga pasar sebenarnya. Jangan memakai angkanya untuk menilai rumah sungguhan.

Unduh dua berkas ini:

- [rumah_harga.csv](../assets/data/rumah_harga.csv): 600 rumah yang sudah diketahui harganya
- [rumah_baru.csv](../assets/data/rumah_baru.csv): 10 rumah tanpa harga, untuk ditaksir

Program pembuatnya juga tersedia: [buat_data_rumah.py](../assets/data/buat_data_rumah.py). Sebaiknya dibaca setelah proyek selesai, karena di dalamnya ada rumus harga yang sebenarnya.

| Atribut | Arti |
|---|---|
| `kode_rumah` | Kode unik |
| `lokasi` | `Pusat`, `Pinggiran`, atau `Desa` |
| `luas_bangunan`, `luas_tanah` | Dalam m² |
| `jumlah_kamar`, `kamar_mandi` | Jumlah |
| `usia_bangunan` | Tahun |
| `jarak_pusat_km` | Jarak ke pusat kota |
| `garasi` | `ya` atau `tidak` |
| `warna_cat`, `nomor_blok` | Warna cat dan nomor blok |
| `harga_juta` | Harga dalam juta rupiah (yang diprediksi) |

### Mengimpor

1. Klik **Import Data**, pilih **My Computer**, lalu pilih `rumah_harga.csv`.
2. Pada langkah format, pastikan **Column Separator** = `Comma ","`.

    ![Langkah format saat mengimpor CSV](../assets/images/proyek-02/01-import-format.png)

3. Pada langkah kolom, pastikan `kode_rumah`, `lokasi`, `garasi`, dan `warna_cat` bertipe *polynominal*, sedangkan kolom angka bertipe *integer*. Role belum perlu diatur.

    ![Tipe kolom saat mengimpor](../assets/images/proyek-02/02-import-kolom.png)

4. Simpan sebagai `//Local Repository/data/rumah_harga`.
5. Ulangi untuk `rumah_baru.csv`, simpan sebagai `rumah_baru`.

Buka `rumah_harga`, lalu **Statistics**.

![Statistik data: 600 baris, 30 usia bangunan kosong](../assets/images/proyek-02/03-statistik-data.png)

Yang perlu dicatat:

- 600 baris. Harga 103 sampai 3.912 juta, rata-rata sekitar 1.421 juta.
- `usia_bangunan` kosong pada **30 baris**.
- Lokasi: Pinggiran 296, Pusat 179, Desa 125.

Rata-rata harga per lokasi sangat berbeda: Pusat sekitar 2.150 juta, Pinggiran 1.316 juta, Desa 624 juta.

## Persiapan

| Langkah | Operator | Alasan |
|---|---|---|
| Menandai target dan identitas | **Set Role**: `harga_juta` = `label`, `kode_rumah` = `id` | Kode rumah tidak boleh ikut dipelajari |
| Mengisi usia yang kosong | **Replace Missing Values**: `attribute filter type = single`, `attribute = usia_bangunan`, `default = average` | Regresi linear membutuhkan nilai lengkap |
| Mengubah kategori menjadi angka | **Nominal to Numerical**: `coding type = dummy coding`, `use comparison groups` tidak dicentang | `lokasi`, `garasi`, `warna_cat` berupa teks |

Normalisasi tidak dilakukan: regresi linear menyesuaikan koefisien dengan skala atribut, dan model pohon hanya melihat urutan nilai.

Imputasi dan *dummy coding* diletakkan **di dalam Cross Validation**, supaya rata-rata usia dihitung dari data latih saja. **Group Models** menggabungkan kedua langkah itu dengan model, sehingga data uji diolah dengan cara yang sama ([Bab 16](../bab/bab-16-optimasi-validasi.md)).

## Model

### Proses utama

Buat proses `p2-linreg`:

1. **Retrieve** `//Local Repository/data/rumah_harga`.
2. **Set Role** seperti tabel di atas.
3. **Cross Validation**: `number of folds = 10`, `sampling type = shuffled sampling`, centang `use local random seed` (parameter lanjutan) dengan nilai `1992`.
4. Sambungkan port **per** dan **mod** milik Cross Validation ke **res**.

![Proses utama](../assets/images/proyek-02/04-proses-utama.png)

`stratified sampling` tidak dipakai karena label berupa angka, bukan kelas.

### Di dalam Cross Validation

Klik dua kali **Cross Validation**.

Panel **Training**:

1. **Replace Missing Values**, lalu **Nominal to Numerical**.
2. **Linear Regression**: `feature selection = none`.
3. **Group Models**: sambungkan secara berurutan port **pre** dari Replace Missing Values, port **pre** dari Nominal to Numerical, lalu port **mod** dari Linear Regression. Keluarannya ke port **mod** di tepi panel.

Panel **Testing**:

1. **Apply Model**.
2. **Performance (Regression)**: centang `root mean squared error`, `absolute error`, dan `squared correlation`.

![Isi Cross Validation](../assets/images/proyek-02/05-di-dalam-cross-validation.png)

Jalankan.

![Hasil regresi linear](../assets/images/proyek-02/06-hasil-linreg.png)

Buka tab **GroupedModel**, klik **LinearRegression**.

![Koefisien regresi linear](../assets/images/proyek-02/07-koefisien-linreg.png)

Cara membacanya:

- `lokasi = Desa` tidak tampil karena menjadi acuan. Dengan atribut lain sama, rumah di **Pusat** sekitar **1.281 juta** lebih mahal daripada di Desa, dan di **Pinggiran** sekitar **546 juta**.
- Tiap tambahan 1 m² tanah menambah sekitar 3,8 juta, dan 1 m² bangunan sekitar 3,9 juta.
- Tiap tahun usia bangunan mengurangi sekitar 9,9 juta.
- `jumlah_kamar`, `nomor_blok`, dan ketiga kolom warna cat tidak punya tanda bintang (*p-value* besar). Datanya tidak menunjukkan bahwa atribut itu berpengaruh.

### Seleksi fitur

Simpan proses sebagai `p2-seleksi`, lalu ubah panel Training: letakkan **Forward Selection** di antara Nominal to Numerical dan Linear Regression, dengan `maximal number of attributes = 15`.

![Forward Selection di dalam Cross Validation](../assets/images/proyek-02/08-forward-selection.png)

Di dalam Forward Selection, pasang **Cross Validation** kedua (`number of folds = 5`, `shuffled sampling`, seed `1992`) berisi **Linear Regression** (`feature selection = none`), **Apply Model**, dan **Performance (Regression)** dengan RMSE. Cara menyusunnya sama seperti di [Bab 15](../bab/bab-15-seleksi-fitur.md). Seleksi berada di dalam validasi luar, sehingga data uji tidak ikut memilih atribut.

Jalankan. Proses ini lebih lama karena banyak model yang dilatih.

![Atribut yang terpilih](../assets/images/proyek-02/09-atribut-terpilih.png)

`jumlah_kamar`, `nomor_blok`, serta tiga dari empat warna cat dibuang. `warna_cat = abu` masih lolos walaupun *p-value*-nya 0,227: seleksi otomatis bisa saja menyimpan atribut yang hanya kebetulan membantu sedikit.

![Hasil setelah seleksi](../assets/images/proyek-02/10-hasil-seleksi.png)

!!! note "Tentang daftar atribut ini"
    Tabel koefisien berasal dari model akhir yang dilatih pada seluruh data. Di tiap lipatan validasi, atribut yang terpilih bisa sedikit berbeda.

### Model pohon

Kembali ke `p2-linreg`, lalu ganti Linear Regression:

=== "p2-rf"

    **Random Forest**: `number of trees = 100`, `criterion = least_square`, `maximal depth = 10`, seed `1992`.

=== "p2-gbt"

    **Gradient Boosted Trees**: `number of trees = 200`, `maximal depth = 4`, `learning rate = 0.05`, centang `reproducible`, seed `1992`.

![Hasil Random Forest](../assets/images/proyek-02/11-hasil-random-forest.png)

![Hasil Gradient Boosted Trees](../assets/images/proyek-02/12-hasil-gbt.png)

## Evaluasi

Rata-rata 10 lipatan (RMSE dan MAE dalam juta rupiah):

| Model | RMSE | MAE | Squared correlation |
|---|---|---|---|
| Linear Regression | 184,8 ± 27,7 | 134,7 | 0,942 |
| Linear + Forward Selection | 184,4 ± 28,0 | 133,9 | 0,943 |
| Random Forest | 123,3 ± 17,2 | 92,3 | 0,978 |
| **Gradient Boosted Trees** | **86,0 ± 10,4** | **64,8** | **0,988** |

- **MAE** adalah rata-rata selisih taksiran dengan harga sebenarnya. **RMSE** memberi hukuman lebih besar pada kesalahan besar ([Bab 10](../bab/bab-10-regresi.md)).
- *Squared correlation* adalah kuadrat korelasi prediksi dengan label. Nilainya mirip R², tetapi tidak selalu sama.
- Seleksi fitur membuat model **lebih ringkas**, tetapi galatnya praktis tidak berubah: selisih 0,4 juta jauh lebih kecil daripada simpangan antarlipatan.
- Model pohon jauh lebih baik. Penjelasan yang masuk akal: harga per m² berbeda menurut lokasi, dan pengurangan karena usia bergantung pada luas bangunan. Pohon bisa menangkap **gabungan** seperti itu, sedangkan regresi linear memberi satu harga per m² yang sama untuk semua lokasi. Rumus di program pembuat data memang berbentuk demikian.

!!! warning "Skor tinggi ini tidak realistis untuk data nyata"
    Data sintetis disusun dari rumus yang teratur ditambah sedikit acak. Harga rumah sungguhan dipengaruhi banyak hal yang tidak tercatat, sehingga galatnya biasanya jauh lebih besar.

## Rekomendasi

### Menaksir rumah baru

Buat proses `p2-taksiran` yang melatih Gradient Boosted Trees pada **seluruh** 600 baris, lalu menerapkannya ke `rumah_baru`:

1. **Retrieve** `rumah_harga`, **Set Role**, **Replace Missing Values**, **Nominal to Numerical**, **Gradient Boosted Trees** (parameter sama seperti `p2-gbt`).
2. **Group Models**: port **pre**, **pre**, **mod** seperti sebelumnya.
3. **Retrieve** `rumah_baru`, lalu **Set Role** `kode_rumah` = `id`.
4. **Apply Model**: port **mod** dari Group Models, port **unl** dari langkah 3, keluaran **lab** ke **res**.

![Proses taksiran](../assets/images/proyek-02/13-proses-taksiran.png)

![Taksiran sepuluh rumah baru](../assets/images/proyek-02/14-hasil-taksiran.png)

| Kode | Taksiran (juta) | Kode | Taksiran (juta) |
|---|---|---|---|
| R0601 | 1.455 | R0606 | 970 |
| R0602 | 1.271 | R0607 | 899 |
| R0603 | 1.283 | R0608 | 1.325 |
| R0604 | 1.145 | R0609 | 816 |
| R0605 | 1.584 | R0610 | 1.187 |

### Saran untuk agen

1. Pakai **Gradient Boosted Trees** untuk taksiran awal.
2. Sampaikan taksiran sebagai **kisaran**, bukan satu angka. Sebagai pegangan kasar, ± 170 juta (sekitar dua kali RMSE). Untuk rumah murah, selisih sebesar ini relatif besar, jadi perlu diperiksa lebih teliti.
3. Keputusan akhir tetap pada penilai yang melihat rumahnya.
4. Jika perlu penjelasan per faktor kepada pelanggan, tunjukkan koefisien regresi linear, sambil menyebutkan bahwa akurasinya lebih rendah.
5. Jangan menaksir rumah di luar rentang data, misalnya bangunan di atas 240 m² atau lokasi baru.
6. Catat harga jual sebenarnya, bandingkan dengan taksiran secara berkala, lalu latih ulang ([Bab 20](../bab/bab-20-deployment-dokumentasi.md)).

## Kesalahan umum

| Gejala | Penyebab | Solusi |
|---|---|---|
| Regresi linear gagal karena atribut bertipe teks | Lupa **Nominal to Numerical** | Pasang sebelum model |
| Galat muncul saat **Apply Model** pada data uji | Langkah persiapan tidak ikut digabung | Sambungkan port **pre** ke **Group Models** |
| RMSE sangat kecil, mendekati nol | Kolom yang memuat harga ikut menjadi masukan | Periksa role dan daftar atribut |
| `kode_rumah` muncul sebagai atribut model | Belum diberi role `id` | Atur dengan **Set Role** |
| Forward Selection sangat lama | Ada validasi di dalam validasi | Tunggu, atau kurangi jumlah lipatan saat mencoba-coba |

## Latihan

### Latihan 1 (mudah)

Memakai koefisien pada model setelah seleksi fitur, berapa perubahan taksiran jika (a) luas tanah bertambah 50 m², dan (b) bangunan 10 tahun lebih tua?

### Latihan 2 (sedang)

Seorang rekan berkata, "Forward Selection lebih baik karena RMSE-nya turun dari 184,8 menjadi 184,4." Setujukah kamu? Lalu untuk apa seleksi fitur tetap berguna?

### Latihan 3 (menantang)

Bantu regresi linear agar harga per m² boleh berbeda per lokasi. Tambahkan **Generate Attributes** sebelum Cross Validation dengan empat atribut berikut, lalu bandingkan RMSE-nya.

```text
bangunan_pusat     = if(lokasi == "Pusat", luas_bangunan, 0)
bangunan_pinggiran = if(lokasi == "Pinggiran", luas_bangunan, 0)
tanah_pusat        = if(lokasi == "Pusat", luas_tanah, 0)
tanah_pinggiran    = if(lokasi == "Pinggiran", luas_tanah, 0)
```

Mengapa langkah ini boleh berada di luar Cross Validation?

## Jawaban

??? success "Jawaban Latihan 1"
    (a) 50 × 3,794 ≈ **naik 190 juta**. (b) 10 × (−9,917) ≈ **turun 99 juta**. Keduanya berlaku menurut model ini dengan atribut lain dianggap tetap.

??? success "Jawaban Latihan 2"
    Tidak. Selisih 0,4 juta sangat kecil dibanding simpangan antarlipatan (sekitar 28 juta), jadi keduanya praktis setara. Seleksi fitur tetap berguna karena model lebih ringkas: data yang perlu dikumpulkan lebih sedikit (misalnya nomor blok tidak perlu dicatat) dan model lebih mudah dijelaskan.

??? success "Jawaban Latihan 3"
    **Generate Attributes** menghitung tiap baris dari baris itu sendiri, tidak mengambil rata-rata atau informasi lain dari data, sehingga tidak menimbulkan *data leakage*.

    Yang diharapkan: RMSE lebih rendah daripada 184,8, karena model kini punya harga per m² tersendiri untuk tiap lokasi. Angkanya **belum diverifikasi**, jadi jalankan dan catat sendiri. Galatnya mungkin masih di atas Gradient Boosted Trees karena pengaruh usia terhadap luas bangunan belum ditangani.

## Ringkasan

- Regresi memprediksi angka. Ukur dengan **RMSE** dan **MAE** dalam satuan aslinya.
- Imputasi dan *dummy coding* dilakukan di dalam Cross Validation, lalu digabung dengan **Group Models**.
- Seleksi fitur membuang atribut yang tidak relevan, tetapi tidak otomatis menurunkan galat.
- Gradient Boosted Trees unggul karena menangkap gabungan antaratribut.
- Sampaikan taksiran sebagai kisaran, beserta batas pemakaiannya.
