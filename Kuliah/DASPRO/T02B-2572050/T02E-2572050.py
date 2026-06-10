#File: T02E-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Penentuan Segitiga
#Kamus Data
#sisi1: var. menerima input untuk sisi pertama
#sisi1: var. menerima input untuk sisi kedua
#sisi1: var. menerima input untuk sisi ketiga
#siku = var. mengecek apakah siku siku
#siku2 = var. mengecek apakah siku siku


def main () :
    #input oleh user berupa angka
    sisi1 = int(input("Sisi 1: "))
    sisi2 = int(input("Sisi 2: "))
    sisi3 = int(input("Sisi 3: "))
    #konversi untuk mencari siku-siku
    siku = (sisi1*sisi1)+(sisi2*sisi2) 
    siku2 = sisi3*sisi3

    #condition
    #konversi untuk mencari apakah panjang ini segitiga atau bukan
    if sisi1 + sisi2 <= sisi3 or sisi1 + sisi3 <= sisi2 or sisi2 + sisi3 <= sisi1:
        print("Bukan Segitiga!")
    #pengecekan apakah siku-siku atau bukan
    elif siku == siku2:
        print("Segitiga Siku-Siku")
    #pengecekan segitiga sembarang
    else:
        print("Segitiga Sembarang")

if __name__ == '__main__':
    main ()

