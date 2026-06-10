def deklarasiMatrix(N, M):
    MM = [[0] * M for i in range(N)]
    return MM

def main():
    N = 3
    M = 4
    MM = deklarasiMatrix(N,M)

    for i in range (0,N,1):
        for j in range (0,M,1):
            print ("MM[",i,",",j,"]:", end=" ")
            MM[i][j] = int(input("Nilai: "))

    for i in range (0,N,1):
        totB = 0
        for j in range (0,M,1):
            totB = totB + MM[i][j]
        print("Total Baris ", i, ":", totB)

    for j in range (0,M,1):
        totK = 0
        for i in range (0,N,1):
            totK = totK + MM[i][j]
        print("Total Kolom ", j, ":", totK)
    
if __name__ == '__main__':
    main()