def main():
    N = InputN ()
    IsiArray(N)
    print ("Max: ",Max(N))
    TampilArray(N)

if __name__ == '__main__':
    NMAX = 10
    A = NMAX * [None]
    main()

def InputN ():
    N = int(input("Nilai N: "))
    while (N <= 0) or (N > NMAX):
        print('Nilai N harus > 0 dan <= NMAX')
        N = int(input("Nilai N: "))
    return N

def IsiArray (N):
    for i in range (0,N,1):
        A[i] = int(input("Nilai X: "))
    return

def Max(N):
    m = A[0]
    for i in range (1,N,1):
        if A[i]>m:
            m = A[i]
        return m
    
def TampilArray(N):
    for i in range (0,N,1):
        print ('A[',i,'] = ',A[i])
    return