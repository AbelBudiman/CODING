#File: T07C-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Digit Ganjil
#Kamus Data
#n : var. input oleh user berupa angka (int)
#digit : var. untuk menghitung digit pada deret (int)
#hitung : var. menambah jumlah digit yg dihitung oleh var. digit (int)


def main () :
    def hitungDigitGanjil(n):
        hitung = 0
        for digit in str(n):
            if int(digit) % 2 != 0:
                hitung += 1
        print("Total digit ganjil:", hitung)

    n = input()
    hitungDigitGanjil(n)
if __name__ == '__main__':
    main ()

