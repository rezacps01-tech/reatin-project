# # Soal 1 - Sistem Kasir Toko Fahmi Jaya

# n = int(input("Masukkan jumlah barang: "))
# total = 0.0

# for i in range(n):
#     harga = float(input(f"Masukkan harga barang ke-{i+1}: "))
#     total += harga

# print(f"Total belanja : {total}")

# # Soal 2 - Menu Paling Sering Dipesan

# pesanan = input("Masukkan daftar pesanan: ").split()
# menu_count = {}

# for menu in pesanan:
#     if menu in menu_count:
#         menu_count[menu] += 1
#     else:
#         menu_count[menu] = 1

# paling_sering = max(menu_count, key=menu_count.get)
# print(paling_sering)

# # Soal 3 - Catatan Ajaib Oggy

# n = int(input("Masukkan jumlah kata: "))
# kata_list = []
# jumlah = {}

# for _ in range(n):
#     kata = input()
#     if kata not in jumlah:
#         kata_list.append(kata)
#         jumlah[kata] = 1
#     else:
#         jumlah[kata] += 1

# print(len(kata_list))
# print([jumlah[k] for k in kata_list])

# # Soal 4 - Tangga Energi Menara Sihir

# n = int(input("Masukkan tinggi menara: "))

# for i in range(1, n + 1):
#     if i % 3 == 0:
#         print("#" * i)
#     else:
#         print("*" * i)

# Soal 5 - Analisis Kata Sandi Sederhana

N = int(input("Masukkan jumlah kata sandi: "))

rekap = {"Kuat": 0, "Sedang": 0, "Lemah": 0, "Sangat Lemah": 0}

for _ in range(N):
    sandi = input()
    skor = 0

    if len(sandi) >= 8:
        skor += 2
    if any(c.isupper() for c in sandi):
        skor += 1
    if any(c.islower() for c in sandi):
        skor += 1
    if any(c.isdigit() for c in sandi):
        skor += 1
    if any(c in "!@#$%^&*()" for c in sandi):
        skor += 2

    if skor >= 6:
        kategori = "Kuat"
    elif skor >= 4:
        kategori = "Sedang"
    elif skor >= 2:
        kategori = "Lemah"
    else:
        kategori = "Sangat Lemah"

    rekap[kategori] += 1
    print(f"{sandi} - {kategori}")

print("\nRekapitulasi:")
for k, v in rekap.items():
    print(f"{k}: {v}")
