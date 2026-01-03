from utils import hitung_total_harga, hitung_pajak, hitung_total_setelah_pajak

def main():
    # Menerima input daftar harga barang
    input_harga = input("Masukkan Daftar Harga Barang yang dibeli: ")
    # Konversi input menjadi list integer
    daftar_harga = list(map(int, input_harga.split()))
    
    # Hitung total, pajak, dan total setelah pajak
    total_harga = hitung_total_harga(daftar_harga)
    pajak = hitung_pajak(total_harga)
    total_setelah_pajak = hitung_total_setelah_pajak(total_harga, pajak)
    
    # Tampilkan hasil
    print(f"Total Pembayaran: {total_harga}")
    print(f"Pajak: {pajak}")
    print(f"Total Pembayaran Setelah Pajak: {total_setelah_pajak}")

if __name__ == "__main__":
    main()