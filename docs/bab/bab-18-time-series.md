# Bab 18: Time Series

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil di bab ini diambil dari **Rapidminer AI Studio Educational 2609** di macOS dengan extension **Time Series 11.0.0**. Nama operator, parameter, dan angka hasil bisa berbeda pada versi lain.

## Tujuan pembelajaran

Setelah menyelesaikan bab ini, Anda dapat:

1. mengenali tren dan pola musiman pada data berurutan waktu;
2. memisahkan komponen data dengan **Classic Decomposition**;
3. meramal dengan **Holt-Winters** dan **ARIMA**;
4. menilai ramalan dengan validasi berurutan (**Forecast Validation**);
5. mengubah deret waktu menjadi tabel biasa dengan **Windowing**.

## Konsep

| Istilah | Arti |
|---|---|
| **Time series** (deret waktu) | Data yang dicatat berurutan menurut waktu |
| **Tren** | Arah jangka panjang, naik atau turun |
| **Musiman** | Pola yang berulang dengan panjang tetap, misalnya setiap 12 bulan |
| **Periode** | Panjang satu putaran musiman |
| **Forecast** (ramalan) | Perkiraan nilai untuk waktu yang akan datang |
| **Horizon** | Berapa langkah ke depan yang diramal |
| **Holt-Winters** | Ramalan yang memperbarui level, tren, dan musiman secara bertahap |
| **ARIMA(p, d, q)** | Model yang memakai `p` nilai sebelumnya, `d` kali pembedaan, dan `q` galat sebelumnya |
| **Windowing** | Menjadikan beberapa nilai sebelumnya sebagai atribut untuk menebak nilai berikutnya |
| **Baseline** | Cara meramal paling sederhana, sebagai pembanding |

Perbedaan penting dengan bab sebelumnya: **urutan baris tidak boleh diacak.** Model hanya boleh belajar dari masa lalu untuk menebak masa depan.

## Persiapan

- **Dataset:** `//Samples/Time Series/data sets/Monthly Milk Production`, 168 baris bulanan, Januari 1962 sampai Desember 1975. Data ini berisi produksi susu per sapi, dipakai sebagai pengganti data penjualan bulanan karena polanya serupa.
- **Extension:** **Time Series**. Pada instalasi yang dipakai di bab ini, extension tersebut sudah ikut terpasang.
- **Bab prasyarat:** [Bab 9](bab-09-evaluasi-model.md) untuk validasi, [Bab 10](bab-10-regresi.md) untuk RMSE, MAE, dan Linear Regression.

### Preprocessing yang diperlukan

| Langkah | Diperlukan? | Alasan |
|---|---|---|
| Menentukan kolom waktu (`has indices`, `indices attribute = Date`) | Ya | Operator time series perlu tahu urutan waktunya |
| Mengisi nilai kosong dan menyamakan jarak waktu | Tidak | Data ini lengkap dan tercatat tiap bulan. Untuk data lain, lihat operator **Replace Missing Values (Series)** dan **Equalize Time Stamps** |
| **Normalize** | Tidak | Holt-Winters, ARIMA, dan Linear Regression pada satu deret tidak bergantung pada skala seperti k-NN |
| **Windowing** | Hanya Bagian E | Algoritma regresi biasa memerlukan bentuk tabel atribut dan label |
| Pembagian data berurutan | Ya | Mencegah model melihat masa depan (data leakage, lihat [Bab 16](bab-16-optimasi-validasi.md)) |

## Langkah detail

### Bagian A: melihat data

**Langkah 1.** Seret `Monthly Milk Production` dari repository ke proses, beri nama **Retrieve Milk**, sambungkan ke `res`, lalu jalankan.

![Data produksi susu bulanan](../assets/images/bab-18/01-data.png)

**Langkah 2.** Buka **Visualizations**, pilih `Plot type = Line`, `X-Axis column = Date`, dan kolom produksi susu sebagai nilai.

![Grafik garis: tren naik dengan pola tahunan](../assets/images/bab-18/02-grafik.png)

