def ubah_ke_list_angka(input_user):
    return list(map(int, input_user.split()))

def hitung_total(harga_barang):
    return sum(harga_barang)

def hitung_diskon(total, persen_diskon):
    return total * persen_diskon

def total_setelah_diskon(total, diskon):
    return total - diskon