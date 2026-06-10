def main ():
    N = 10
    A = [None]*N
   

    for i in range (0, N, 1):
        A[i]= int(input("N: "))
    
    print("isi array : ", A)

    for i in range (0,N,1):
        print(A[i])
    
    jumlah = 0
    for i in range (0,N,1):
        jumlah += A[i]
    print("Jumlah = ", jumlah)

    nilaiMax = A[0]
    indexMax = 0

    for i in range (1,N,1):
        if(A[i] > nilaiMax):
            nilaiMax = A[i]
            indexMax = i
    print ("Bilangan terbesar adalah", nilaiMax,"pada index",indexMax)    

if __name__ == '__main__':
    main()