import time
import random
import math
from collections import deque

destinasi = [
    ("Tanah Lot", 40, 2.0, 4.6),
    ("Uluwatu Temple", 40, 2.0, 4.6),
    ("Garuda Wisnu Kencana", 150, 3.0, 4.5),
    ("Desa Wisata Penglipuran", 50, 2.0, 4.8),
    ("Tegallalang Rice Terrace", 15, 1.5, 4.4),
    ("Sacred Monkey Forest Ubud", 100, 2.0, 4.5),
    ("Ulun Danu Beratan", 40, 2.0, 4.6),
    ("Jatiluwih Rice Terrace", 75, 2.5, 4.8),
    ("Bali Bird Park", 385, 3.0, 4.6),
    ("Waterboom Bali", 610, 4.0, 4.7),
    ("Tirta Gangga", 90, 2.5, 4.6),
    ("Pantai Pandawa", 15, 2.0, 4.6),
    ("Pantai Melasti", 10, 2.0, 4.8),
    ("Pura Besakih", 100, 1.5, 4.5),
    ("Tirta Empul", 75, 2.0, 4.6),
    ("Air Terjun Tegenungan", 30, 2.0, 4.4),
    ("Bali Safari Park", 185, 5.0, 4.5),
    ("Pasar Seni Ubud", 0, 1.5, 4.0),
    ("Pantai Seminyak", 0, 2.0, 4.5),
    ("Goa Gajah", 50, 1.5, 4.2)
]

# SKENARIO PENGUJIAN
skenario = [
    ("Skenario A", 150, 4.0),
    ("Skenario B", 300, 8.0),
    ("Skenario C", 500,  12.0),
]

# FUNGSI BANTU
def tampilkan_dataset():
    print("\n=== Daftar 20 Destinasi Wisata Bali ===")
    print(f"{'No':<4} {'Nama Destinasi':<32} {'Biaya':>9} {'Durasi':>8} {'Rating':>7}")
    print("-" * 62)
    for i, (nama, biaya, durasi, rating) in enumerate(destinasi, 1):
        print(f"{i:<4} {nama:<32} Rp{biaya:>4}rb   {durasi:>4.1f}j   {rating:>5.1f}")

def total_biaya(terpilih):
    return sum(destinasi[i][1] for i in terpilih)

def total_durasi(terpilih):
    return sum(destinasi[i][2] for i in terpilih)

def total_rating(terpilih):
    return sum(destinasi[i][3] for i in terpilih)

def masih_muat(terpilih, budget, durasi_max):
    return (total_biaya(terpilih) <= budget and
            total_durasi(terpilih) <= durasi_max)

def tampilkan_hasil(nama_algo, terpilih, budget, durasi_max, waktu_detik):
    print(f"\n=== Hasil Pencarian ({nama_algo}) ===")
    if terpilih:
        for no, i in enumerate(sorted(terpilih), 1):
            nama, biaya, durasi, rating = destinasi[i]
            print(f"{nama:<32} | Rp{biaya:>4}rb | {durasi:>4.1f}j | rating {rating}")
        print(f"{'─' * 62}")
        print(f"Total  : Rp{total_biaya(terpilih)}rb | "
              f"{total_durasi(terpilih):.1f}j | "
              f"rating {total_rating(terpilih):.1f}")
        print(f"Batas  : Rp{budget}rb | {durasi_max:.1f}j")
        print(f"Jumlah destinasi terpilih : {len(terpilih)}")
    else:
        print("Tidak ada destinasi yang memenuhi batasan.")
    print(f"Waktu eksekusi {nama_algo}: {waktu_detik:.6f} detik")


# ALGORITMA 1: GREEDY
def greedy(budget, durasi_max):
    urutan = sorted(range(len(destinasi)),
                    key=lambda i: destinasi[i][3],
                    reverse=True)

    terpilih    = []
    sisa_budget = budget
    sisa_durasi = durasi_max

    for i in urutan:
        biaya_i  = destinasi[i][1]
        durasi_i = destinasi[i][2]
        if biaya_i <= sisa_budget and durasi_i <= sisa_durasi:
            terpilih.append(i)
            sisa_budget -= biaya_i
            sisa_durasi -= durasi_i

    return terpilih

