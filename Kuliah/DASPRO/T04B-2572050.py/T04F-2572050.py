#File: T02F-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Simbol Rambu Lalu Lintas
#Kamus Data
#n : var. menerima input untuk angka (int)
#tipe : var. untuk membedakan tipe pilihan
#kel5: var. konversi kelipatan 5

def main () :
    n = int(input("Masukkan jumlah simbol: "))

    for i in range(1, n+1):
        print("Simbol ke-",i,":")
        tipe = (i-1) % 4 + 1
        if tipe == 1:
            print(" ***** ")
            print("*     *")
            print("*  *  *")
            print("*     *")
            print(" ***** ")

        elif tipe == 2:
            print("  /\ ")
            print(" /!!\ ")
            print("/!!!!\ ")
            print("\!!!!/")
            print(" \!!/")
            print("  \/")

        elif tipe == 3:
            print(" ***** ")
            print("*     *")
            print("*  X  *")
            print("*     *")
            print(" ***** ")

        elif tipe == 4:
            print("  *")
            print(" **")
            print("***")
            print(" **")
            print("  *")

    print("SELESAI!")
if __name__ == '__main__':
    main ()