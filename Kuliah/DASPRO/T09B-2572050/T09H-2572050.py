#File: T09H-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Nilai Siswa

#Kamus Data
# nama : var. array nama siswa (list)
# nilai : var. array nilai siswa (list)
# total : var. total seluruh nilai siswa (int)
# rata : var. hasil rata-rata nilai siswa (float)
# maxNilai : var. nilai tertinggi siswa (int)
# indeksMax : var. indeks nilai tertinggi (int)

def main():
    nama = [""] * 10
    nilai = [0] * 10

    total = 0

    for i in range(10):
        print("Nama Siswa", i + 1, ": ", end="")
        nama[i] = input()
        print("Nilai Siswa", i + 1, ": ", end="")
        nilai[i] = int(input())
        print("---------------------------")

        total += nilai[i]
    maxNilai = nilai[0]
    indeksMax = 0

    for i in range(10):
        if nilai[i] > maxNilai:
            maxNilai = nilai[i]
            indeksMax = i
    rata = total / 10

    print("Siswa dengan nilai tertinggi diperoleh oleh",nama[indeksMax],"dengan nilai",maxNilai)
    print("Nilai rata-rata:", rata)
    print("Daftar siswa dengan nilai diatas nilai rata-rata:")

    for i in range(10):
        if nilai[i] > rata:
            print(nama[i], nilai[i])

if __name__ == '__main__':
    main()