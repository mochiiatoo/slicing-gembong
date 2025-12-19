import requests
from prettytable import PrettyTable

# ======================================
# FUNGSI: Ambil data negara dari API
# ======================================
def ambil_data_negara():
    url = "https://restcountries.com/v3.1/all?fields=name,capital,population,region"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        print("Gagal mengambil data dari API!")
        return []

# ======================================
# FUNGSI: Menampilkan 5 negara dalam tabel
# ======================================
def tampilkan_5_negara(data):
    print("\n=== TABEL 5 DATA NEGARA ===")
    table = PrettyTable()
    table.field_names = ["Nama Negara", "Ibu Kota", "Region"]

    for negara in data[:5]:
        nama = negara["name"]["common"]
        ibu_kota = negara.get("capital", ["Tidak ada"])[0]
        region = negara.get("region", "-")
        table.add_row([nama, ibu_kota, region])

    print(table)

# ======================================
# FUNGSI: Filter negara ASEAN
# ======================================
def filter_asean(data):
    asean = [
        "Indonesia", "Malaysia", "Singapore", "Thailand",
        "Vietnam", "Philippines", "Myanmar", "Laos",
        "Cambodia", "Brunei"
    ]
    hasil = []
    for negara in data:
        if negara["name"]["common"] in asean:
            hasil.append(negara)
    return hasil

# ======================================
# FUNGSI: Sorting negara berdasarkan populasi
# ======================================
def sort_populasi(data):
    return sorted(data, key=lambda x: x["population"], reverse=True)

# ======================================
# FUNGSI: Cari negara berdasarkan nama
# ======================================
def cari_negara(data, keyword):
    hasil = []
    for negara in data:
        if keyword.lower() in negara["name"]["common"].lower():
            hasil.append(negara)
    return hasil

# ======================================
# PROGRAM UTAMA
# ======================================
def main():
    data = ambil_data_negara()
    if not data:
        return

    while True:
        print("""
==================================
        PROGRAM DATA NEGARA
==================================
1. Tampilkan 5 negara pertama
2. Tampilkan 5 negara ASEAN
3. Tampilkan 5 negara populasi terbesar
4. Cari negara (max 5 hasil)
5. Keluar
""")
        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            tampilkan_5_negara(data)

        elif pilihan == "2":
            asean = filter_asean(data)
            tampilkan_5_negara(asean)

        elif pilihan == "3":
            sorted_data = sort_populasi(data)
            tampilkan_5_negara(sorted_data)

        elif pilihan == "4":
            keyword = input("Masukkan nama negara: ")
            hasil = cari_negara(data, keyword)
            if hasil:
                tampilkan_5_negara(hasil)
            else:
                print("Negara tidak ditemukan!")

        elif pilihan == "5":
            print(" selesai. Terima kasih!")
            break

        else:
            print("Pilihan tidak valid! Coba lagi.")

# ======================================
# Jalankan program
# ======================================
main()
