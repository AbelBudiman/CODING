#File: T09C-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Reverse Array
#Kamus Data
# n : var. input oleh user (int)
# arr : var. array untuk menyimpan input user (list)
# kiri : var. indeks awal array untuk proses pembalikan (int)
# kanan : var. indeks akhir array untuk proses pembalikan (int)
# kos : var. penyimpanan sementara (str)

def main():
    n = int(input("Masukkan N: "))

    arry = [""] * n

    for i in range(n):
        print("Masukkan elemen ke-", i, ":", end="")
        arry[i] = int(input())

    print("Sebelum dibalik:", arry)

    kiri = 0
    kanan = n - 1

    while kiri < kanan:
        kos = arry[kiri]
        arry[kiri] = arry[kanan]
        arry[kanan] = kos

        kiri += 1
        kanan -= 1
    
    print("Sesudah dibalik:", arry)
if __name__ == '__main__':
    main()