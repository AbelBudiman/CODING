#File: T07D-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Bilangan Prima
#Kamus Data
#kata : var. input oleh user (str)
#hasil : var. untuk menyimpan kata yang dituliskan sebelumnya (str)


def main () :
    def cekPrima(n):
        if n <= 1:
            print(n, "bukan bilangan prima")
        pembagi = 0
        for i in range(1,n+1):
            if n % i == 0:
                pembagi += 1
        if pembagi == 2:
            print(n, "adalah bilangan prima")
        else:
            print(n, "bukan bilangan prima")

    while True:
        n = int(input("Masukkan bilangan (9999 untuk berhenti): "))
        if n == 9999:
            print("Program selesai.")
        cekPrima(n)

if __name__ == '__main__':
    main ()

