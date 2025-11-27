import csv
import pandas as pd
import os
from tabulate import tabulate

def login():
    os.system('cls')
    teks = """TOKO STRIKE"""
    print(teks)
    print("===========[LOGIN]============")

    username = input("Masukkan Username:")
    password = input("Masukkan Password:")

    user = []
    with open('user.csv','r')as file:
        csv_reader = csv.reader(file, delimiter=',')
        for row in csv_reader:
            user.append({'username': row[0], 'password': row[1], 'role': row[2]})


    for i in user:
        if i['username'] == username and i['password'] == password:
            if i['role'] == 'owner':
                print("Selamat Dtang Owner")
                input("Klik Enter Untuk Melanjutkan")
                menu_owner(username)
            else:
                print(f"Selamat Datang, {i['username']}")
                input("Klik Enter Untuk Melanjutkan")
                menu_kasir(username)
    
    print("Username atau password salah!")
    input("Klik Enter Untuk Melanjutkan")
    return login()





def kelola_produk(role, username):
    os.system('cls')
    data_produk = pd.read_csv('data_pupuk.csv')
    data_produk.index += 1
    print(tabulate(data_produk, headers='keys', tablefmt='fancy_grid'))
    print("==== KELOLA PRODUK ====")
    print("1. Tambahkan Produk")
    print("2. Hapus Produk")
    print("3. info produk")
    print("4. Keluar")

    pilihan = input("Pilih menu (1/2/3/4)")
    if pilihan == "1":
        os.system('cls')
        tambahkan_produk(data_produk)
    elif pilihan == "2":
        os.system('cls')
        hapus_produk(data_produk)
    elif pilihan == "3":
        os.system('cls')
        info_produk(data_produk)
    elif pilihan == "4":
        os.system('cls')
        if role == "owner":
            menu_owner(username)
        else:
            menu_kasir(username)

    else:
        input("masukkan input yang benar, tekan enter untuk melanjutkan")
        kelola_produk(role, username)

def tambahkan_produk(data_produk):
        os.system('cls')
        print(tabulate(data_produk, headers='keys', tablefmt='fancy_grid'))
        while True:
            try:    
                nama_produk = input("Masukkan nama produk:").capitalize()
                kategori_produk = float(input("Masukkan kategori produk:"))
                harga_produk= float(input("masukkan harga produk:"))
                stok_produk = float(input("Masukkan stok produk:"))
                deskripsi_produk = float(input("Masukkan deskripsi produk:"))

                if (data_produk['data_pupuk'] == nama_produk).any():
                    print("produk sudah ada, masukkan produk lain")
                    input("klik enter untuk melanjutkan")
                    tambahkan_produk(data_produk)
                else:
                    menambahkan_produk = pd.DataFrame({"produk":[nama_produk],"kategori":[kategori_produk], "harga":[harga_produk],"stok(kg)":[stok_produk],"deskripsi":[deskripsi_produk]})
                    data_produk = data_produk._append(menambahkan_produk)
                    data_produk.to_csv("data_pupuk.csv", index=False)
                    print("produk berhasil ditambahkan")
                    break
            except ValueError:
                print("input tidak valid!!")
        input("klik enter untuk melanjutkan")

    
def hapus_produk(data_produk):
    os.system('cls')
    print(tabulate(data_produk, headers='keys', tablefmt='fancy_grid'))
    while True:
        try:
            index_produk = int(input("Masukkan index produk yang ingin dihapus:"))
            if index_produk <= 0:
                print("index tidak valid!!")
                input("Klik enter untuk melanjutkan")
                continue
            elif 0 <= index_produk < len(data_produk)+1:
                data_produk = data_produk.drop(index=index_produk)
                data_produk.to_csv('data_pupuk.csv',index=False)
                print("produk berhasil dihapus")
                break
            else:
                print("index tidak valid!!")
        except ValueError:
            print("input tidak valid!! Masukkan angka")
    input("klik enter untuk melanjutkan")

