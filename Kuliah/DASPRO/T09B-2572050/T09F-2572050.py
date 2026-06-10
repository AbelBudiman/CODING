#File: T09F-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Huruf Vokal
#Kamus Data
# kalimat : var. input oleh user (str)
# karakter : var. jumlah karakter tanpa spasi (int)
# a : var. jumlah huruf a (int)
# i : var. jumlah huruf i (int)
# u : var. jumlah huruf u (int)
# e : var. jumlah huruf e (int)
# o : var. jumlah huruf o (int)
# huruf : var. karakter yang sedang dicek (str)

def main():
    kalimat = input("Masukkan kalimat (diakhiri titik): ")
    karakter = 0
    a = 0
    i = 0
    u = 0
    e = 0
    o = 0

    for huruf in kalimat:
        if huruf != " " and huruf != ".":
            karakter += 1
        if huruf == "a":
            a += 1
        elif huruf == "i":
            i += 1
        elif huruf == "u":
            u += 1
        elif huruf == "e":
            e += 1
        elif huruf == "o":
            o += 1
    print("Banyak karakter (tanpa spasi):", karakter)
    print("Jumlah huruf a:", a)
    print("Jumlah huruf i:", i)
    print("Jumlah huruf u:", u)
    print("Jumlah huruf e:", e)
    print("Jumlah huruf o:", o)

if __name__ == '__main__':
    main()