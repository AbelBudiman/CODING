#File: T01-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Membaca nama seorang anak, dan usianya pada tahun ini.
#Kamus Data
#angka1 : var. menerima input user berupa angka (int)
#angka2 : var. menerima input user berupa angka (int)
#angka3 : var. menerima input user berupa angka (int)
#kecil : var. menetukan posisi angka (int)
#besar : var. menetukan posisi angka (int)
#tengah : var. menetukan posisi angka (int)

def main():
    #user memasukan input berupa angka
    angka1 = int(input("a: "))
    angka2 = int(input("b: "))
    angka3 = int(input("c: "))

#condition
    if (angka1 > angka2 and angka1 < angka3) or (angka1 < angka2 and angka1 > angka3):
        tengah = angka1
        kecil = angka2 if angka2 < angka3 else angka3
        besar = angka3 if angka2 < angka3 else angka2

    elif (angka2 > angka1 and angka2 < angka3) or (angka2 < angka1 and angka2 > angka3):
        tengah = angka2
        kecil = angka1 if angka1 < angka3 else angka3
        besar = angka3 if angka1 < angka3 else angka1

    else:
        tengah = angka3
        kecil = angka1 if angka1 < angka2 else angka2
        besar = angka2 if angka1 < angka2 else angka1

    #output
    print("Nilai", tengah, "di antara", kecil, "dan", besar)

if __name__ == '__main__':
    main()