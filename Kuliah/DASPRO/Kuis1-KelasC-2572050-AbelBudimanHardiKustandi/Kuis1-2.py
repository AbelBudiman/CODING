#======================
# File : Kuis1-2.py
# Penulis : 2572050 - Abel Budiman Hardi Kustandi
# Program Kuis1 - Konversi Tinggi Badan
# Kamus Data 
# nama : var. untuk menerima input (string)
# tinggi : var. untuk menerima input (float)
# mm : var. konversi milimeter (interger)
# cm : var. konversi centimeter (interger)

def main ():
    nama = str(input("Nama = "))
    tinggi = float(input("Tinggi = "))
    
    mm = tinggi * 1000
    cm = tinggi * 100

    print("Tinggi badan ", nama, "adalah ",tinggi," meter atau ", cm, "cm atau ", mm, " mm.")
if __name__ == '__main__':
    main()