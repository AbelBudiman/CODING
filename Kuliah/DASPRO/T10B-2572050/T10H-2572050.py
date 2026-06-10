#File: T10H-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
# Kata
# Kamus Data
# huruf : var. array karakter (str)
# angka : var. input angka lima digit (int)
# N : var. jumlah data (int)
# i, j : var. counter (int)
# hasil : var. hasil kata (str)
# idx : var. indeks array huruf (str)

def main():
    huruf = [""] * 10
    print("Masukkan huruf :")

    for i in range(10):
        huruf[i] = input()

    N = int(input("N : "))
    print("Masukan", N, "angka lima digit:")

    for i in range(N):
        angka = input("Angka ke-" + str(i+1) + " : ")
        hasil = ""
        for j in range(5):
            idx = int(angka[j])
            hasil = hasil + huruf[idx]
        print(hasil)

if __name__ == '__main__':
    main()