#File: Tugas2-C-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Konversi pembagian habis
#Kamus Data
#bilA: var. menerima input untuk bilangan pertama
#bilB: var. menerima input unutk bilangan kedua
#op : var. menerima input berupa operator hitung

def main ():
    #input oleh user berupa bilangan
    bilA = int(input("A: "))
    bilB = int(input("B: "))
    #input oleh user berupa operator hitung
    op = str(input("Operator: "))

    #condition
    if op == "+":
        #output pertambahan
        print(bilA, "+", bilB, "=", bilA + bilB)
    elif op == "-":
        #output pengurangan
        print(bilA, "-", bilB, "=", bilA - bilB)
    elif op == "*":
        #output perkalian
        print(bilA, "*", bilB, "=", bilA * bilB)
    elif op == "/":
        if bilB == 0:
            #output pembagian jika dibagi nol
            print("Division by zero!")
        else:
            #output pembagian
            print(bilA, "/", bilB, "=", bilA / bilB)

if __name__ == '__main__':
    main ()