#File: T10A-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Total Selisih
#Kamus Data
# n          : var. input jumlah data (int)
# i          : var. pencacah perulangan (int)
# a, b, c    : var. array bilangan (list)
# total      : var. total seluruh selisih (int)
# selisih    : var. hasil selisih tiap indeks (int)

def Hselisih(x, y):
    if x > y:
        hasil = x - y
    else:
        hasil = y - x
    return hasil


def main():
    n = int(input(""))
    a = [0] * n
    b = [0] * n
    c = [0] * n

    for i in range(n):
        a[i] = int(input(""))
    for i in range(n):
        b[i] = int(input(""))
    for i in range(n):
        c[i] = int(input(""))

    total = 0
    for i in range(n):
        selisih = Hselisih(a[i], b[i]) + Hselisih(b[i], c[i]) + Hselisih(c[i], a[i])
        print(selisih, end=" ")
        total = total + selisih
    print()
    print("Total selisih:", total)


if __name__ == "__main__":
    main()