#File: T02G-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Angka ke huruf
#Kamus Data
#angka: var. menerima input untuk bilangan pertama
#ratus: var. akumulasi ratus dari angka
#sisa: var. akumulasi sisa dari angka
#puluh: var. akumulasi dari sisa
#satuan: var. akumulasi dari sisa

def main () :
    #input oleh user berupa angka
    angka = int(input("Angka: "))
    #konversi
    ratus = angka// 100
    sisa = angka % 100
    puluh = sisa // 10
    satuan = sisa % 10

    #condition
    #ratusan
    if ratus == 1:
        print ("seratus", end=" ")
    elif ratus == 2:
        print ("dua ratus", end=" ")
    elif ratus == 3:
        print ("tiga ratus", end=" ")
    elif ratus == 4:
        print ("empat ratus", end=" ")
    elif ratus == 5:
        print ("lima ratus", end=" ")
    elif ratus == 6:
        print ("enam ratus", end=" ")
    elif ratus == 7:
        print ("tujuh ratus", end=" ")
    elif ratus == 8:
        print ("delapan ratus", end=" ")
    elif ratus == 9:
        print ("sembilan ratus", end=" ")
    #puluhan
    if sisa < 10:
        if satuan == 1:
            print (" satu", end=" ")
        elif satuan == 2:
            print (" dua", end=" ")
        elif satuan == 3:
            print (" tiga", end=" ")
        elif satuan == 4:
            print (" empat", end=" ")
        elif satuan == 5:
            print (" lima", end=" ")
        elif satuan == 6:
            print (" enam", end=" ")
        elif satuan == 7:
            print (" tujuh", end=" ")
        elif satuan == 8:
            print (" delapan", end=" ")
        elif satuan == 9:
            print (" sembilan", end=" ")
    elif sisa == 10:
        print (" sepuluh", end=" ")
    elif sisa == 11:
        print (" sebelas", end=" ")
    elif sisa < 20:
        if sisa == 12:
            print (" dua belas", end=" ")
        elif sisa == 13:
            print (" tiga belas", end=" ")
        elif sisa == 14:
            print (" empat belas", end=" ")
        elif sisa == 15:
            print (" lima belas", end=" ")
        elif sisa == 16:
            print (" enam belas", end=" ")
        elif sisa == 17:
            print (" tujuh belas", end=" ")
        elif sisa == 18:
            print (" delapan belas", end=" ")
        elif sisa == 19:
            print (" sembilan belas", end=" ")
    else:
        if puluh == 2:
            print (" dua puluh", end=" ")
        elif puluh == 3:
            print (" tiga puluh", end=" ")
        elif puluh == 4:
            print (" empat puluh", end=" ")
        elif puluh == 5:
            print (" lima puluh", end=" ")
        elif puluh == 6:
            print (" enam puluh", end=" ")
        elif puluh == 7:
            print (" tujuh puluh", end=" ")
        elif puluh == 8:
            print (" delapan puluh", end=" ")
        elif puluh == 9:
            print (" sembilan puluh", end=" ")

if __name__ == '__main__':
    main ()

