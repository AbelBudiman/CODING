#File: T04G-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Primetime
#Kamus Data
#n : var. input oleh user (int)
#i : var. untuk mengulangin bilangin (int)
#prima : var. hasil untuk membedakan bilangan prima atau bukan (str)


def main () :
    n = int(input("N : "))
    if n <= 1:
        print("bukan prima")
    else:
        prima = True
        for i in range(2, n):
            if n % i == 0:
                prima = False
        if prima:
            print("prima")
        else:
            print("bukan prima")
if __name__ == '__main__':
    main ()