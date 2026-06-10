#File: T10B-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Nilai
#Kamus Data
# n        : var. input jumlah siswa (int)
# i        : var. pencacah perulangan (int)
# nama     : var. array nama siswa (list)
# nilai    : var. array nilai siswa (list)
# jumlah   : var. total nilai siswa (int)
# rata     : var. rata-rata nilai siswa (float)
# idx_min  : var. indeks nilai terkecil (int)
# idx_max  : var. indeks nilai terbesar (int)

def cariMin(data, n):
    minNilai = data[0]
    idxMin = 0

    for i in range(n):
        if data[i] < minNilai:
            minNilai = data[i]
            idxMin = i
    return idxMin

def cariMax(data, n):
    maxNilai = data[0]
    idxMax = 0

    for i in range(n):
        if data[i] > maxNilai:
            maxNilai = data[i]
            idxMax = i
    return idxMax


def main():
    n = int(input(""))
    nama = [""] * n
    nilai = [0] * n

    for i in range(n):
        nama[i] = input()
    for i in range(n):
        nilai[i] = int(input(""))
    jumlah = 0

    for i in range(n):
        jumlah = jumlah + nilai[i]

    rata = jumlah / n
    idxMin = cariMin(nilai, n)
    idxMax = cariMax(nilai, n)
    print("Nama - Nilai:")

    for i in range(n):
        print(nama[i], "-", nilai[i])

    print("Jumlah Nilai:", jumlah)
    print("Rata-rata Nilai:", rata)
    print("Nilai Terendah:", nama[idxMin], "-", nilai[idxMin])
    print("Nilai Tertinggi:", nama[idxMax], "-", nilai[idxMax])

if __name__ == "__main__":
    main()