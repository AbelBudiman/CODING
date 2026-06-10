# File: T11A-2572050.py
# Penulis: 2572050 - Abel Budiman Hardi Kustandi
# ReversePlus
# Kamus Data
# N : var. input jumlah data (int)
# A : var. array integer (int)
# i : var. counter (int)
# hasil : var. array hasil reverse (int)

def ReversePlus(arr, n):
    hasil = [0] * n
    j = 0

    for i in range(n-1, -1, -1):
        hasil[j] = arr[i]
        j = j + 1

    minIdx = 0
    maxIdx = 0

    for i in range(n):
        if hasil[i] < hasil[minIdx]:
            minIdx = i
        if hasil[i] > hasil[maxIdx]:
            maxIdx = i

    temp = hasil[0]
    hasil[0] = hasil[minIdx]
    hasil[minIdx] = temp

    temp = hasil[n-1]
    hasil[n-1] = hasil[maxIdx]
    hasil[maxIdx] = temp

    return hasil

def main():
    N = int(input("N : "))
    A = [0] * N

    for i in range(N):
        A[i] = int(input("Masukkan angka ke-" + str(i+1) + " : "))
    print("Urutan mula-mula :", end=" ")

    for i in range(N):
        print(A[i], end=" ")
    print()

    hasil = ReversePlus(A, N)
    print("Urutan yang direverse plus :", end=" ")

    for i in range(N):
        print(hasil[i], end=" ")

if __name__ == '__main__':
    main()