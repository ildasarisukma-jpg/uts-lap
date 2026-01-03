from utils import bulatkan_desimal

def main():
    # Menerima input bilangan desimal dan jumlah digit
    bilangan = float(input("Masukkan Bilangan Desimal: "))
    jumlah_digit = int(input("Masukkan Jumlah Digit: "))
    
    # Bulatkan dan tampilkan hasil
    hasil = bulatkan_desimal(bilangan, jumlah_digit)
    print(hasil)

if __name__ == "__main__":
    main()