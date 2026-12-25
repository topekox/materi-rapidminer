# Materi RapidMiner

Materi belajar RapidMiner (kini dikenal sebagai AI Studio) berbahasa Indonesia, dari pemula sampai praktisi. Setiap bab berisi konsep, langkah detail, screenshot dari aplikasi asli, contoh, latihan, dan jawabannya.

**Baca di sini:** <https://topekox.github.io/materi-rapidminer/>

Situs dibangun dengan [MkDocs](https://www.mkdocs.org/) + [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/).

## Daftar materi

| Bagian | Bab | Status |
|---|---|---|
| 1. Dasar | [Bab 1: Pengenalan Data Mining](docs/bab/bab-01-pengenalan-data-mining.md) | Tersedia |
| 1. Dasar | [Bab 2: Mengenal RapidMiner](docs/bab/bab-02-mengenal-rapidminer.md) | Tersedia |
| 1. Dasar | [Bab 3: Mengelola Data](docs/bab/bab-03-mengelola-data.md) | Tersedia |
| 1. Dasar | [Bab 4: Eksplorasi Data](docs/bab/bab-04-eksplorasi-data.md) | Tersedia |
| 2. Persiapan Data | [Bab 5: Pembersihan Data](docs/bab/bab-05-pembersihan-data.md) | Tersedia |
| 2. Persiapan Data | [Bab 6: Transformasi Data](docs/bab/bab-06-transformasi-data.md) | Tersedia |
| 2. Persiapan Data | [Bab 7: Penggabungan dan Ringkasan](docs/bab/bab-07-penggabungan-dan-ringkasan.md) | Tersedia |
| 3. Pemodelan | [Bab 8: Klasifikasi](docs/bab/bab-08-klasifikasi.md) | Tersedia |
| 3. Pemodelan | [Bab 9: Evaluasi Model](docs/bab/bab-09-evaluasi-model.md) | Tersedia |
| 3. Pemodelan | [Bab 10: Regresi](docs/bab/bab-10-regresi.md) | Tersedia |
| 3. Pemodelan | [Bab 11: Clustering](docs/bab/bab-11-clustering.md) | Tersedia |
| 3. Pemodelan | [Bab 12: Association Rules](docs/bab/bab-12-association-rules.md) | Tersedia |
| 4. Lanjutan | [Bab 13: Ensemble](docs/bab/bab-13-ensemble.md) | Tersedia |
| 4. Lanjutan | [Bab 14: SVM dan Neural Network](docs/bab/bab-14-svm-neural-network.md) | Tersedia |
| 4. Lanjutan | [Bab 15: Seleksi Fitur dan Reduksi Dimensi](docs/bab/bab-15-seleksi-fitur.md) | Tersedia |
| 4. Lanjutan | [Bab 16: Optimasi dan Validasi](docs/bab/bab-16-optimasi-validasi.md) | Tersedia, bagian SMOTE menyusul |
| 4. Lanjutan | Bab 17: Text Mining | Menunggu extension Text Processing |
| 4. Lanjutan | [Bab 18: Time Series](docs/bab/bab-18-time-series.md) | Tersedia |
| 4. Lanjutan | [Bab 19: Auto Model dan Turbo Prep](docs/bab/bab-19-auto-model-turbo-prep.md) | Tersedia |
| 4. Lanjutan | [Bab 20: Deployment dan Dokumentasi](docs/bab/bab-20-deployment-dokumentasi.md) | Tersedia |
| 5. Proyek Akhir | [Proyek 1: Prediksi Churn Pelanggan](docs/proyek/proyek-01-churn.md) | Tersedia |
| 5. Proyek Akhir | [Proyek 2: Prediksi Harga Rumah](docs/proyek/proyek-02-harga-rumah.md) | Tersedia |
| 5. Proyek Akhir | [Proyek 3: Segmentasi Pelanggan](docs/proyek/proyek-03-segmentasi.md) | Tersedia |
| 5. Proyek Akhir | [Proyek 4: Analisis Keranjang Belanja](docs/proyek/proyek-04-keranjang-belanja.md) | Tersedia |

Materi ditulis dengan Rapidminer AI Studio Educational 2609 di macOS. Nama menu dan operator bisa berbeda pada versi lain.

## Instalasi

```bash
git clone https://github.com/topekox/materi-rapidminer.git
cd materi-rapidminer
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Pengembangan

```bash
mkdocs serve              # http://127.0.0.1:8000
mkdocs build --strict     # build ke site/, harus lolos sebelum commit
```

| Lokasi | Isi |
|---|---|
| `docs/bab/` | Satu file per bab |
| `docs/assets/images/bab-XX/` | Screenshot per bab |
| `mkdocs.yml` | Konfigurasi dan navigasi |
| `CLAUDE.md` | Panduan penulisan dan kurikulum lengkap |

## Deploy

```bash
mkdocs gh-deploy --strict
```

Perintah ini membangun situs dan mengirimnya ke branch `gh-pages`, yang disajikan oleh GitHub Pages. Push ke `main` saja tidak memperbarui situs.

## Lisensi

[MIT](LICENSE)
