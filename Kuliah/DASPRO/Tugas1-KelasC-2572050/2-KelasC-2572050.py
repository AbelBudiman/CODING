#File: Tugas2-KelasC-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Membaca nama seorang anak, dan usianya pada tahun ini.
#Kamus Data
#nama : var. menerima input user berupa nama (str)
#usia : var. menerima input user berupa usia (int)
#tahun : var. menerima input user berupa tahun (int)
#tahunIni : var. tahun sekarang (int)
#hasilTahun : var. konversi umur dari tahun ini ke tahun tujuan

def main () :
    #var tahun ini
    tahunIni = 2026
    #input nama oleh user
    nama = str(input("Nama : "))
    #input usia oleh user
    usia = int(input("Usia : "))
    #input tahun oleh user
    tahun = int(input("Tahun : "))
    #konversi umur di tahun tujuan
    hasilTahun = tahun - tahunIni + usia 

    #hasil output
    print("=================================")
    print(nama,"sekarang berusia", usia, "tahun." )
    print("---------------------------------")
    print("Tahun", tahun,"dia berumur",hasilTahun, "tahun.")
    print("=================================")   
if __name__ == '__main__':
    main ()