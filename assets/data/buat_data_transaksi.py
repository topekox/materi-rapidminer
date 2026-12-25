"""Membuat data transaksi SINTETIS untuk Proyek 3. Bukan data pelanggan nyata."""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

acak = random.Random(1992)
AWAL, AKHIR = date(2025, 1, 1), date(2025, 12, 31)
# kelompok tersembunyi:
# (jumlah pelanggan, transaksi min-maks, hari sejak belanja terakhir, median belanja ribu rupiah)
KELOMPOK = [
    (60, (12, 30), (0, 30), 420),    # setia, nilai tinggi
    (140, (4, 11), (5, 100), 200),   # reguler
    (80, (1, 3), (0, 60), 130),      # baru
    (120, (2, 9), (150, 330), 170),  # lama tidak belanja
]

pelanggan = [k for k in KELOMPOK for _ in range(k[0])]
acak.shuffle(pelanggan)
baris = []
for nomor, (_, frek, jeda, median) in enumerate(pelanggan, 1):
    terakhir = AKHIR - timedelta(days=acak.randint(*jeda))
    mulai = max(AWAL, terakhir - timedelta(days=50)) if frek[1] <= 3 else AWAL
    tanggal = [terakhir] + [mulai + timedelta(days=acak.randint(0, (terakhir - mulai).days))
                            for _ in range(acak.randint(*frek) - 1)]
    skala = acak.lognormvariate(0, 0.3)
    for t in tanggal:
        nilai = round(median * skala * acak.lognormvariate(0, 0.4))
        baris.append([f"P{nomor:03d}", t.isoformat(), max(nilai, 15)])

baris.sort(key=lambda b: (b[1], b[0]))
baris = [[f"T{i:05d}", *b] for i, b in enumerate(baris, 1)]
retur = [[f"T{len(baris) + i:05d}", b[1], b[2], -b[3]]
         for i, b in enumerate(acak.sample(baris, 20), 1)]  # 20 retur (nilai negatif)
ganda = [list(b) for b in acak.sample(baris, 25)]           # 25 baris tercatat dua kali
semua = baris + retur + ganda
semua.sort(key=lambda b: (b[2], b[0]))

with open(Path(__file__).parent / "transaksi_toko.csv", "w", newline="") as f:
    tulis = csv.writer(f)
    tulis.writerow(["id_transaksi", "id_pelanggan", "tanggal", "total_belanja"])
    tulis.writerows(semua)
print(len(baris), len(semua))
