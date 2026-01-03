def format_nilai_rupiah(nilai: int) -> str:
    """Memformat angka menjadi string Rupiah dengan pemisah titik setiap 3 digit"""
    # Konversi ke string dan balikkan urutan karakter
    nilai_str = str(nilai)[::-1]
    # Tambahkan titik setiap 3 karakter
    nilai_terformat = '.'.join([nilai_str[i:i+3] for i in range(0, len(nilai_str), 3)])
    # Balikkan kembali dan tambahkan awalan Rp
    return f"Rp. {nilai_terformat[::-1]}"