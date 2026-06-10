#File: T01E-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Mengubah panjang, lebar, dan tinggi menjadi volume balok
#Kamus Data
#panjang: var. menerima input user berupa panjang (int)
#lebar : var. menerima input user berupa lebar (int)
#tinggi : var. menerima input user berupa tinggi (int)
#volume : var. hasil konversi perkalian antara panjang, lebar, dan tinggi (int)

def main ():
    #input panjang oleh user
    panjang = int(input("Masukan Panjang : "))
    #input lebar oleh user
    lebar = int(input("Masukan Lebar : "))
    #input tinggi oleh user
    tinggi = int(input("Masukan Tinggi : "))
    #konversi perkalian panjang, lebar, dan tinggi
    volume = panjang*lebar*tinggi
    #output dari luas persegi panjang
    print ("Volume balok : ", volume)
if __name__ == '__main__':
    main ()