def info_produk(data_produk):
    os.system('cls')
    print(tabulate(data_produk, headers='keys', tablefmt='fancy_grid'))
    while True:
        try:
            index_produk = int(input("masukkan index produk untuk info lebih lanjut:"))
            if index_produk <= 0:
                print("index tidak valid!!")
                input("klik enter untuk melanjutkan")
                continue
            elif 0 <= index_produk < len(data_produk)+1:
                while True:
                    try:
                        nama_produk = input("masukkan nama produk:").capitalize()
                        kategori_produk = float(input("masukkan kategori produk:"))
                        harga_produk = float(input("masukkan harga produk:"))
                        stok_produk = float(input("masukkan stok produk:"))
                        deskripsi_produk = float(input("masukkan deskripsi produk:"))
                        data_produk.at[index_produk, 'data_pupuk'] = nama_produk
                        data_produk.at[index_produk, 'kategori'] = float(kategori_produk)
                        data_produk.at[index_produk, 'harga'] = float(harga_produk)
                        data_produk.at[index_produk, 'stok (kg)'] = float(stok_produk)
                        data_produk.at[index_produk, 'deskripsi'] = float(deskripsi_produk)
                        data_produk.to_csv('data_pupuk.csv', index=False)
                        print("produk berhasil diperbarui")
                        break
                    except ValueError:
                        print("input tidak valid!!")
            else:
                print("index tidak valid!!")
            break
        except ValueError:
            print("input tidak valid!!")

    input("klik enter untuk melanjutkan")

    
