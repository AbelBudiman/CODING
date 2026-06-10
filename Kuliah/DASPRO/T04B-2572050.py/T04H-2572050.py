#File: T04H-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Terkecil ke-2
#Kamus Data
#n : var. input oleh user (int)
#min1 : var. hasil dari jumlah


def main () :
    n = int(input("N: "))
    for i in range(n-1):
        angka = int(input(" "))
        if angka < min1:
            min1 = angka
    min2 = None
    for i in range(n):
        angka = int(input(" "))
        if angka != min1:
            if min2 is None or angka < min2:
                min2 = angka
    print("Terkecil ke-2:", min2)
    
if __name__ == '__main__':
    main ()