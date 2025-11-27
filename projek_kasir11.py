# =============================================
# SISTEM KASIR DENGAN LOGIN (Kasir & Pembeli)
# Menggunakan library pandas
# =============================================

import pandas as pd
import csv
import os
from tabulate import tabulate #Untuk memberikan tabel pada pcsv yang dipanggil

# --- Data login user (kasir dan pembeli) ---
data_user = {
    "username": ["sandi", "pembeli"],
    "password": ["123", "123"],
    "role": ["kasir", "pembeli"]
}

# Membuat DataFrame untuk user
df_user = pd.DataFrame(data_user)

# --- Data barang di toko ---
data_barang = {
    "Kode": ["1", "2", "3",],
    "Nama": ["Pupuk", "Vitamin", "Suplemen"],
    "Harga": [5000, 12000, 15000]
}

def cekbarang() :
    if not os.path.exists('data_pupuk.csv'):
        with open('data_pupuk.csv', mode='w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=['ID_Produk', 'Nama_Produk', 'Kategori', 'Harga', 'Stok', 'Deskripsi'])
            writer.writeheader()
    df = pd.read_csv('data_pupuk.csv')
    if df.empty :
        print("Saat ini Barang tidak tersedia.")
    else :
        print("Barang yang tersedia : ")
        print(tabulate(df, headers=["No"] + list(df.columns), tablefmt="fancy_grid", showindex=range(1, len(df) + 1))) #Panggil csv dan tabelnya

# Membuat DataFrame barang
df_barang = pd.DataFrame(data_barang)

# --- Fungsi login ---
def login():
    print("=== LOGIN SISTEM KASIR ===")
    username = input("Masukkan username: ")
    password = input("Masukkan password: ")

    user = df_user[(df_user["username"] == username) & (df_user["password"] == password)]

    if not user.empty:
        role = user.iloc[0]["role"]
        print(f"\nLogin berhasil sebagai {role.upper()}\n")
        return role
    else:
        print("\nLogin gagal! Username atau password salah.\n")
        return None

# --- Fungsi untuk menu kasir ---
def menu_kasir():
    print("======= MENU KASIR =======")
    print("1. Lihat Daftar Barang")
    print("2. Tambah Barang Baru")
    print("3. Hapus Barang")
    print("4. keluar")

    while True:
        pilihan = input("\nPilih menu (1-4): ")

        if pilihan == "1":
            print("\n======= DAFTAR BARANG TOKO =======")
            cekbarang()
        elif pilihan == "2":
            kode = input("Masukkan kode barang: ")
            nama = input("Masukkan nama barang: ")
            harga = int(input("Masukkan harga barang: "))
            global df_barang
            df_barang.loc[len(df_barang)] = [kode, nama, harga]
            print("\nBarang berhasil ditambahkan!\n")
        elif pilihan == "3":
            kode_hapus = input("Masukkan kode barang yang akan dihapus: ")
            df_barang
            df_barang = df_barang[df_barang["Kode"] != kode_hapus]
            print("Barang berhasil dihapus!\n")
        elif pilihan == "4":
            print("Keluar berhasil. Terima kasih!\n")
            break
        else:
            print("Pilihan tidak valid!")

# --- Fungsi untuk menu pembeli ---
def menu_pembeli():
    keranjang = []
    print("=== SELAMAT DATANG DI TOKO BERKAH ===")

    while True:
        print("\nDaftar Barang:")
        print(df_barang)
        kode = input("\nMasukkan kode barang (atau ketik 'selesai' untuk bayar): ")

        if kode.lower() == "selesai":
            break

        barang = df_barang[df_barang["Kode"] == kode]

        if not barang.empty:
            jumlah = int(input("Masukkan jumlah: "))
            nama = barang.iloc[0]["Nama"]
            harga = barang.iloc[0]["Harga"]
            total = harga * jumlah

            keranjang.append([nama, jumlah, harga, total])
            print(f"{jumlah} {nama} ditambahkan ke keranjang.")
        else:
            print("Kode barang tidak ditemukan!")

    # Membuat DataFrame keranjang
    if len(keranjang) > 0:
        df_keranjang = pd.DataFrame(keranjang, columns=["Nama", "Jumlah", "Harga", "Total"])
        print("\n=== STRUK PEMBELIAN ===")
        print(df_keranjang)
        total_belanja = df_keranjang["Total"].sum()
        print(f"\nTotal Belanja: Rp{total_belanja}")

        uang = int(input("Masukkan uang pembeli: "))
        if uang < total_belanja:
            print("Uang tidak cukup, transaksi dibatalkan!")
        else:
            kembalian = uang - total_belanja
            print(f"Kembalian: Rp{kembalian}")
            print("Terima kasih telah berbelanja di Toko Berkah!\n")
    else:
        print("Tidak ada barang di keranjang.")

# --- MAIN PROGRAM ---
role = login()

if role == "kasir":
    menu_kasir()
elif role == "pembeli":
    menu_pembeli()
else:
    print("Program dihentikan.")
