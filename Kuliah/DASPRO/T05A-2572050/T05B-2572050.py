#File: T05B-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Hitung Genap
#Kamus Data
#n : var. input oleh user (int)
#total : var. hasil hitungan total bilangan genap (int)
#jumlah : var. untuk mengetahui ada berapa bilangan genap (int)
#angka : var. input oleh user berupa angka yang akan dimasukan (int)
#rata : var. menghitung rata-rata bilangan genap (int)


def main () :
    n = int(input())
    total = 0
    jumlah = 0
    i = 0
    while i < n:
        angka = int(input())
        if angka % 2 == 0:
            total += angka
            jumlah += 1
        i += 1
    if jumlah > 0:
        rata = total / jumlah
    else:
        rata = 0
    print("Total Bilangan genap:", total)
    print(f"Rata-rata bilangan genap:{rata:.2f}")
if __name__ == '__main__':
    main ()

