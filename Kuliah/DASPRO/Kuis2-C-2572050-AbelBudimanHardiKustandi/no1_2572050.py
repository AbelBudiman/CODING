# File : no1_2572050.py
# Program Kuis1 - Program Jumlah Data dengan While
# x : var. input utk nilai data x (interger)
# genap : var. utk pengendali boolean (boolean)
# sum : var. utk hitung jumlah (integer)

def main ():
    x = int(input("Nilai x : "))
    genap = False
    sum = 10
    while (x != 999) and (not genap): 
        if (x % 2 == 0):
            genap = True                  
        elif (x < 0):
            sum = sum + x                 
            print (x)                     
        elif (x % 3 == 0):
            print (x)                     
            sum = sum - x
        x = int(input("Nilai x : "))
    print("Jumlah :",sum)

if __name__ == '__main__':
    main()

# Penulis : 2572050 - Abel Budiman Hardi Kustandi