#File: T02F-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Konversi kelipatan 2 dan 5
#Kamus Data
#angka: var. menerima input untuk angka
#kel2: var. konversi kelipatan 2
#kel5: var. konversi kelipatan 5

def main () :
    angka = int(input("Angka : "))
    kel2 = angka%2 == 0
    kel5 = angka%5 == 0

    if kel2 and kel5:
        print(angka,"adalah kelipatan 2 dan kelipatan 5")
    elif kel2 and not kel5:
        print(angka,"adalah kelipatan 2 tapi bukan kelipatan 5")
    elif not kel2 and kel5:
        print(angka,"bukan keliapatan 2 tapi kelipatan 5")
    else:
        print(angka,"bukan kelipatan 2 dan bukan kelipatan 5")

if __name__ == '__main__':
    main ()

