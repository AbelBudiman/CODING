def main():
    N = 3
    A = [[None]*N for i in range (N)]
    B = [[None]*N for i in range (N)]
    C = [[None]*N for i in range (N)]

    for i in range (0,N,1):
        for j in range (0,N,1):
            print ("A[",i,",",j,"]:", end = " ")
            A[i][j] = int(input("Nilai :" ))
            print ("B[",i,",",j,"]:", end = " ")
            B[i][j] = int(input("Nilai :" ))

    for i in range (0,N,1):
        for j in range (0,N,1):
            C[i][j] = A[i][j] + B[i][j]

    for j in range (0,N,1):
        for i in range (0,N,1):
            print(C[i][j],end=" ")
        print()

if __name__ == '__main__':
    main()