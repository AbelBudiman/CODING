#File: HitungHari.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Konversi jumlah hari menjadi minggu, bulan, dan tahun
#Kamus Data
#InputHari : var. menerima input user berupa jumlah hari
#jmlMinggu : var. hasil konversi ke minggu (float)
#jmlBulan : var. hasil konversi ke bulan (float)
#jmlTahun : var. hasil konversi ke tahun (float)

def main () :
    #input jumlah hari oleh user
    InputHari = int(input("Jumlah Hari : "))
    #konversi hari ke minggu
    jmlMinggu = InputHari//7
    #konversi hari ke bulan
    jmlBulan = InputHari//30
    #konversi hari ke tahun
    jmlTahun = InputHari//365
    #hasil konversi
    print ("Jumlah Hari : ",InputHari)
    print ("Jumlah Minggu : ",jmlMinggu)
    print ("Jumlah Bulan : ", jmlBulan)
    print ("Jumlah Tahun : ", jmlTahun)
    #print

if __name__ == '__main__':
    main ()

