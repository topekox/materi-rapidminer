# Proyek 1: Prediksi Churn Pelanggan

!!! info "Versi yang dipakai"
    Langkah, screenshot, dan angka hasil diambil dari **Rapidminer AI Studio Educational 2609** di macOS. Angka bisa berbeda pada versi lain.

Teknik: klasifikasi pada data yang sangat tidak seimbang. Bekal: [Bab 8](../bab/bab-08-klasifikasi.md), [Bab 9](../bab/bab-09-evaluasi-model.md), [Bab 13](../bab/bab-13-ensemble.md), dan [Bab 16](../bab/bab-16-optimasi-validasi.md).

## Masalah

Sebuah perusahaan telekomunikasi ingin tahu pelanggan mana yang berisiko berhenti (**churn**), supaya tim layanan bisa menghubungi mereka lebih dulu. Kemampuan tim terbatas, jadi yang dibutuhkan adalah **daftar prioritas** yang pendek dan tidak melewatkan banyak pelanggan yang akan pergi.

```mermaid
flowchart LR
    A["Customer Data"] --> B["Buat label dan lama berlangganan"]
    B --> C["Cross Validation"]
    C --> D["Pilih model"]
    D --> E["Daftar prioritas"]
```

## Data

Datanya bawaan aplikasi, milik template **Churn Modeling**:

`//Templates and Tutorials/Templates/Churn Modeling/Customer Data`

Jalur ini tidak tampil di panel Repository, tetapi bisa diketik langsung pada parameter `repository entry` di **Retrieve**.

| Atribut | Arti |
|---|---|
| `Technology` | Jenis layanan: `4G`, `fiber`, `phone`, `landline` |
| `Age` | Umur |
| `CustomerSince` | Tanggal mulai berlangganan |
| `SupportCallsLastYear` | Jumlah panggilan ke layanan bantuan setahun terakhir |
| `AverageBill` | Rata-rata tagihan |
| `ChurnIndicator` | Angka penanda churn, 0 sampai 1,186 |

Ada 9.990 baris tanpa nilai kosong. Data ini tampak dibuat untuk latihan (misalnya ada umur 0 tahun), jadi jangan menarik kesimpulan bisnis nyata darinya.

## Persiapan

Buat proses `p1-siapkan`:

1. **Retrieve** data di atas.
2. **Numerical to Binominal**: `attribute filter type = single`, `attribute = ChurnIndicator`, `include special attributes` dicentang, `min = 0.0`, `max = 0.5`. Nilai dalam rentang itu menjadi `false`, selebihnya `true`. Batas 0,5 mengikuti template.
3. **Set Role**: `ChurnIndicator` = `label`.
4. **Generate Attributes**, atribut `TenureDays` (lama berlangganan sampai awal 2016):

    ```text
    date_diff(CustomerSince, date_parse_str("2016-01-01T00:00:00Z"), DATE_UNIT_DAY)
    ```

5. **Select Attributes**: `exclude attributes`, `CustomerSince`.
6. **Store**: `//Local Repository/data/p1-churn-siap`.

![Proses persiapan data](../assets/images/proyek-01/01-proses-persiapan.png)

Jalankan, lalu buka **Statistics**.

![Statistik data siap: 21 churn dari 9.990](../assets/images/proyek-01/02-statistik-data.png)

!!! warning "Sangat tidak seimbang"
    Hanya **21 dari 9.990** pelanggan (0,21%) yang churn. Model yang selalu menjawab `false` sudah benar 99,79%, padahal tidak berguna. Accuracy tidak bisa dipakai untuk memilih model di sini.

| Langkah | Alasan |
|---|---|
| Menyeimbangkan dengan **Sample**, hanya di bagian Training | Mencegah data leakage; data uji tetap seperti aslinya |
| Tanpa SMOTE | Operatornya ada di extension yang belum terpasang |
| Tanpa normalisasi | Pohon tidak memerlukannya, dan Logistic Regression menstandarkan sendiri |

## Model

Setiap model diuji dengan **Cross Validation** 10 fold, `stratified sampling`, `local random seed = 1992`. Di dalamnya, **Performance (Binominal Classification)** menampilkan `accuracy`, `precision`, `recall`, `f measure`, dan `AUC`. Kelas positif adalah `true`.

Empat percobaan:

| Proses | Isi bagian Training |
|---|---|
| `p1-tree` | **Decision Tree** (`gain_ratio`, `maximal depth = 10`) |
| `p1-tree-seimbang` | **Sample**, lalu Decision Tree yang sama |
| `p1-logreg` | **Sample**, lalu **Logistic Regression** |
| `p1-rf` | **Sample**, lalu **Random Forest** (100 pohon, `maximal depth = 10`, seed 1992) |

Parameter **Sample**: `sample = relative`, `balance data` dicentang, `sample ratio per class`: `true = 1.0` dan `false = 0.02`, seed 1992. Semua churn dipakai, sedangkan pelanggan yang bertahan hanya diambil 2%.

![Sample dipasang di dalam bagian Training](../assets/images/proyek-01/04-penyeimbangan-di-training.png)

## Evaluasi

