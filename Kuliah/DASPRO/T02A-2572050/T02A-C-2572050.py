#File: Tugas1-C-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Konversi pembagian habis
#Kamus Data
#bilA: var. menerima input untuk bilangan pertama
#bilB: var. menerima input unutk bilangan kedua
#hasil : var. konversi dari bilA ke bilB

def main () :
    #input oleh user
    bilA=int(input("A: "))
    bilB=int(input("B: "))
    #konversi dari bilA ke bilB
    hasil = bilA%bilB
    #condition
    if hasil ==0:
        #output true
        print (bilA,"habis dibagi",bilB)
    else:
        #output false
        print (bilA,"tidak habis dibagi",bilB)

if __name__ == '__main__':
    main ()

