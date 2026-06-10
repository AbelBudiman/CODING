#======================
# File : no3_2572050.py
# Penulis : 2572050 - Abel Budiman Hardi Kustandi
# Program Kuis3 - Nested Loop
# Kamus Data 
# a = var. input untuk berapa kali loop (int)
# i = var. untuk berapa ke sampingnya (int)
# s = var. untuk berapa spasi yang di berikan (int)
# k = var. untuk mencetak angka turun (int) 

def main ():
    a = int(input("A: "))
    for i in range(a, 0, -1):
        for s in range(a - i):
            print("  ", end="")
        if i % 2 == 1:
            start = i
        else:
            start = i
        k = start
        while k > 0:
            print(k, end=" ")
            k -= 2
            if k > 0:
                print("@ ", end="")
            else:
                if i % 2 == 0:
                    print("@ ", end="")
        print()
if __name__ == '__main__':
    main()