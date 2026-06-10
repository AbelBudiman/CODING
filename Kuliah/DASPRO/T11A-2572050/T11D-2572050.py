# File: T11D-2572050.py
# Penulis: 2572050 - Abel Budiman Hardi Kustandi
# Program Mengolah Data
# Kamus Data
# N : var. input jumlah mahasiswa (int)
# nama : array string (str)
# ipk : list. array float (float)
# rata : var. menghitung rata-rata ipk (float)
# i : var. counter (int)
#idxMax : var. menghitung index maksimal (int)
#idxMin : var. menghitung index minimal (int)

def cetakArray(nama, ipk, n):
    print("Nama IPK")
    for i in range(n):
        print(nama[i], ipk[i]) 

def rataRata(ipk, n):
    total = 0

    for i in range(n):
        total = total + ipk[i]
    return total / n

def nilaiMaksimum(ipk, n):
    idx = 0

    for i in range(n):
        if ipk[i] > ipk[idx]:
            idx = i
    return idx

def nilaiMinimum(ipk, n):
    idx = 0

    for i in range(n):
        if ipk[i] < ipk[idx]:
            idx = i
    return idx

def main():
    N = int(input(""))
    nama = [""] * N
    ipk = [0] * N

    for i in range(N):
        nama[i] = input()
    for i in range(N):
        ipk[i] = float(input(""))

    cetakArray(nama, ipk, N)
    rata = rataRata(ipk, N)
    idxMax = nilaiMaksimum(ipk, N)
    idxMin = nilaiMinimum(ipk, N)

    print(f"IPK rata-rata : {rata:.3}")
    print("IPK Terendah :", nama[idxMin], "-", ipk[idxMin])
    print("IPK Tertinggi :", nama[idxMax], "-", ipk[idxMax])

if __name__ == '__main__':
    main()