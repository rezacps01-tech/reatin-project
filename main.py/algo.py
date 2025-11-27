import csv
import os
from datetime import datetime

# ===============================
# === CSV Helper Functions ====
# ===============================

def read_csv(filename):
    if not os.path.exists(filename):
        with open(filename, "w", newline="") as f:
            pass
    with open(filename, "r") as f:
        reader = csv.DictReader(f)
        return list(reader)

def write_csv(filename, fieldnames, data):
    with open(filename, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

# ===============================
# === LOGIN SYSTEM ============
# ===============================

def login():
    print("\n=== LOGIN SISTEM ===")
    username = input("Username : ")
    password = input("Password : ")

    users = read_csv("users.csv")

    for u in users:
        if u["username"] == username and u["password"] == password:
            print(f"\nLogin berhasil sebagai {u['role']}\n")
            return u

    print("Login gagal!")
    return None

# ===============================
# === SEARCHING (Linear) ======
# ===============================

def search_barang(data, keyword):
    hasil = []
    for b in data:
        if keyword.lower() in b["nama"].lower():
            hasil.append(b)
    return hasil

# ===============================
# === SORTING (Bubble Sort) ===
# ===============================

def bubble_sort_transaksi(data):
    n = len(data)
    for i in range(n):
        for j in range(0, n-i-1):
            if int(data[j]["total"]) > int(data[j+1]["total"]):
                data[j], data[j+1] = data[j+1], data[j]
    return data

# ===============================
# === CRUD BARANG (ADMIN) =====
# ===============================

def menu_barang():
    while True:
        print("""
=== MENU DATA BARANG ===
1. Lihat Barang
2. Cari Barang
3. Tambah Barang
4. Edit Barang
5. Hapus Barang
0. Kembali
""")

        barang = read_csv("barang.csv")
        pilih = input("Pilih menu: ")

        if pilih == "1":
            print("\n=== DATA BARANG ===")
            for b in barang:
                print(f"{b['id']} - {b['nama']} | Stok:{b['stok']} | Harga:{b['harga']}")

        elif pilih == "2":
            key = input("Masukkan kata kunci nama: ")
            hasil = search_barang(barang, key)
            print("\n=== HASIL PENCARIAN ===")
            for b in hasil:
                print(f"{b['id']} - {b['nama']} | Harga:{b['harga']}")

        elif pilih == "3":
            id_b = input("ID Barang: ")
            nama = input("Nama Barang: ")
            stok = input("Stok: ")
            harga = input("Harga: ")

            barang.append({
                "id": id_b,
                "nama": nama,
                "stok": stok,
                "harga": harga
            })

            write_csv("barang.csv", ["id", "nama", "stok", "harga"], barang)
            print("Barang berhasil ditambahkan!")

        elif pilih == "4":
            id_edit = input("ID Barang yang diedit: ")

            found = False
            for b in barang:
                if b["id"] == id_edit:
                    b["nama"] = input("Nama baru: ")
                    b["stok"] = input("Stok baru: ")
                    b["harga"] = input("Harga baru: ")
                    found = True
                    break

            if found:
                write_csv("barang.csv", ["id", "nama", "stok", "harga"], barang)
                print("Barang berhasil diperbarui!")
            else:
                print("ID tidak ditemukan!")

        elif pilih == "5":
            id_hapus = input("ID Barang: ")

            barang = [b for b in barang if b["id"] != id_hapus]
            write_csv("barang.csv", ["id", "nama", "stok", "harga"], barang)
            print("Barang dihapus!")

        elif pilih == "0":
            break

# ===============================
# === TRANSAKSI (KASIR) ========
# ===============================

def menu_transaksi():
    barang = read_csv("barang.csv")
    transaksi = read_csv("transaksi.csv")

    print("\n=== TRANSAKSI PENJUALAN ===")
    id_b = input("Masukkan ID Barang: ")

    dipilih = None
    for b in barang:
        if b["id"] == id_b:
            dipilih = b
            break

    if dipilih is None:
        print("Barang tidak ditemukan!")
        return

    qty = int(input("Jumlah beli: "))
    total = int(dipilih["harga"]) * qty

    transaksi.append({
        "tanggal": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "barang": dipilih["nama"],
        "qty": qty,
        "total": total
    })

    write_csv("transaksi.csv", ["tanggal", "barang", "qty", "total"], transaksi)
    print(f"Transaksi berhasil! Total = {total}")

def laporan_transaksi():
    transaksi = read_csv("transaksi.csv")

    print("\n=== LAPORAN TRANSAKSI (SORTING TOTAL) ===")
    transaksi = bubble_sort_transaksi(transaksi)

    for t in transaksi:
        print(f"{t['tanggal']} | {t['barang']} | Qty:{t['qty']} | Total:{t['total']}")

# ===============================
# === MENU ADMIN & KASIR =======
# ===============================

def menu_admin():
    while True:
        print("""
=== MENU ADMIN ===
1. Kelola Barang (CRUD + Searching)
2. Laporan Transaksi (Sorting)
0. Logout
""")
        pilih = input("Pilih menu: ")

        if pilih == "1":
            menu_barang()
        elif pilih == "2":
            laporan_transaksi()
        elif pilih == "0":
            break

def menu_kasir():
    while True:
        print("""
=== MENU KASIR ===
1. Input Transaksi
2. Laporan Transaksi
0. Logout
""")
        pilih = input("Pilih menu: ")

        if pilih == "1":
            menu_transaksi()
        elif pilih == "2":
            laporan_transaksi()
        elif pilih == "0":
            break

# ===============================
# === MAIN PROGRAM =============
# ===============================

def main():
    while True:
        user = login()
        if user:
            if user["role"] == "admin":
                menu_admin()
            else:
                menu_kasir()

main()