#File: T05D-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Perkalian Angka
#Kamus Data
#angka : var. input oleh user (int)
#hasil : var. hasil dari jumlah 
#tampilan : var. untuk mengisi angka dan operator 
#posisi : var. untuk memisahkan angka di awal

def main () :
    angka = int(input())
    hasil = 1
    tampilan = ""
    while angka > 0:
        posisi = angka % 10
        hasil *= posisi
        if tampilan == "":
            tampilan = str(posisi)
        else:
            tampilan = str(posisi) + " * " + tampilan
        angka //= 10
    print("Hasil perkalian", tampilan, "=", hasil)
if __name__ == '__main__':
    main ()

