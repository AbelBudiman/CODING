#======================
# File : Kuis1-4.py
# Penulis : 2572050 - Abel Budiman Hardi Kustandi
# Program Kuis1 - Perhitungan Pajak
# Kamus Data 
# jenis : var. untuk menerima input (string)
# tahun : var. untuk menerima input (interger)
# kapasitas : var. untuk menerima input (interger)
# kepemilikan : var. untuk menerima input (interger)
# pajakdasar : var. untuk perhitungan pajak dasar (interger)
# pajaktambahan : var. untuk perhitungan pajak tambahan (interger)
# totalpajak : var. total pajak dari pajak dasar dan pajak tambahan
# pajakkepemilikan : var. untuk perhitungan pajak kepemilikan dengan persennan dari total pajak (interger)
# totalpajaksemua : var. untuk perhitungan total semua pajak (interger)

def main ():
    jenis = str(input("Jenis kendaraan (mobil/motor): "))
    tahun = int(input("Tahun pembuatan kendaraan: "))
    kapasitas = int(input("Kapasitas mesing (cc): "))
    kepemilikan = int(input("Urutan kepemilikian kendaraan (1, 2, dst.): "))
    if (jenis == "mobil"):
        if (tahun >= 2020 ):
            pajakdasar = 3000000
        elif (tahun >= 2010 ):
            pajakdasar = 2000000
        else:
            pajakdasar = 1000000
    else: 
        if (tahun >= 2020 ):
            pajakdasar = 1500000
        elif (tahun >= 2010 ):
            pajakdasar = 1000000
        else:
            pajakdasar = 500000
    if (jenis == "mobil"):
        if (kapasitas < 1500):
            pajaktambahan = 0
        elif (kapasitas <= 2500):
            pajaktambahan = 500000
        else:
            pajaktambahan = 1000000
    else: 
        if (kapasitas < 250):
            pajaktambahan = 0
        elif (kapasitas <= 500):
            pajaktambahan = 250000
        else:
            pajaktambahan = 500000

    totalpajak = pajakdasar + pajaktambahan

    if (kepemilikan == 2):
        pajakkepemilikan = totalpajak * 5 / 100
    elif (kepemilikan >= 3):
        pajakkepemilikan = totalpajak * 10 / 100
    else: 
        pajakkepemilikan = 0

    totalpajaksemua = pajakdasar + pajaktambahan + pajakkepemilikan 
 
    print ("Pajak Dasar kendaraan: ", pajakdasar)
    print ("Pajak Tambahan Kendaraan: ", pajaktambahan)
    print ("Pajak Kepemilikan Kendaraan: ", pajakkepemilikan)
    print ("Total Pajak Kendaraan untuk", jenis, " tahun ", tahun, ": ", totalpajaksemua)

if __name__ == '__main__':
    main()   