#File: T09A-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Nilai Rata-rata dan Nilai Maksimum
#Kamus Data
# n : var. input oleh user (int)
# arry : var. untuk menyimpan bilangan input user (list)
# total : var. untuk perhitungan total dari hasil input (int)
# maks : var. angka terbesar yang di input oleh user (int)
# rata : var. hasil perhitungan rata-rata dari total (int)
# indeksMax : var. posisi angka terbesar (int)

def main():
    n = int(input("Berapa bilangan yang akan di-input? "))

    arry = [0] * n

    for i in range(0,n):
        print("Masukkan elemen ke-", i, ":", end="")
        arry[i] = int(input())

    total = 0
    maks = arry[0]
    indeksMax = 0

    for i in range(n):
        total += arry[i]

        if arry[i] > maks:
            maks = arry[i]
            indeksMax = i

    rata = total / n

    print("Isi array:", arry)
    print("Rata-rata:", rata)
    print("Nilai terbesar:", maks, "terdapat pada indeks:", indeksMax)

if __name__ == '__main__':
    main()