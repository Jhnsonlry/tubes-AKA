"""Faktorial: banyaknya susunan jadwal ujian n mata kuliah dalam satu hari (n!)."""
import csv, sys, time
from itertools import permutations

sys.setrecursionlimit(20000)          # agar rekursi sampai n = 10000 bisa berjalan
MOD = 1_000_000_007

def iteratif(n, mod=None):
    hasil = 1
    for i in range(2, n + 1):         # n-1 perkalian -> O(n)
        hasil *= i
        if mod:
            hasil %= mod
    return hasil

def rekursif(n, mod=None):
    if n <= 1:                        # basis
        return 1
    hasil = n * rekursif(n - 1, mod)  # T(n) = T(n-1) + c -> O(n)
    return hasil % mod if mod else hasil

def ukur(fungsi, n, mod, min_detik=0.03):
    """Rata-rata waktu (milidetik); diulang agar n kecil tetap terukur."""
    ulang, mulai = 0, time.perf_counter()
    while True:
        fungsi(n, mod)
        ulang += 1
        lama = time.perf_counter() - mulai
        if lama >= min_detik:
            return lama / ulang * 1000

def bandingkan(n, metode="keduanya", eksak=False):
    mod = None if eksak else MOD
    it = ukur(iteratif, n, mod) if metode != "rekursif" else None
    rk = ukur(rekursif, n, mod) if metode != "iteratif" else None
    return [it, rk]

def mata_ujian(path="StudentsPerformance.csv"):
    with open(path, newline="", encoding="utf-8") as f:
        baca = csv.DictReader(f)
        kolom = [k.replace(" score", "") for k in baca.fieldnames if k.endswith(" score")]
        return kolom, sum(1 for _ in baca)

def jadwal(mapel):
    return [" → ".join(p) for p in permutations(mapel)]

if __name__ == "__main__":
    mapel, siswa = mata_ujian()
    print(f"{siswa} siswa, mata ujian: {mapel}")
    print(f"{len(mapel)}! = {iteratif(len(mapel))} susunan:", *jadwal(mapel), sep="\n")
    print("\n     n | iteratif (ms) | rekursif (ms)")
    for n in [1, 10, 20, 50, 100, 500, 1000, 5000, 10000]:
        it, rk = bandingkan(n)
        print(f"{n:6} | {it:13.5f} | {rk:13.5f}")
