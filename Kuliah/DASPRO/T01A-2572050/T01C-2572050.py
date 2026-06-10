#File: T01C-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Konversi rata-rata nilai dari 3 input user
#Kamus Data
#nilai1 : var. menerima input user nilai pertama(int)
#nilai2 : var. menerima input user nilai kedua(int)
#nilai3 : var. menerima input user nilai ketiga(int)
#total : var. berupa hasil penjumlahan dari semua nilai yang di input(int)
#rata = var. berupa pembagian dari hasil total nilai (int)

def main():
    #user memasukan input berdasarkan nilai yang ditanyakan
    nilai1 = int(input("Masukan Nilai Pertama : "))
    nilai2 = int(input("Masukan Nilai Kedua : "))
    nilai3 = int(input("Masukan Nilai Ketiga : "))
    total = nilai1 + nilai2 + nilai3
    rata = total//3
    print("Rata-rata nilai : ",rata)

if __name__ == '__main__':
    main ()