def riwayat_penjualan(username):
    os.system('cls')
    produk = pd.read_csv('data_pupuk.csv')
    penjualan = pd.read_csv('data_penjualan.csv')

    tampilkan_produk = produk.copy()
    tampilkan_produk.index += 1
    print("\nDaftar Produk Tersedia:")
    kolom_tertentu = tampilkan_produk[['Nama_Produk', 'Kategori', 'Harga', 'Stok(kg)', 'Deskripsi']]
    print(tabulate(kolom_tertentu, headers='keys', tablefmt='fancy_grid'))


    while True:
        try:
            jumlah_jenis = int(input("\njumlah jenis produk yang ingin dibeli: "))
            if jumlah_jenis <= 0:
                print("masukkan angka lebih besar dari 0!")
                input("klik enter untuk melanjutkan")
                continue
            elif len (produk)+1 <= jumlah_jenis:
                print("jumlah jenis barang yang ingin dibeli melebihi jumlah produk kami")
                input("klik enter umtuk melanjutkan")
                continue
            else:
                keranjang = []
                total_belanja = 0
                total_keuntungan = 0

                for i in range (jumlah_jenis):
                    print(f"\nPembelian ke-{i+1}")

                    while True:
                        try:
                            nomor_produk = int(input("masukkan nomor produk:")) -1
                            if nomor_produk < 0 or nomor_produk >= len(produk):
                                print("Nomor Produk Tidak Valid!!")
                                continue
                            jumlah = float(input("masukkan jumlah (kg) "))
                            if jumlah <= 0:
                                print("jumlah harus lebih besar dari 0!")
                                continue
                            stok = float(produk.iloc[nomor_produk]['stok(kg)'])
                            if stok == 0:
                                print("stok produk habis!!")
                                continue
                            elif jumlah > stok:
                                print(f"Stok tidak cukup!! stok tersedia: {stok} kg")
                                continue

                            nama = produk.iloc[nomor_produk]['data_pupuk']
                            harga = float(produk.iloc[nomor_produk]['harga'])
                            keuntungan_per_kg = float(produk.iloc[nomor_produk]['keuntungan'])
                            subtotal = jumlah * harga
                            subtotal_keuntungan = jumlah * keuntungan_per_kg

                            keranjang.append({
                                'produk': nama,
                                'jumlah': jumlah,
                                'harga': harga,
                                'subtotal': subtotal,
                                'keuntungan': subtotal_keuntungan
                            })

                            total_belanja += subtotal
                            total_keuntungan += subtotal_keuntungan

                            produk.at[nomor_produk, 'stok(kg)'] = stok - jumlah
                            break
                        except ValueError:
                            print("input tidak valid!! masukkan angka")

                print("\n=== NOTA PEMBELIAN ===")
                print(f"kasir: {username}")
                for i in keranjang:
                    print(f"\nProduk:{i['produk']}")
                    print(f"jumlah: {i['jumlah']} kg")
                    print(f"harga: {i['harga']:,.0f}")
                print(f"\nTotal Pembelian: Rp {total_belanja:,.0f}")

                for i in keranjang:
                    new_row = pd.DataFrame({
                        'tanggal': [pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S")],
                        'produk':[i['produk']],
                        'jumlah':[i['jumlah']],
                        'harga':[i['harga']],
                        'total':[i['subtotal']],
                        'keuntungan':[i['keuntungan']]
                    })
                    penjualan = pd.concat(['penjualan', new_row], ignore_index=True)

                penjualan.to_csv('data_penjualan.csv', index=False)
                produk.to_csv('data_pupuk.csv', index=False)

                input("\nTekan Enter Untuk Melanjutkan")
                break
        except ValueError:
            print("intput tidak valid !! masukkan angka")
            print("klik enter untuk melanjutkan")



def kelola_akun_kasir():
    os.system('cls')
    akun_kasir = pd.read_csv('user.csv',skiprows=[1])
    akun_kasir.index += 1
    print(tabulate(akun_kasir, headers='keys', tablefmt='fancy_grid'))
    print("==== KELOLA AKUN KASIR ====")
    print("1. Tambahkan Akun Kasir")
    print("2. Hapus Akun Kasir")
    print("3. Krluar")

    pilihan = input("Pilihan Menu (1/2/3):")

    if pilihan == '1':
        os.system('cls')
        tambahkan_akun_kasir()
    elif pilihan == '2':
        os.system('cls')
        hapus_akun_kasir()
    elif pilihan == '3':
        os.system('cls')
        return
    else:
        print("pilihan tidak valid!!")
        input("klik enter untuk melanjutkan")
        kelola_akun_kasir()


def tambahkan_akun_kasir():
    os.system('cls')
    print("==== TAMBAH AKUN KASIR ====")
    username = input ("masukkan username baru:")
    password = input("masukkan password baru:")
    role = 'kasir'
    akun_kasir = pd.read_csv('user.csv')

    if (akun_kasir['username'] == username).any():
        print("akun sudah ada, masukkan akun lain")
        input("klik enter untuk melanjutkan")
        tambahkan_akun_kasir()
    else:
        menambahkan_akun = pd.DataFrame({"username": [username], "password": [password], "role": [role]})
        akun_kasir = akun_kasir._append(menambahkan_akun)
        akun_kasir.to_csv('user.csv', index=False)
        print("akun kasir berhasil ditambahkan!!")
        input("klik enter untuk melanjutkan")



def hapus_akun_kasir():
    os.system('cls')
    akun_kasir = pd.read_csv('user.csv',skiprows=[1])
    akun_kasir.index += 1
    print(tabulate(akun_kasir, headers='keys', tablefmt='fancy_grid'))

    while True:
        try:
            index_hapus = int(input("masukkan index akun kasir yang ingin dihapus:"))
            if 0 < index_hapus < len(akun_kasir)+1:
                Full_data = pd.read_csv('user_csv')
                Full_data = Full_data.drop(index_hapus)
                Full_data.to_csv('user.csv', index=False)
                print("akun kasir berhasil dihapus!!")
                break
            else:
                print("index tidak valid!!")

        except ValueError:
            print("input tidak valid!! masukkan angka.")

        input("klik enter untuk melanjutkan")

def laporan_keuntungan():
    while True:
        os.system('cls')
        print("==== LAPORAN KEUNTUNGAN ====")
        print("1. Laporan Per Produk")
        print("2. Laporan Per Periode")
        print("3. Laporan Keseluruhan")
        print("4. Kembali")

        pilihan = input("pilih menu (1/2/3/4)")

        if pilihan == "1":
            os.system('cls')
            penjualan = pd.read_csv('data_penjualan.csv')
            laporan = penjualan.groupby('produk').agg({
                'jumlah': 'sum',
                'keuntungan': 'sum'
            }).reset_index()
            print("\nLaporan Keuntungan Per Produk:")
            laporan.index += 1
            print(tabulate(laporan, headers='keys', tablefmt='fancy_grid'))

        elif pilihan == '2':
            os.system('cls')
            penjualan = pd.read_csv('data_penjualan.csv')

            while True:
                try:
                    print("\nMasukkan tanggal dalam format DD-MM-YYYY")
                    start_str = input("tanggal awal:")
                    end_str = input("Tanggal Akhir:")

                    start_date = pd.to_datetime(start_str, format='%d-%m-%Y')
                    end_date = pd.to_datetime(end_str, format= '%d-%m-%Y') + pd.Timedelta(days=1)

                    if start_date > end_str:
                        print("tanggal awal tidak boleh lebih besar dari tanggal akhir!!")
                        continue

                    period_name = f"periode {start_str} s/d {end_str}"
                    break
                except ValueError:
                    print("FORMAT TANGGAL SALAH! gunakan format DD-MM-YYYY")

            filtered = penjualan[
                (penjualan["tanggal"] >= start_date) &
                (penjualan["tanggal"] >= end_date)
            ]
            laporan = filtered.groupby(filtered["tanggal"].dt.date).agg({
                'keuntungan': 'sum'
            }).reset_index()
            laporan.index += 1

            print(f"\nLaporan Keuntungan {period_name}:")
            if len(laporan) > 0:
                print(tabulate(laporan, headers='keys', tablefmt='fancy_grid'))
                print(f"total keuntungan: Rp {laporan['keuntungan'].sum():,.0f}")
            else:
                print("Tidak Ada Transaksi Pada Periode Tersebut")

        elif pilihan == '3':
            os.system('cls')
            penjualan = pd.read_csv('data_penjualan.csv')
            total_keuntungan = penjualan['keuntungan'].sum()

            print("\nLaporan Keseluruhan:")
            print(f"Total Keuntungan: Rp {total_keuntungan:,.0f}")

        elif pilihan == '4':
            break
        input("\nTekan Enter Untuk Melanjutkan")
        os.system('cls')



def keluar():
    os.system('cls')
    input ("anda telah keluar. thank you")
    os.system('cls')
    exit()



def menu_kasir(username):
    while True:
        os.system('cls')
        print("==== MENU KASIR ====")
        print("1. Riwayat Penjualan")
        print("2. Catatan Penjualan")
        print("3. Keluar")

        pilihan = input("Pilih Menu (1/2/3):")

        if pilihan == "1":
            os.system('cls')
            kelola_produk("kasir", username)
        elif pilihan == "2":
            os.system('cls')
            riwayat_penjualan(username)
        elif pilihan == "3":
            os.system('cls')
            keluar()
        else:
            print("pilihan tidak valid!!")
            input("klik enter untuk melanjutkan")
             


def menu_owner(username):
    while True:
        os.system('cls')
        print("==== MENU OWNER ====")
        print("1. kelola produk")
        print("2. catatan penjualan")
        print("3. laporan keuntungan")
        print("4. kelola akun kasir")
        print("5. keluar")


        pilihan = input("pilih menu (1/2/3/4/5)")

        if pilihan == '1':
            os.system('cls')
            kelola_produk("owner", username)
        elif pilihan == '2':
            os.system('cls')
            riwayat_penjualan(username)
        elif pilihan == '3':
            os.system('cls')
            laporan_keuntungan()
        elif pilihan == '4':
            os.system('cls')
            kelola_akun_kasir()
        elif pilihan == '5':
            os.system('cls')
            keluar()
        else:
            print("pilihan tidak valid!!")
            input("\nTekan Enter Untuk Melanjutkan")

login()

