def main ():
    N = 3
    A = [[None]*N for i in range (N)]
    for i in range (0,N,1):
         for j in range (0,N,1):
            print ("A[",i,",",j,"]:", end = " ")
            A[i][j] = int(input("Nilai :" ))
    for i in range (0,N,1):
        for j in range (0,N,1):
            if (i != j):
              A[i][j] = A[j][i]
    for j in range (0,N,1):
            for i in range (0,N,1):
                print(A[i][j],end=" ")
            print()
if __name__ == '__main__':
    main()