Ada dua pola: **tren** naik dari tahun ke tahun, dan **musiman** dengan puncak yang berulang setiap tahun.

### Bagian B: memisahkan tren dan musiman

**Langkah 3.** Sambungkan Retrieve Milk ke **Classic Decomposition**. Atur `has indices` dicentang, `indices attribute = Date`, `decomposition mode = multiplicative`, `seasonality = 12`, dan biarkan `attribute filter type = all`.

**Langkah 4.** Sambungkan port `dec` ke `res`. Jalankan dan simpan sebagai `bab-18-dekomposisi`.

![Proses Classic Decomposition](../assets/images/bab-18/03-proses-dekomposisi.png)

Hasilnya empat kolom angka: data asli, **tren**, **musiman**, dan **sisa** (*remainder*).

![Tabel hasil dekomposisi](../assets/images/bab-18/04-hasil-dekomposisi.png)

![Data asli dan garis tren](../assets/images/bab-18/05-grafik-tren.png)

Cara membacanya pada mode *multiplicative*: nilai musiman 1,147 (Mei) berarti produksi sekitar 14,7% di atas tren, dan 0,894 (November) sekitar 10,6% di bawah tren. Kolom tren kosong pada 6 bulan pertama dan 6 bulan terakhir karena dihitung dari rata-rata bulan di sekitarnya.

### Bagian C: meramal dengan Holt-Winters dan validasi berurutan

**Langkah 5.** Sambungkan Retrieve Milk ke **Forecast Validation**. Atur:

- `time series attribute` = kolom produksi susu
- `has indices` dicentang, `indices attribute = Date`
- `window size = 96` (belajar dari 8 tahun)
- `step size = 12`
- `horizon size = 12` (meramal 1 tahun)

![Parameter Forecast Validation](../assets/images/bab-18/06-forecast-validation.png)

Operator ini belajar dari 96 bulan, meramal 12 bulan sesudahnya, lalu bergeser 12 bulan. Pada data 168 bulan terjadi 6 putaran, yaitu 72 ramalan yang diuji.

**Langkah 6.** Klik dua kali operator itu. Di sisi Training pasang **Holt-Winters**, sambungkan `tra` ke `exa` dan `for` ke `mod`. Atur `alpha = 0,2`, `beta = 0,1`, `gamma = 0,3`, `period = 12`, dan `seasonality model = multiplicative`.

**Langkah 7.** Di sisi Testing pasang **Performance (Regression)** dengan `root mean squared error` dan `absolute error`. Sambungkan `tes` ke `lab`, `per` ke `per`, dan `exa` ke `tes`.

![Holt-Winters di sisi Training](../assets/images/bab-18/07-holt-winters.png)

**Langkah 8.** Di proses utama, sambungkan `per` dan `tes` ke `res`. Jalankan dan simpan sebagai `bab-18-hw`.

![Data asli dan ramalan pada data uji](../assets/images/bab-18/08-hasil-uji-hw.png)

![Holt-Winters multiplicative: RMSE 43,16](../assets/images/bab-18/09-performa-hw.png)

!!! note "Tanggal pada data uji"
    Kolom `Date` pada hasil uji bisa bergeser beberapa hari, misalnya 31 Desember untuk bulan Januari. Jangan menggabungkannya dengan data lain hanya berdasarkan tanggal persis.

### Bagian D: ARIMA dan baseline

**Langkah 9.** Buat proses yang sama, tetapi ganti Holt-Winters dengan **ARIMA**: `p = 1`, `d = 0`, `q = 1`, `estimate constant` dicentang, `main criterion = aic`. Simpan sebagai `bab-18-arima101`.

![ARIMA(1,0,1): RMSE 94,13](../assets/images/bab-18/11-performa-arima.png)

**Langkah 10.** Buat **baseline** dengan **Default Forecast**, `method = last value`: seluruh 12 bulan diramal sama dengan nilai terakhir data latih. Simpan sebagai `bab-18-baseline`.

![Default Forecast dengan method last value](../assets/images/bab-18/12-baseline.png)

![Baseline: RMSE 80,43](../assets/images/bab-18/13-performa-baseline.png)

