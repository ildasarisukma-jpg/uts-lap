from utils import format_nilai_rupiah

def main():
    # Menerima input nilai uang dari pengguna
    nilai_uang = int(input("Masukkan Nilai Uang: "))
    # Format dan tampilkan hasil
    print(f"Nilai Uang: {format_nilai_rupiah(nilai_uang)}")

if __name__ == "__main__":
    main()