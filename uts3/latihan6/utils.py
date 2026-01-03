def hitung_total_harga(daftar_harga: list[int]) -> int:
    """Menghitung total harga dari daftar barang yang dibeli"""
    return sum(daftar_harga)

def hitung_pajak(total_harga: int, batas_pajak: int = 50000, persentase_pajak: float = 0.1) -> float:
    """Menghitung pajak (10% jika total harga melebihi batas 50000, jika tidak pajak 0)"""
    if total_harga > batas_pajak:
        return total_harga * persentase_pajak
    return 0.0

def hitung_total_setelah_pajak(total_harga: int, pajak: float) -> float:
    """Menghitung total pembayaran setelah ditambah pajak"""
    return total_harga + pajak