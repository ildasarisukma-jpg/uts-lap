def ubah_ke_list_angka(input_user):
    return list(map(int, input_user.split()))

def hitung_rata_rata(nilai):
    return sum(nilai) / len(nilai)

def cek_kelulusan(rata_rata, standar):
    if rata_rata >= standar:
        return "Lulus"
    else:
        return "Tidak Lulus"