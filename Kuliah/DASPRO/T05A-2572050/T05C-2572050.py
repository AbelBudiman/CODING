#File: T05C-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Calculator While
#Kamus Data
#hasil : var. input oleh user dan juga menjadi tempat menyimpan angka (int)
#operator : var. menyimpan operator (str)
#angka : var. input oleh user (int)


def main () :
    hasil = int(input(""))
    operator = ""
    angka = int(input(""))
    while angka != 999:
        operator = str(input(""))
        if operator == "+":
            hasil += angka
        elif operator == "-":
            hasil -= angka
        elif operator == "*":
            hasil *= angka
        elif operator == "/":
            hasil /= angka
        angka = int(input(""))
    print("Hasil perhitungan:", hasil)

if __name__ == '__main__':
    main ()

