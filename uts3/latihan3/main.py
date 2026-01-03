from utils import ubah_ke_list_angka, hitung_rata_rata, cek_kelulusan

nilai_input = input("Masukkan Daftar Nilai Tugas Mahasiswa: ")
standar = int(input("Masukkan Standar Kelulusan: "))

daftar_nilai = ubah_ke_list_angka(nilai_input)
rata_rata = hitung_rata_rata(daftar_nilai)
keterangan = cek_kelulusan(rata_rata, standar)

print("Nilai Rata - Rata:", rata_rata)
print("Keterangan:", keterangan)