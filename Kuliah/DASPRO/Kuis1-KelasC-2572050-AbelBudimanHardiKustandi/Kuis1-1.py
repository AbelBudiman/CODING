#======================
# File : Kuis1-1.py
# Penulis : 2572050 - Abel Budiman Hardi Kustandi
# Program Kuis1 - Percabangan
# Kamus Data 
# x : var. untuk menerima input (interger)
# y : var. untuk menerima input (interger)

def main ():

    x = int(input("Nilai x : "))
    y = int(input("Nilai y : "))

    if (x // y > 3):
        if (y < 0 ): 
            x = x + y 
        else:
            x == x - y 
    else:
        if(x % 30 == 0) or (x > 10):
            y = x - 5
        else:
            x = x % y

    print("Nilai x : ",x, "Nilai y : ", y) 

if __name__ == '__main__':
    main()