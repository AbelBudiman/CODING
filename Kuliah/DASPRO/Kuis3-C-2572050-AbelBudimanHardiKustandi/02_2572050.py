# program dgn Function
## Definisi fungsi KonversiHari
# kamus lokal
# tahun = nilai tahun (integer) ; 1 tahun = 365 hari
# bulan = nilai bulan (integer) ; 1 bulan = 30 hari
# minggu = nilai minggu (integer); 1 minggu = 7 hari
# Fungsi KonversiHari mengirimkan nilai hari (integer)
def KonversiHari(minggu, bulan, tahun):
    hari = (tahun * 365) + (bulan * 30) + (minggu * 7)
    return hari

## Definisi fungsi KonversiTahun
# tahun = nilai tahun (integer) ; 1 tahun = 52 minggu
# bulan = nilai bulan (integer) ; 1 bulan = 4 minggu
# minggu = nilai minggu (integer)
# Fungsi KonversiTahun mengirimkan nilai bulan(float)
def KonversiTahun(minggu, bulan, tahun):
    total_minggu = (tahun * 52) + (bulan * 4) + minggu
    hasil = total_minggu / 52
    return hasil

## Program utama ##
# kamus data
# tahun : var. utk nilai tahun (interger)
# bulan : var. utk nilai bulan (interger)
# minggu : var. utk nilai minggu (interger)

tahun = int(input("Tahun : "))
bulan = int(input("Bulan : "))
minggu = int(input("Minggu : "))

print("Hasil Konversi", tahun, "tahun", bulan, "bulan", minggu, "minggu :",KonversiHari(minggu, bulan, tahun), "hari")
print(f"Hasil Konversi {tahun} tahun {bulan} bulan {minggu} minggu : {KonversiTahun(minggu, bulan, tahun):.2f}  tahun")