# ALGORITMA 2: BFS (Breadth-First Search)
def bfs(budget, durasi_max):
    solusi_terbaik = []
    rating_terbaik = 0
    
    antrian = deque()
    antrian.append(([], 0))

    while antrian:
        terpilih, idx_mulai = antrian.popleft()

        # Perbarui solusi 
        r = total_rating(terpilih)
        if r > rating_terbaik:
            rating_terbaik = r
            solusi_terbaik = terpilih[:]

        # Tambahkan setiap destinasi
        for i in range(idx_mulai, len(destinasi)):
            kandidat = terpilih + [i]
            if masih_muat(kandidat, budget, durasi_max):
                antrian.append((kandidat, i + 1))

    return solusi_terbaik


# ALGORITMA 3: DFS (Depth-First Search)

dfs_solusi_terbaik = []
dfs_rating_terbaik = 0

def dfs_rekursi(idx, terpilih, sisa_budget, sisa_durasi):
    global dfs_solusi_terbaik, dfs_rating_terbaik

    r = total_rating(terpilih)
    if r > dfs_rating_terbaik:
        dfs_rating_terbaik = r
        dfs_solusi_terbaik = terpilih[:]

    # Menambahkan setiap destinasi selanjutnya
    for i in range(idx, len(destinasi)):
        biaya_i  = destinasi[i][1]
        durasi_i = destinasi[i][2]

        if biaya_i <= sisa_budget and durasi_i <= sisa_durasi:
            terpilih.append(i)
            # Rekursi mendalam ke destinasi berikutnya
            dfs_rekursi(i + 1, terpilih,
                        sisa_budget - biaya_i,
                        sisa_durasi - durasi_i)
            terpilih.pop()  # backtrack

def dfs(budget, durasi_max):
    global dfs_solusi_terbaik, dfs_rating_terbaik

    # Reset sebelum mulai
    dfs_solusi_terbaik = []
    dfs_rating_terbaik = 0

    dfs_rekursi(0, [], budget, durasi_max)

    return dfs_solusi_terbaik[:]


# DYNAMIC PROGRAMMING
def dynamic_programming(budget, durasi_max):

    memo = {}

    def dp(i, sisa_budget, sisa_durasi):

        # Basis
        if i == len(destinasi):
            return 0

        state = (i, sisa_budget, sisa_durasi)

        if state in memo:
            return memo[state]

        # Pilihan 1: tidak ambil destinasi
        terbaik = dp(i + 1, sisa_budget, sisa_durasi)

        nama, biaya, durasi, rating = destinasi[i]

        # Pilihan 2: ambil destinasi
        if biaya <= sisa_budget and durasi <= sisa_durasi:

            nilai = rating + dp(
                i + 1,
                sisa_budget - biaya,
                sisa_durasi - durasi
            )

            if nilai > terbaik:
                terbaik = nilai

        memo[state] = terbaik
        return terbaik

    # Hitung rating maksimum
    rating_maks = dp(0, budget, durasi_max)

    # Rekonstruksi solusi
    terpilih = []

    i = 0
    sisa_budget = budget
    sisa_durasi = durasi_max

    while i < len(destinasi):

        sekarang = dp(i, sisa_budget, sisa_durasi)
        tanpa_ambil = dp(i + 1, sisa_budget, sisa_durasi)

        if sekarang != tanpa_ambil:

            terpilih.append(i)

            biaya = destinasi[i][1]
            durasi = destinasi[i][2]

            sisa_budget -= biaya
            sisa_durasi -= durasi

        i += 1

    return terpilih

# ALGORITMA 5: SIMULATED ANNEALING
def solusi_awal_acak(budget, durasi_max):

    indeks = list(range(len(destinasi)))
    random.shuffle(indeks)

    solusi = []

    for i in indeks:

        kandidat = solusi + [i]

        if masih_muat(kandidat, budget, durasi_max):
            solusi.append(i)

    return solusi