Pada tiap hasil, buka tab **PerformanceVector → Description** agar semua metrik terlihat sekaligus.

**Decision Tree tanpa penyeimbangan**

![Hasil pohon tanpa penyeimbangan](../assets/images/proyek-01/03-hasil-pohon.png)

**Decision Tree dengan penyeimbangan**

![Hasil pohon dengan penyeimbangan](../assets/images/proyek-01/05-hasil-pohon-seimbang.png)

**Logistic Regression**

![Hasil Logistic Regression](../assets/images/proyek-01/06-hasil-logreg.png)

**Random Forest**

![Hasil Random Forest](../assets/images/proyek-01/07-hasil-random-forest.png)

Ringkasannya:

| Model | Churn tertangkap (dari 21) | Alarm palsu | Accuracy | AUC |
|---|---|---|---|---|
| Decision Tree | 8 | 7 | 99,80% | 0,771 |
| Decision Tree + Sample | 15 | 176 | 98,18% | 0,857 |
| Random Forest + Sample | 17 | 61 | 99,35% | 0,997 |
| **Logistic Regression + Sample** | **19** | 91 | 99,07% | 0,996 |

Cara membacanya:

- Model dengan accuracy tertinggi justru melewatkan 13 dari 21 pelanggan yang pergi.
- Logistic Regression menangkap paling banyak. Random Forest sedikit kalah, tetapi alarm palsunya lebih sedikit.
- Dengan hanya 21 kasus, tiap fold hanya berisi sekitar 2 churn. Simpangan baku recall mencapai 20 sampai 40 poin, jadi selisih 2 kasus antar model **belum meyakinkan**.
- Koefisien Logistic Regression punya galat baku sangat besar, jadi jangan menafsirkannya satu per satu.

Di proyek ini dipilih **Logistic Regression**, dengan alasan melewatkan pelanggan dianggap lebih mahal daripada satu panggilan yang tidak perlu.

## Rekomendasi

### Daftar prioritas

Proses `p1-prioritas`: **Retrieve** data siap → **Multiply**. Cabang pertama ke **Sample** lalu **Logistic Regression**. Cabang kedua ke **Apply Model**. Hasilnya diurutkan dengan **Sort** (`confidence(true)`, menurun), lalu diekspor dengan **Write CSV** ke folder Anda.

![Proses daftar prioritas](../assets/images/proyek-01/08-proses-prioritas.png)

![Pelanggan diurutkan dari risiko tertinggi](../assets/images/proyek-01/09-daftar-prioritas.png)

Model menandai 42 pelanggan, dan 50 teratas sudah memuat ke-21 pelanggan churn.

!!! warning "Angka ini terlalu optimistis"
    Model di sini dilatih lalu dipakai pada data yang sama. Untuk perkiraan kinerja pada pelanggan baru, pakai hasil Cross Validation: sekitar 19 dari 21 tertangkap dengan sekitar 91 alarm palsu.

### Tindakan yang disarankan

Pelanggan yang churn pada data ini berbeda jelas dari rata-rata:

| Ukuran (rata-rata) | Semua pelanggan | Yang churn |
|---|---|---|
| `SupportCallsLastYear` | 1,9 | 8,0 |
| `AverageBill` | 60,2 | 13,4 |
| `TenureDays` | 1.012 | 1.652 |

1. Hubungi 50 pelanggan teratas lebih dulu.
2. Pantau pelanggan lama yang sering menelepon bantuan dan tagihannya kecil, lalu cari tahu keluhan mereka.
3. Catat hasil tiap panggilan, supaya label berikutnya berasal dari kejadian nyata.
4. Latih ulang setelah data churn bertambah. 21 kasus terlalu sedikit.

## Latihan

**Latihan 1 (mudah).** Berapa accuracy model yang selalu menjawab `false`? Bandingkan dengan Decision Tree tanpa penyeimbangan.

**Latihan 2 (sedang).** Jika tim hanya sanggup menghubungi 80 orang tambahan yang ternyata tidak akan pergi, model mana yang Anda pilih?

**Latihan 3 (menantang).** Tanpa model, saring pelanggan dengan `SupportCallsLastYear >= 7` dan `AverageBill <= 30`. Berapa yang terjaring, dan berapa di antaranya churn?

## Jawaban

??? success "Jawaban Latihan 1"
    9.969 dari 9.990, yaitu **99,79%**. Decision Tree tanpa penyeimbangan mendapat 99,80%, hampir tidak lebih baik dalam accuracy, walaupun menangkap 8 churn.

??? success "Jawaban Latihan 2"
    **Random Forest**: alarm palsunya 61, di bawah batas 80, dan menangkap 17 churn. Logistic Regression (91) melewati batas.

??? success "Jawaban Latihan 3"
    Pasang **Filter Examples** pada `p1-churn-siap` dengan kedua syarat itu. Hasilnya **181** pelanggan, **19** di antaranya churn (dihitung dari file yang diekspor proses `p1-prioritas`).

    Aturan sederhana ini sudah cukup kuat, tetapi ambangnya dibaca dari data yang sama, sehingga angkanya juga optimistis. Model memberi urutan risiko, sedangkan aturan hanya memberi ya atau tidak.
