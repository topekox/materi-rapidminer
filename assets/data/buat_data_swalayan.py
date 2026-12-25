"""Membuat data nota swalayan SINTETIS untuk Proyek 4. Bukan data penjualan nyata."""
import csv
import random
from pathlib import Path

acak = random.Random(1992)

# peluang sebuah produk dibeli tanpa kaitan dengan produk lain
DASAR = {
    "air mineral": 0.40, "beras": 0.10, "minyak goreng": 0.12, "susu uht": 0.11,
    "kerupuk": 0.09, "teh celup": 0.07, "roti tawar": 0.05, "selai cokelat": 0.02,
    "mentega": 0.03, "kopi bubuk": 0.04, "gula pasir": 0.06, "mi instan": 0.08,
    "telur": 0.09, "saus sambal": 0.04, "popok bayi": 0.01, "tisu basah": 0.03,
    "sampo": 0.03, "sabun mandi": 0.05, "pasta gigi": 0.05,
}
# kebiasaan yang ditanam: (peluang terjadi, produk utama, [(produk ikutan, peluang)])
KEBIASAAN = [
    (0.12, "roti tawar", [("selai cokelat", 0.75), ("mentega", 0.35)]),
    (0.11, "kopi bubuk", [("gula pasir", 0.70)]),
    (0.15, "mi instan", [("telur", 0.60), ("saus sambal", 0.30)]),
    (0.06, "popok bayi", [("tisu basah", 0.70)]),
    (0.08, "sampo", [("sabun mandi", 0.65), ("pasta gigi", 0.40)]),
]


def tulis_acak(nama):
    """Kasir tidak selalu menulis nama dengan cara yang sama."""
    r = acak.random()
    if r < 0.04:
        return nama.title()
    if r < 0.06:
        return nama.upper()
    return nama


baris, nota = [], 0
while nota < 3000:
    isi = {p for p, peluang in DASAR.items() if acak.random() < peluang}
    for peluang, utama, ikutan in KEBIASAAN:
        if acak.random() < peluang:
            isi.add(utama)
            isi.update(p for p, q in ikutan if acak.random() < q)
    if not isi:
        continue
    nota += 1
    for p in sorted(isi):
        baris.append([f"N{nota:05d}", tulis_acak(p), acak.choice([1, 1, 1, 2, 3])])

with open(Path(__file__).parent / "nota_swalayan.csv", "w", newline="") as f:
    tulis = csv.writer(f)
    tulis.writerow(["no_nota", "nama_produk", "jumlah"])
    tulis.writerows(baris)
print(nota, len(baris))
