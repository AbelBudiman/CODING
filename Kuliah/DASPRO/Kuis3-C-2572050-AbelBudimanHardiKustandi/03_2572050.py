# File : Kuis3-3.py
# Program Array
# Kamus Data
# A : var. utk array(integer)
# i : var. utk pengendali for (integer)
# N : var. utk ukuran array (integer)
def main():
    N = 10
    A = [None]*N
    for i in range(0,N,1):
        A[i] = (i+1) * 3
    for i in range(0,N,1):
        print(A[i], end=" ")
    print

    for i in range(N-1,1,-1):
        A[i] = A[i-1] + i

    for i in range(0,N,2):
        print(A[i], end=" ")
    print
    for i in range(1,N,2):
        print(A[i], end=" ")

if __name__ == '__main__':
    main()