from utils import hitung_total_pembayaran

def main():
    # Input jumlah konsumen
    jumlah_konsumen = int(input("Masukkan Jumlah Konsumen: "))
    
    # Proses setiap konsumen
    for i in range(1, jumlah_konsumen + 1):
        input_harga = input(f"Masukkan Harga Barang yang dibeli Konsumen {i}: ")
        daftar_harga = list(map(int, input_harga.split()))
        total = hitung_total_pembayaran(daftar_harga)
        print(f"Total Pembayaran Konsumen {i}: {total}")

if __name__ == "__main__":
    main()