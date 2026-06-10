#======================
# File : Kuis1-3.py
# Penulis : 2572050 - Abel Budiman Hardi Kustandi
# Program Kuis1 - Konversi Tinggi Badan
# Kamus Data 
# minggu : var. untuk menerima input (interger)

def main ():
    minggu = int(input("Minggu = "))
    if (minggu <= 3):
        print("Tahap perencanaan")
    elif (minggu <=6):
        print("Tahap pengembangan")
    elif (minggu <=9):
        print("Tahap pengujian")
    else:
        print("Tahap penyelesaian")

if __name__ == '__main__':
    main()   