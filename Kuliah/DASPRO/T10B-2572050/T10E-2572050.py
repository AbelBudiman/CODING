#File: T10E-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#IPK
#Kamus Data
#n : input jumlah mata kuliah (int)
#nilai : var. array nilai angka (int)
#sks : var. array bobot SKS (int)
#i : var. counter (int)
#mutu : var. nilai mutu (int)
#totalMutu : var. total mutu x SKS (int)
#totalSks : var. total seluruh SKS (int)
#ipk : var. hasil IPK (int)

def main():
    n = int(input("Jumlah Mata Kuliah : "))
    nilai = [0] * n
    sks = [0] * n
    totalMutu = 0
    totalSks = 0

    for i in range(n):
        print("----------------------")
        nilai[i] = int(input("Nilai Mata Kuliah " + str(i+1) + " : "))
        sks[i] = int(input("SKS Mata Kuliah " + str(i+1) + " : "))

    print("----------------------")
    print("Konversi:")

    for i in range(n):
        if nilai[i] >= 80:
            huruf = "A"
            mutu = 4
        elif nilai[i] >= 65:
            huruf = "B"
            mutu = 3
        elif nilai[i] >= 50:
            huruf = "C"
            mutu = 2
        else:
            huruf = "D"
            mutu = 1

        print(nilai[i], "(" + str(sks[i]) + " SKS) ->", huruf)
        totalMutu = totalMutu + (mutu * sks[i])
        totalSks = totalSks + sks[i]

    ipk = totalMutu / totalSks
    print("----------------------")
    print("Total mutu x SKS :", totalMutu)
    print("Total SKS :", totalSks)
    print(f"IPK = {totalMutu} / {totalSks} = {ipk:.3}")

if __name__ == '__main__':
    main()