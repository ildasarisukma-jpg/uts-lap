from utils import cari_terbesar, cari_terkecil, ubah_ke_list_angka

input_nilai = input("Masukkan Beberapa Nilai: ")

data = ubah_ke_list_angka(input_nilai)

print("Nilai Terbesar:", cari_terbesar(data))
print("Nilai Terkecil:", cari_terkecil(data))