"""Membuat data rumah SINTETIS untuk Proyek 2. Bukan harga pasar sebenarnya."""
import csv
import random
from pathlib import Path

acak = random.Random(1992)
FOLDER = Path(__file__).parent
# harga dasar per m2 (juta rupiah): (bangunan, tanah)
TARIF = {"Pusat": (7.0, 6.0), "Pinggiran": (5.0, 3.5), "Desa": (3.5, 1.5)}
JARAK = {"Pusat": (1, 6), "Pinggiran": (7, 18), "Desa": (19, 35)}
KOLOM = ["kode_rumah", "lokasi", "luas_bangunan", "luas_tanah", "jumlah_kamar",
         "kamar_mandi", "usia_bangunan", "jarak_pusat_km", "garasi",
         "warna_cat", "nomor_blok", "harga_juta"]


def buat(kode):
    lokasi = acak.choices(list(TARIF), weights=[3, 5, 2])[0]
    lb = acak.randrange(36, 241, 3)
    lt = lb + acak.randrange(12, 151, 3)
    kamar = max(1, min(6, round(lb / 45 + acak.gauss(0.5, 0.6))))
    mandi = max(1, min(4, kamar - acak.choice([0, 1, 1, 2])))
    usia = acak.randint(0, 35)
    jarak = acak.randint(*JARAK[lokasi])
    garasi = "ya" if acak.random() < 0.55 else "tidak"
    per_bangunan, per_tanah = TARIF[lokasi]
    harga = (lb * per_bangunan * (1 - 0.014 * usia) + lt * per_tanah
             + 30 * mandi + (60 if garasi == "ya" else 0) - 4 * jarak
             + acak.gauss(0, 45))
    return [f"R{kode:04d}", lokasi, lb, lt, kamar, mandi, usia, jarak, garasi,
            acak.choice(["putih", "krem", "abu", "biru"]), acak.randint(1, 40),
            round(max(harga, 90))]


def simpan(nama, kolom, baris):
    with open(FOLDER / nama, "w", newline="") as f:
        tulis = csv.writer(f)
        tulis.writerow(kolom)
        tulis.writerows(baris)


latih = [buat(i) for i in range(1, 601)]
for baris in acak.sample(latih, 30):  # 30 usia bangunan sengaja dikosongkan
    baris[6] = ""
simpan("rumah_harga.csv", KOLOM, latih)
simpan("rumah_baru.csv", KOLOM[:-1], [buat(i)[:-1] for i in range(601, 611)])
