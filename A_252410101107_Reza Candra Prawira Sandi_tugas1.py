# Program cek nilai siswa menggunakan dictionary

# Dictionary untuk menyimpan data siswa
data_siswa = {}

# Input jumlah siswa
jumlah = int(input("Masukkan jumlah siswa: "))

# Input data siswa
for i in range(jumlah):
    nama = input(f"\nMasukkan nama siswa ke-{i+1}: ")
    nilai = int(input(f"Masukkan nilai {nama}: "))
    data_siswa[nama] = nilai

# Dictionary kategori nilai
kategori = {
    "A": "Sangat Baik",
    "B": "Baik",
    "C": "Cukup",
    "D": "Kurang",
    "E": "Gagal"
}

# Fungsi untuk menentukan grade
def cek_grade(nilai):
    if nilai >= 85:
        return "A"
    elif nilai >= 70:
        return "B"
    elif nilai >= 55:
        return "C"
    elif nilai >= 40:
        return "D"
    else:
        return "E"

# Tampilkan hasil
print("\n=== HASIL PENILAIAN ===")
for nama, nilai in data_siswa.items():
    grade = cek_grade(nilai)
    print(f"{nama} : Nilai {nilai} → {grade} - {kategori[grade]}")
