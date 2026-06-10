#======================
# File : no2_2572050.py
# Penulis : 2572050 - Abel Budiman Hardi Kustandi
# Program Kuis2 - Kelipatan 
# Kamus Data 
# a : var. input untuk kelipatan (int)
# b : var. input untuk batas (int)
# i : var. untuk pengulangan kelipatan (int)
   
def main ():
    a = int(input("a : "))
    b = int(input("b : "))
    print("Bilangan kelipatan", a, "yang <=",b ,":")
    for i in range (a,b,a):
        print (i)
    
if __name__ == '__main__':
    main()