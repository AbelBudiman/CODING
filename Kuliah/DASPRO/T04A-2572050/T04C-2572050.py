#File: T04C-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#A Sequence of The Evens
#Kamus Data
#n : var. input oleh user (int)
#i : var. penambahan untuk for (int)


def main () :
    n = int(input(" "))
    for i in range(2, 2*n+1, 2):
        print(i, end=" ")

if __name__ == '__main__':
    main ()

