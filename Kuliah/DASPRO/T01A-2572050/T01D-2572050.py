#File: T01D-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Konversi keliling lingkaran
#Kamus Data
#jari: var. menerima input user berupa jari-jari(int)
#lingkaran : var. berupa hasil konversi keliling lingkaran(float)

def main():
    #user memasukan input berupa jari-jari lingkaran
    jari = int(input("Masukan jari-jari: "))
    #konversi keliling lingkaran
    lingkaran = 2*3.14*jari
    #output yang dihasilkan 
    print("Keliling lingkaran : ",lingkaran)

if __name__ == '__main__':
    main ()