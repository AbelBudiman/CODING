#File: T04E-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Hitung Mundur Kelipatan
#Kamus Data
#n : var. input oleh user (int)
#i : var. hasil dari bilangan kelipatan 3


def main () :
    n = int(input("N: "))
    print("Bilangan kelipatan 3 dari", n, "sampai 0:")
    for i in range(n, -1, -1):
        if i % 3 == 0:
            print(i, end=" ")
if __name__ == '__main__':
    main ()