ARIMA(1,0,1) ternyata **lebih buruk daripada baseline**. Model ini tidak memiliki komponen musiman. Karena itu baseline selalu perlu dihitung: angka RMSE sendirian tidak memberi tahu apakah suatu model berguna.

### Bagian E: Windowing dan Linear Regression

**Langkah 11.** Susun **Retrieve Milk**, **Windowing**, **Split Data**, **Linear Regression**, **Apply Model**, dan **Performance (Regression)**.

**Langkah 12.** Pada Windowing, atur `has indices` dicentang, `indices attribute = Date`, `window size = 12`, `step size = 1`, `create horizon (labels)` dicentang, `horizon attribute` = kolom produksi susu, dan `horizon size = 1`.

![Proses Windowing dan parameternya](../assets/images/bab-18/17-windowing.png)

**Langkah 13.** Pada Split Data, isi rasio `0.8` dan `0.2`, lalu pilih `sampling type = linear sampling` supaya urutan waktu terjaga. Sambungkan bagian pertama ke Linear Regression dan bagian kedua ke Apply Model.

**Langkah 14.** Jalankan dan simpan sebagai `bab-18-windowing`. Setiap baris kini berisi 12 bulan sebelumnya sebagai atribut dan bulan berikutnya sebagai label.

![Tabel hasil windowing beserta prediksi](../assets/images/bab-18/18-tabel-window.png)

![Windowing dan Linear Regression: RMSE 23,29](../assets/images/bab-18/19-performa-windowing.png)

!!! warning "Jangan bandingkan langsung dengan Bagian C"
    Di sini model meramal **1 bulan** ke depan dan selalu memakai 12 bulan data asli sebelumnya. Forecast Validation meramal **12 bulan** sekaligus, yang jauh lebih sulit.

### Bagian F: meramal masa depan

Setelah memilih model, latih dengan **seluruh** data. Pilihan di sini adalah Holt-Winters *additive*, yang paling kecil galatnya pada Latihan 1.

**Langkah 15.** Susun **Retrieve Milk**, **Holt-Winters** (`seasonality model = additive`, parameter lain seperti Langkah 6), dan **Apply Forecast**.

**Langkah 16.** Pada Apply Forecast, atur `forecast horizon = 24`, serta centang `add original time series` dan `add combined time series`.

![Proses Apply Forecast](../assets/images/bab-18/15-apply-forecast.png)

**Langkah 17.** Jalankan dan simpan sebagai `bab-18-ramal`. Hasilnya 192 baris: 168 data asli dan 24 ramalan.

![Grafik data asli disambung ramalan 24 bulan](../assets/images/bab-18/16-grafik-ramalan.png)

Bagian setelah 1976 adalah ramalan. Garis-garisnya bertumpuk karena kolom gabungan memuat data asli dan ramalan sekaligus.

## Contoh: merencanakan stok bulanan

Seorang pengelola koperasi ingin memperkirakan produksi 12 bulan ke depan untuk mengatur gudang dan pengiriman.

```mermaid
flowchart LR
    A["Data bulanan"] --> B["Lihat tren dan musiman"]
    B --> C["Forecast Validation"]
    C --> D["Bandingkan dengan baseline"]
    D --> E["Latih ulang dengan semua data"]
    E --> F["Apply Forecast"]
```

Hasil validasi 12 bulan ke depan (6 putaran):

| Model | RMSE | MAE |
|---|---|---|
| ARIMA(1,0,1) | 94,13 | 77,12 |
| Baseline nilai terakhir | 80,43 | 63,15 |
| Holt-Winters multiplicative | 43,16 | 39,63 |
| Holt-Winters additive | **22,67** | **21,16** |

Cara membacanya:

- MAE 21,16 berarti ramalan Holt-Winters additive rata-rata meleset sekitar 21 pon per sapi, pada data yang nilainya sekitar 550 sampai 970.
- Model yang memahami musiman jauh lebih baik daripada yang tidak.
- Nilai `alpha`, `beta`, dan `gamma` di sini tidak dioptimasi. Hasilnya bisa berubah jika nilainya diganti, dan parameternya bisa dicari dengan grid seperti di [Bab 16](bab-16-optimasi-validasi.md).