def simulated_annealing(budget, durasi_max):

    # Parameter SA
    random.seed(42)
    suhu = 100
    suhu_min = 0.01
    alpha = 0.95
    iterasi_per_suhu = 100

    solusi_now = solusi_awal_acak(budget, durasi_max)

    rating_now = total_rating(solusi_now)

    solusi_terbaik = solusi_now[:]
    rating_terbaik = rating_now

    while suhu > suhu_min:

        for _ in range(iterasi_per_suhu):

            kandidat = solusi_now[:]

            aksi = random.randint(1, 3)

            # Tambah destinasi
            if aksi == 1:

                belum_dipilih = []

                for i in range(len(destinasi)):
                    if i not in kandidat:
                        belum_dipilih.append(i)

                if belum_dipilih:
                    kandidat.append(
                        random.choice(belum_dipilih)
                    )

            # Hapus destinasi
            elif aksi == 2:

                if kandidat:
                    kandidat.remove(
                        random.choice(kandidat)
                    )

            # Tukar destinasi
            else:

                if kandidat:
                    kandidat.remove(
                        random.choice(kandidat)
                    )

                    belum_dipilih = []

                    for i in range(len(destinasi)):
                        if i not in kandidat:
                            belum_dipilih.append(i)

                    if belum_dipilih:
                        kandidat.append(
                            random.choice(belum_dipilih)
                        )

            # Harus memenuhi budget & durasi
            if not masih_muat(
                kandidat,
                budget,
                durasi_max
            ):
                continue

            rating_kandidat = total_rating(kandidat)

            delta = rating_kandidat - rating_now

            # Solusi lebih baik
            if delta > 0:
                solusi_now = kandidat[:]
                rating_now = rating_kandidat

            # Solusi lebih buruk
            else:
                probabilitas = math.exp(
                    delta / suhu)

                if random.random() < probabilitas:

                    solusi_now = kandidat[:]
                    rating_now = rating_kandidat

            if rating_now > rating_terbaik:

                rating_terbaik = rating_now
                solusi_terbaik = solusi_now[:]

        # Pendinginan
        suhu *= alpha

    return solusi_terbaik

# PROGRAM UTAMA

if __name__ == "__main__":
    print("=" * 62)
    print("  OPTIMASI PAKET WISATA BALI")
    print("  Greedy | BFS | DFS | Dynamic Programming | Simulated Annealing")
    print("=" * 62)

    tampilkan_dataset()

    # Jalankan semua skenario
    for nama_skenario, budget, durasi_max in skenario:

        print(f"\n\n{'=' * 62}")
        print(f"  {nama_skenario.upper()}")
        print(f"  Budget: Rp{budget * 1000:,}  |  Durasi: {durasi_max:.0f} jam")
        print(f"{'=' * 62}")

        # ---- 1. Greedy ----
        start = time.time()
        hasil_greedy = greedy(budget, durasi_max)
        waktu_greedy = time.time() - start
        tampilkan_hasil("Greedy", hasil_greedy,
                        budget, durasi_max, waktu_greedy)

        # ---- 2. BFS ----
        start = time.time()
        hasil_bfs = bfs(budget, durasi_max)
        waktu_bfs = time.time() - start
        tampilkan_hasil("BFS", hasil_bfs,
                        budget, durasi_max, waktu_bfs)

        # ---- 3. DFS ----
        start = time.time()
        hasil_dfs = dfs(budget, durasi_max)
        waktu_dfs = time.time() - start
        tampilkan_hasil("DFS", hasil_dfs,
                        budget, durasi_max, waktu_dfs)

        # ---- 4. Dynamic Programming ----
        start = time.time()
        hasil_dp = dynamic_programming(budget, durasi_max)
        waktu_dp = time.time() - start
        tampilkan_hasil("Dynamic Programming", hasil_dp,
                        budget, durasi_max, waktu_dp)

        # ---- 5. Simulated Annealing ----
        start = time.time()
        hasil_sa = simulated_annealing(budget, durasi_max)
        waktu_sa = time.time() - start
        tampilkan_hasil("Simulated Annealing", hasil_sa,
                        budget, durasi_max, waktu_sa)

        # ---- Tabel Ringkasan ----
        print(f"\n{'=' * 62}")
        print(f"  RINGKASAN {nama_skenario.upper()}")
        print(f"{'=' * 62}")
        print(f"{'Algoritma':<26} {'Rating':>8} {'Biaya':>9} "
              f"{'Durasi':>8} {'Waktu':>14}")
        print("-" * 62)

        semua = [
            ("Greedy", hasil_greedy, waktu_greedy),
            ("BFS", hasil_bfs, waktu_bfs),
            ("DFS", hasil_dfs, waktu_dfs),
            ("Dynamic Programming", hasil_dp, waktu_dp),
            ("Simulated Annealing", hasil_sa, waktu_sa),
        ]

        for nama, hasil, waktu in semua:
            r = total_rating(hasil)
            b = total_biaya(hasil)
            d = total_durasi(hasil)

            print(f"{nama:<26} {r:>8.1f}  "
                  f"Rp{b:>4}rb  {d:>5.1f}j  {waktu:>10.6f}s")

        print("-" * 62)