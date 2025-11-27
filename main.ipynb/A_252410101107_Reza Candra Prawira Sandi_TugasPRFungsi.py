# Nama :REZA CANDRA PRAWIRA SANDI
# Kelas : A
# NIM : 252410101107

#PRAKTEK FUNGSI
def menampilkanmu():
    print("==========================")
    print("       KALKULATOR         ")
    print("==========================")
    print("""
        1. Tambah
        2. kurangi
        3. perkalian
        4. pembagian
        5. modulus
        6. pangkat
        7. riwayat
        0. keluar""")
    while True :
        pilihan = input("masukkan menu yang dipilih : ")
        if pilihan == "1":
            tambah()
        elif pilihan == "2":
            kurangi()
        elif pilihan == "3":
            perkalian()
        elif pilihan == "4":
            pembagian()
        elif pilihan == "5":
            modulus()
        elif pilihan == "6":
            pangkat()
        elif pilihan == "7":
            Riwayat()
        elif pilihan == "0":
            break
        else:
            print("inputan salah")
        



def tambah():
    nilai1 = float(input("inputkan nilai 1 :"))
    nilai2 = float(input("inputkan nilai 2 : "))
    hasil = nilai1 + nilai2
    print(f"hasil dari {nilai1} + {nilai2} = {hasil}")
    simpan_riwayat(f"{nilai1} + {nilai2} = {hasil}")
def kurangi():
    nilai1 = float(input("inputkan nilai 1 :"))
    nilai2 = float(input("inputkan nilai 2 : "))
    hasil = nilai1 - nilai2
    print(f"hasil dari {nilai1} - {nilai2} = {hasil}")
    simpan_riwayat(f"{nilai1} - {nilai2} = {hasil}")

def perkalian():
    nilai1 = float(input("inputkan nilai 1 :"))
    nilai2 = float(input("inputkan nilai 2 : "))
    hasil = nilai1 * nilai2
    print(f"hasil dari {nilai1} x {nilai2} = {hasil}")
    simpan_riwayat(f"{nilai1} x {nilai2} = {hasil}")

def pembagian():
    nilai1 = float(input("inputkan nilai 1 :"))
    nilai2 = float(input("inputkan nilai 2 : "))
    hasil = nilai1 / nilai2
    print(f"hasil dari {nilai1} / {nilai2} = {hasil}")
    simpan_riwayat(f"{nilai1} / {nilai2} = {hasil}")

def modulus():
    nilai1 = float(input("inputkan nilai 1 :"))
    nilai2 = float(input("inputkan nilai 2 : "))
    hasil = nilai1 % nilai2
    print(f"hasil dari {nilai1} % {nilai2} = {hasil}")
    simpan_riwayat(f"{nilai1} % {nilai2} = {hasil}")


def pangkat():
    nilai1 = float(input("inputkan nilai 1 :"))
    nilai2 = float(input("inputkan nilai 2 : "))
    hasil = nilai1 ** nilai2
    print(f"hasil dari {nilai1} ** {nilai2} = {hasil}")
    simpan_riwayat(f"{nilai1} ** {nilai2} = {hasil}")

riwayat = []

def simpan_riwayat(nilai):
    riwayat.append(nilai)

def Riwayat():
    if not riwayat:
        print("Belum ada riwayat")
    else :
        print("Hasil dari operasi")
        for i, item in enumerate(riwayat, start = 1):
            print(f"Operasi : {i}, {item}")
    

menampilkanmu()