from utils import ubah_ke_list_angka, hitung_total

input_harga = input("Masukkan Daftar Harga Barang yang dibeli: ")

daftar_harga = ubah_ke_list_angka(input_harga)
total = hitung_total(daftar_harga)

print("Total Pembayaran:", total)