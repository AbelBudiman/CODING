#File: T05A-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Print Kata
#Kamus Data
#kata : var. input oleh user (str)
#hasil : var. untuk menyimpan kata yang dituliskan sebelumnya (str)


def main () :
    kata = str(input(""))
    hasil = " "

    while kata != "selesai":
        if hasil == " ":
            hasil = kata
        else:
            hasil += " - " + kata
        kata = str(input(""))
    print(hasil + ".")
if __name__ == '__main__':
    main ()

