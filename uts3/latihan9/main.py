from utils import hitung_rata_rata

def main():
    # Input jumlah mahasiswa
    jumlah_mahasiswa = int(input("Masukkan Jumlah Mahasiswa: "))
    
    # Proses setiap mahasiswa
    for i in range(1, jumlah_mahasiswa + 1):
        input_nilai = input(f"Masukkan Nilai Mahasiswa {i}: ")
        nilai_list = list(map(int, input_nilai.split()))
        rata_rata = hitung_rata_rata(nilai_list)
        print(f"Rata - Rata Nilai Mahasiswa {i}: {rata_rata}")

if __name__ == "__main__":
    main()