def bulatkan_desimal(bilangan: float, jumlah_digit: int) -> float:
    """Membulatkan bilangan desimal sesuai dengan jumlah digit yang ditentukan"""
    format_str = f"%.{jumlah_digit}f"
    return float(format_str % bilangan)