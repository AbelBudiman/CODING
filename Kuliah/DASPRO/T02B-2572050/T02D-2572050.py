#File: T02D-C-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Konversi operator
#Kamus Data
#angka1 = var. menerima input angka dari user
#angka2 = var. menerima input angka dari user
#angka3 = var. menerima input angka dari user
#angka4 = var. menerima input angka dari user
#op1 = var. menerima input operator dari 
#op2 = var. menerima input operator dari user
#op3 = var. menerima input operator dari user
#hasil1 = var. menghitung angka pertama dan kedua
#hasil2 = var. menghitung hasil1 dengan angka ketiga
#hasil3 = var. menghitung hasil2 dengan angka keempat

def main () :
    #input oleh user berupa angka
    angka1 = int(input("Angka 1: "))
    angka2 = int(input("Angka 2: "))
    angka3 = int(input("Angka 3: "))
    angka4 = int(input("Angka 4: "))
    #input oleh user berupa operator
    op1 = str(input("operator 1: "))
    op2 = str(input("operator 2: "))
    op3 = str(input("operator 3: "))

    #condition
    #hitungan untuk hasil pertama
    if op1 == "+":
        hasil1 = angka1 + angka2
    elif op1 == "-":
        hasil1 = angka1 - angka2
    elif op1 == "*":
        hasil1 = angka1 * angka2
    elif op1 == "/":
        hasil1 = angka1 / angka2
    #hitungan untuk hasil kedua
    if op2 == "+":   
       hasil2 = hasil1 + angka3
    elif op2 == "-":
        hasil2 = hasil1 - angka3
    elif op2 == "*":
        hasil2 = hasil1 * angka3
    elif op2 == "/":
        hasil2 = hasil1 / angka3
    #hitungan untuk hasil ketiga
    if op3 == "+":
        hasil3 = hasil2 + angka4
    elif op3 == "-":
        hasil3 = hasil2 - angka4
    elif op3 == "*":
        hasil3 = hasil2 * angka4
    elif op3 == "/":
        hasil3 = hasil2 / angka4
        
    #output untuk hasil final
    print ("((",angka1, op1 ,angka2,")",op2,angka3,")",op3,angka4,"=",hasil3)

if __name__ == '__main__':
    main ()

