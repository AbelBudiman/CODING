#File: Tugas3-C-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Konversi angka ke huruf
#Kamus Data
#bilA: var. menerima input untuk bilangan pertama
#bilB: var. menerima input unutk bilangan kedua
#hasil : var. pertambahan dari bilA ke bilB

def main ():
    #input oleh user berupa bilangan
    bilA = int(input("A: "))
    bilB = int(input("B: "))
    #konversi pertambahan bilA dan bilB
    hasil = bilA + bilB
    #output
    print(bilA, "+", bilB, "=",end=" ")
    
    # satuan
    #condition
    if (hasil == 1):
        print("satu")
    if (hasil == 2):
        print("dua")
    if (hasil == 3):
        print("tiga")
    if (hasil == 4):
        print("empat")
    if (hasil == 5):
        print("lima")
    if (hasil == 6):
        print("enam")
    if (hasil == 7):
        print("tujuh")
    if (hasil == 8):
        print("delapan")
    if (hasil == 9):
        print("sembilan")
    if (hasil == 10):
        print("sepuluh")

    #belasan
    #condition
    if (hasil == 11):
        print("sebelas")
    if (hasil == 12):
        print("dua belas")
    if (hasil == 13):
        print("tiga belas")
    if (hasil == 14):
        print("empat belas")
    if (hasil == 15):
        print("lima belas")
    if (hasil == 16):
        print("enam belas")
    if (hasil == 17):
        print("tujuh belas")
    if (hasil == 18):
        print("delapan belas")
    if (hasil == 19):
        print("sembilan belas")
    if (hasil == 20):
        print("dua puluh")


if __name__ == '__main__':
    main ()