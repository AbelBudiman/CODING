# Program Array
# Kamus Data
# N : jumlah data (integer)
# A : array 
# i : var. pengendali for (interger)
# mini : data nilai terkecil habis dibagi 3
# maxi : data nilai terbesar habis dibagi 3

def main():
    N = int(input("N : "))
    A = [0] * N

    for i in range(N):
        A[i] = int(input("Data : "))

    print("Nilai yang habis dibagi 3 :", end=" ")
    for i in range(N):
        if A[i] % 3 == 0:
            print(A[i], end=" ")
    print()

    print("Nilai yang tidak habis dibagi 3 :", end=" ")
    for i in range(N):
        if A[i] % 3 != 0:
            print(A[i], end=" ")
    print()

    mini = -1
    maxi = -1

    for i in range(N):
        if A[i] % 3 == 0:

            if mini == -1 or A[i] < A[mini]:
                mini = i

            if maxi == -1 or A[i] > A[maxi]:
                maxi = i

    print("Nilai terkecil yang habis dibagi 3 :",
          A[mini], "pada indeks ke-", mini)

    print("Nilai terbesar yang habis dibagi 3 :",
          A[maxi], "pada indeks ke-", maxi)
    
    print("Nilai dalam array setelah penukaran data (dicetak dari elemen terakhir) :")

    for i in range(N-1,-1,-1):
        print(A[i], end=" ")

if __name__ == '__main__':
    main()
