from utils import (
    ubah_ke_list_angka,
    hitung_total,
    hitung_diskon,
    total_setelah_diskon
)

input_harga = input("Masukkan Daftar Harga Barang yang dibeli: ")

daftar_harga = ubah_ke_list_angka(input_harga)
total = hitung_total(daftar_harga)

diskon = hitung_diskon(total, 0.1)  # diskon 10%
total_akhir = total_setelah_diskon(total, diskon)

print("Total Pembayaran:", total)
print("Diskon:", diskon)
print("Total Pembayaran Setelah Diskon:", total_akhir)