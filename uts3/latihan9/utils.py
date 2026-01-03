def hitung_rata_rata(nilai_list: list[int]) -> float:
    """Menghitung rata-rata dari daftar nilai yang diberikan"""
    total_nilai = sum(nilai_list)
    jumlah_nilai = len(nilai_list)
    return total_nilai / jumlah_nilai