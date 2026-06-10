#File: T01A-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Mengubah panjang dan lebar menjadi luas persegi panjang
#Kamus Data
#panjang: var. menerima input user berupa panjang (int)
#lebar : var. menerima input user berupa lebar (int)
#hasil : var. hasil konversi perkalian antara panjang dan lebar

def main ():
    #input panjang oleh user
    panjang = int(input("Masukan Panjang : "))
    #input lebar oleh user
    lebar = int(input("Masukan Lebar : "))
    #konversi perkalian panjang dan lebar
    hasil = panjang*lebar
    #output dari luas persegi panjang
    print ("Luas Persegi Panjang : ", hasil)
if __name__ == '__main__':
    main ()