## Kesalahan umum

| Gejala | Penyebab | Cara mengatasi |
|---|---|---|
| Skor sangat bagus, tetapi ramalan nyata meleset | Data diacak saat dibagi | Pakai `linear sampling` atau Forecast Validation |
| Ramalan negatif atau sangat besar | Model tidak stabil, seperti ARIMA dengan `d = 1` pada Latihan 2 | Selalu lihat tabel atau grafik ramalan, jangan hanya angka RMSE |
| Ramalan hampir datar | Model tidak menangkap musiman | Pakai model musiman dan atur `period` yang benar |
| Operator menolak data | Kolom waktu belum dipilih | Centang `has indices` dan pilih `indices attribute` |
| Error karena data kurang panjang | `window size` terlalu besar, atau kurang dari dua periode untuk Holt-Winters | Sesuaikan ukuran window dan periode |

## Latihan

**Latihan 1 (mudah).** Ubah `seasonality model` pada Holt-Winters di Bagian C menjadi `additive`. Apakah RMSE membaik?

**Latihan 2 (sedang).** Pada ARIMA di Bagian D, ubah `d` menjadi 1. Lihat tabel hasil uji, bukan hanya RMSE. Apakah ramalannya masuk akal?

**Latihan 3 (menantang).** Pada Bagian E, ganti `linear sampling` menjadi `shuffled sampling` (seed 1992). Bandingkan RMSE dan jelaskan mengapa angkanya berbeda.

## Jawaban

??? success "Jawaban Latihan 1"
    Ya. RMSE turun dari 43,16 menjadi **22,67**, dan MAE dari 39,63 menjadi 21,16.

    ![Holt-Winters additive: RMSE 22,67](../assets/images/bab-18/14-latihan-performa-additive.png)

    Pada data ini, besar naik-turun musiman tampak kurang lebih tetap dari tahun ke tahun, sehingga bentuk penjumlahan (*additive*) lebih cocok. Pilih berdasarkan hasil validasi, bukan hanya dari tampilan grafik.

??? success "Jawaban Latihan 2"
    Tidak masuk akal. RMSE menjadi **16.153**, dan ramalannya melompat dari nilai negatif sampai puluhan ribu, padahal data asli berkisar 550 sampai 970.

    ![ARIMA dengan d = 1 menghasilkan ramalan yang meledak](../assets/images/bab-18/10-arima-meledak.png)

    Pembedaan (`d = 1`) secara teori membantu data bertren. Namun pada versi yang diuji, hasilnya tidak stabil pada data ini. Penyebab pastinya belum kami pastikan. Pelajarannya: periksa ramalan itu sendiri sebelum memakainya.

??? success "Jawaban Latihan 3"
    | Pembagian | RMSE | MAE |
    |---|---|---|
    | `linear sampling` | 23,29 | 18,75 |
    | `shuffled sampling` | 18,01 | 12,99 |

    ![Pembagian acak: RMSE 18,01](../assets/images/bab-18/20-latihan-performa-acak.png)

    Skor acak tampak lebih baik, tetapi tidak jujur. Baris latih bisa berasal dari bulan **setelah** baris uji, dan baris windowing yang berdekatan berbagi hampir semua nilainya. Model ikut melihat masa depan. Laporkan angka dari pembagian berurutan.

## Ringkasan

- Kenali tren dan musiman sebelum memilih model; **Classic Decomposition** memisahkannya.
- Nilai ramalan dengan **Forecast Validation**, tanpa mengacak urutan.
- Selalu bandingkan dengan **baseline**.
- **Windowing** memungkinkan algoritma regresi biasa dipakai untuk deret waktu.
- Periksa ramalannya, bukan hanya angka galat.
- Latih ulang dengan seluruh data sebelum **Apply Forecast**.

Di [Bab 19](bab-19-auto-model-turbo-prep.md), Anda akan mempelajari Auto Model dan Turbo Prep.
