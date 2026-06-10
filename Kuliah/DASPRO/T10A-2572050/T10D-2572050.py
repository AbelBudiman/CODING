#File: T10D-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Pencarian Bersama
#Kamus Data
# n, m     : var. input ukuran array (int)
# i, j     : var. pencacah perulangan (int)
# a, b     : var. array bilangan (list)

def sama(x, y):
    if x == y:
        return True
    else:
        return False
    
def main():
    n = int(input(""))
    a = [0] * n
    for i in range(n):
        a[i] = int(input(""))

    m = int(input(""))
    b = [0] * m
    for i in range(m):
        b[i] = int(input(""))
    print("Elemen yang ada dikeduanya:", end=" ")

    for i in range(n):
        ditemukan = False
        for j in range(m):
            if sama(a[i], b[j]) == True:
                ditemukan = True
        if ditemukan == True:
            print(a[i], end=" ")

if __name__ == "__main__":
    main()