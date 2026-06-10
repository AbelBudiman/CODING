#File: T08E-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Decode
#Kamus Data
# n : var. input oleh user (int)
# angka : var. untuk konversi angka ke huruf (int->str)
# digit : var. untuk deret (str)
# hasil : var. hasil dari rentetan angka yg menjadi huruf (str)


def konversi(angka):
    if angka == '0': return 'D'
    elif angka == '1': return 'P'
    elif angka == '2': return 'N'
    elif angka == '3': return 'Q'
    elif angka == '4': return 'Y'
    elif angka == '5': return 'R'
    elif angka == '6': return 'O'
    elif angka == '7': return 'S'
    elif angka == '8': return 'H'
    elif angka == '9': return 'T'

def decode(n):
    hasil = ""
    for digit in str(n):
        hasil += konversi(digit)
    return hasil

def main():
    n = int(input("N: "))
    print("String hasil decode:", decode(n))

if __name__ == "__main__":
    main()