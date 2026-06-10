#fungsi output hasil
def tampilHasil(hasil):
    print("Hasil perhitungan:",hasil)

#fungsi menghitung volume balok
#kamus lokal
#panjang: parameter panjang balok (int)
#lebar : parameter lebar balok (int)
#tinggi : parameter tinggi balok (int)
def hitungVolumeBalok(panjang,lebar,tinggi):
    tampilHasil(panjang*lebar*tinggi)
    return

#program utama
#Kamus lokal
#pjg : var. input panjang balok (int)
#lbr : var. input lebar balok (int)
#tgg : var. input tinggi balok (int)
def main ():
    pjg = int(input("Panjang balok: "))
    lbr = int(input("Lebar balok: "))
    tgg = int(input("Tinggi balok: "))
    hitungVolumeBalok(pjg,lbr,tgg)
    
if __name__=='__main__':
    main()