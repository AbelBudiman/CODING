#File: T10G-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Pencarian Perbedaan
#Kamus Data
#n : input jumlah data array A
#m : input jumlah data array B
#A : var. array (int)
#B : var. array (int)
#i : var.counter (int)
#j : var.counter (int)
#beda : penanda data ditemukan

def main():
    n = int(input("A : "))
    A = [0] * n

    for i in range(n):
        A[i] = int(input(""))

    m = int(input("B : "))
    B = [0] * m

    for i in range(m):
        B[i] = int(input(""))
    print("Hanya di A :", end=" ")

    for i in range(n):
        beda = False
        j = 0
        while j < m and beda == False:
            if A[i] == B[j]:
                beda = True
            j = j + 1
        if beda == False:
            print(A[i], end=" ")
    print()
    print("Hanya di B :", end=" ")

    for i in range(m):
        beda = False
        j = 0
        while j < n and beda == False:
            if B[i] == A[j]:
                beda = True
            j = j + 1
        if beda == False:
            print(B[i], end=" ")

if __name__ == '__main__':
    main()