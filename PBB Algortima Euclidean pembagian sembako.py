# Penerapan Algoritma Euclidean (PBB) pada Sistem Pembagian Paket Sembako
# Dasar materi: Teorema Euclidean m = n*q + r  dan  Teorema 2: PBB(m, n) = PBB(n, r)
# Masalah: membagi semua barang ke paket yang isinya SAMA RATA, tanpa sisa.
# Jumlah paket terbanyak yang mungkin = PBB dari jumlah semua barang.


def pbb(m, n, tampil=False):
    """PBB dua bilangan dengan algoritma Euclidean."""
    if m < n:
        m, n = n, m
    while n != 0:
        q, r = divmod(m, n)          # m = n*q + r, 0 <= r < n
        if tampil:
            print(f"    {m} = {n} x {q} + {r}")
        m, n = n, r
    return m


def baca_bulat(pesan, minimal=1):
    while True:
        teks = input(pesan).strip()
        if teks.isdigit() and int(teks) >= minimal:
            return int(teks)
        print(f"  ! Masukkan bilangan bulat minimal {minimal} (tanpa desimal).")


def input_barang():
    print("=== SISTEM PEMBAGIAN PAKET SEMBAKO ===\n")
    print("Catatan: jumlah harus bilangan bulat. Kalau ada desimal,")
    print("ubah ke satuan lebih kecil (contoh: 2,5 kg -> 2500 gram).\n")
    jumlah_jenis = baca_bulat("Jumlah jenis barang (minimal 2): ", 2)

    barang = []   # daftar (nama, jumlah, satuan)
    for i in range(1, jumlah_jenis + 1):
        nama = input(f"Nama barang ke-{i}: ").strip() or f"Barang {i}"
        satuan = input(f"Satuan {nama} (contoh: kg, liter; kosong = unit): ").strip() or "unit"
        jumlah = baca_bulat(f"Jumlah {nama} yang tersedia ({satuan}): ")
        barang.append((nama, jumlah, satuan))
    return barang


def hitung_pbb_semua(angka):
    print("\nLangkah Euclidean:")
    print(f"  PBB({angka[0]}, {angka[1]}):")
    d = pbb(angka[0], angka[1], tampil=True)
    print(f"    -> PBB({angka[0]}, {angka[1]}) = {d}")
    for a in angka[2:]:
        print(f"  PBB({d}, {a}):")
        d_baru = pbb(d, a, tampil=True)
        print(f"    -> PBB({d}, {a}) = {d_baru}")
        d = d_baru
    return d


def faktor(n):
    """Semua pembagi n (jumlah paket lain yang juga bisa dibagi rata)."""
    return [k for k in range(1, n + 1) if n % k == 0]


def tampilkan_paket(barang, paket):
    print(f"\nJika dibagi menjadi {paket} paket, isi setiap paket:")
    for nama, jumlah, satuan in barang:
        print(f"  - {nama}: {jumlah // paket} {satuan}")


def main():
    while True:
        barang = input_barang()

        print("\nStok awal:")
        for nama, jumlah, satuan in barang:
            print(f"  - {nama}: {jumlah} {satuan}")

        d = hitung_pbb_semua([b[1] for b in barang])
        print(f"\nPBB seluruh barang = {d}")
        print(f"Jumlah paket terbanyak tanpa sisa = {d} paket")
        tampilkan_paket(barang, d)

        print(f"\nPilihan jumlah paket lain (tanpa sisa): {faktor(d)}")
        if d == 1:
            print("(PBB = 1, jadi barang hanya bisa dijadikan 1 paket agar tanpa sisa.)")

        teks = input("\nIngin membuat berapa paket? (Enter = lewati): ").strip()
        if teks != "":
            if teks.isdigit() and int(teks) > 0 and d % int(teks) == 0:
                tampilkan_paket(barang, int(teks))
            else:
                print(f"  ! {teks} tidak bisa membagi rata semua barang. Pilih dari {faktor(d)}.")

        lagi = input("\nCoba data lain? (y/n): ").strip().lower()
        if lagi != "y":
            print("Terima kasih.")
            break
        print()


if __name__ == "__main__":
    main()