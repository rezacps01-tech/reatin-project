import csv
import os

# ==== Inisialisasi dan pengaturan file ====

# Tentukan lokasi file CSV (otomatis di folder yang sama dengan projek_csv.py)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FILE_NAME = os.path.join(BASE_DIR, "data_mahasiswa.csv")

# Fungsi untuk membuat file CSV jika belum ada
def inisialisasi_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            # Urutan kolom disesuaikan: Nama, NIM, Program Studi
            writer.writerow(["Nama", "NIM", "Program Studi"])
        print(f"(Info) File CSV baru dibuat di: {FILE_NAME}\n")
    else:
        print(f"(Info) Menggunakan file CSV: {FILE_NAME}\n")


# ==== Fungsi-fungsi utama program ====

def tampilkan_data():
    with open(FILE_NAME, mode='r', encoding='utf-8') as file:
        reader = csv.reader(file)
        next(reader)  # lewati header
        data = list(reader)

        print("\n=== Daftar Mahasiswa ===")
        if not data:
            print("Belum ada data mahasiswa.")
        else:
            for row in data:
                print(f"Nama: {row[0]} | NIM: {row[1]} | Prodi: {row[2]}")
        print()


def tambah_data():
    nama = input("Masukkan Nama: ")
    nim = input("Masukkan NIM: ")
    prodi = input("Masukkan Program Studi: ")

    with open(FILE_NAME, mode='a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        # Urutan disesuaikan: Nama, NIM, Prodi
        writer.writerow([nama, nim, prodi])

    print("Data berhasil ditambahkan!\n")


def ubah_data():
    nim_edit = input("Masukkan NIM mahasiswa yang ingin diubah: ")
    data_baru = []
    ditemukan = False

    with open(FILE_NAME, mode='r', encoding='utf-8') as file:
        reader = csv.reader(file)
        header = next(reader)
        for row in reader:
            if row[1] == nim_edit:  # NIM ada di kolom ke-2 (index 1)
                ditemukan = True
                print(f"Data ditemukan: {row}")
                nama_baru = input("Masukkan Nama baru: ")
                prodi_baru = input("Masukkan Program Studi baru: ")
                data_baru.append([nama_baru, nim_edit, prodi_baru])
            else:
                data_baru.append(row)

    if ditemukan:
        with open(FILE_NAME, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(data_baru)
        print("Data berhasil diubah!\n")
    else:
        print("NIM tidak ditemukan.\n")


def hapus_data():
    nim_hapus = input("Masukkan NIM mahasiswa yang ingin dihapus: ")
    data_baru = []
    ditemukan = False

    with open(FILE_NAME, mode='r', encoding='utf-8') as file:
        reader = csv.reader(file)
        header = next(reader)
        for row in reader:
            if row[1] == nim_hapus:  # kolom NIM ada di index 1
                ditemukan = True
                print(f"Data {row} berhasil dihapus.")
            else:
                data_baru.append(row)

    if ditemukan:
        with open(FILE_NAME, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(data_baru)
    else:
        print("NIM tidak ditemukan.\n")


# ==== Menu utama ====

def main():
    while True:
        print("=== MENU UTAMA ===")
        print("1. Tampilkan seluruh data mahasiswa")
        print("2. Tambah data mahasiswa")
        print("3. Ubah data mahasiswa")
        print("4. Hapus data mahasiswa")
        print("5. Keluar")

        pilihan = input("Pilih menu (1-5): ")

        if pilihan == '1':
            tampilkan_data()
        elif pilihan == '2':
            tambah_data()
        elif pilihan == '3':
            ubah_data()
        elif pilihan == '4':
            hapus_data()
        elif pilihan == '5':
            print("Terima kasih! Program selesai.")
            break
        else:
            print("Pilihan tidak valid, coba lagi.\n")


# ==== Jalankan program ====

if __name__ == "_main_":
    inisialisasi_file()
main()
