#File: T08D-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#String Deret Angka
#Kamus Data
#awal : var. input oleh user (int)
#akhir : var. input oleh user (int)
#jenis : var. input oleh user (str)
#i : var. loop untuk deret (int)
#kode : var. parameter jenis (str->int)
#hasil : var. hasil dari deret (int)

def deret_angka(awal, akhir, kode):
    hasil = ""
    for i in range(awal, akhir+1):
        if kode == 0 and i % 2 == 0:
            hasil += str(i) + " "
        elif kode == 1 and i % 2 != 0:
            hasil += str(i) + " "
    return hasil

def main():
    awal = int(input("1: "))
    akhir = int(input("2: "))
    jenis = input(("ganjil/genap: "))
    
    if jenis == "genap":
        kode = 0
    else:
        kode = 1
    
    hasil = deret_angka(awal, akhir, kode)
    print(hasil)

if __name__ == "__main__":
    main()