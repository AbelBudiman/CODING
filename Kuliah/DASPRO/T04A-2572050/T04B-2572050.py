#File: T04B-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Ganjil Genap
#Kamus Data
#n : var. input oleh user (int)


def main () :
    jumlahganjil = 0
    totalganjil = 0
    jumlahgenap = 0
    totalgenap = 0
    n = int(input("N: "))
    for i in range(n):
        angka = int(input(" "))

        if angka % 2 == 0:
            jumlahgenap += 1
            totalgenap += angka
        else:
            jumlahganjil += 1
            totalganjil += angka

    print("Jumlah Bilangan Ganjil:", jumlahganjil)
    print("Total Bilangan Ganjil:", totalganjil)
    print("Jumlah Bilangan Genap:", jumlahgenap)
    print("Total Bilangan Genap:", totalgenap)

if __name__ == '__main__':
    main ()

