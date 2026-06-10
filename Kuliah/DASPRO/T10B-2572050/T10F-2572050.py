#File: T10F-2572050.py
#Penulis: 2572050 - abel budiman Hardi Kustandi
#Identik & Mirror
#Kamus Data
#n : input oleh user (int)
#a : var. array (int)
#b : var. array (int)
#c : var. array (int)
#i : var. counter (int)
#identik : var. status identik 
#mirror : var. status mirror

def main():
    n = int(input(""))
    a = [0] * n
    b = [0] * n
    c = [0] * n

    for i in range(n):
        a[i] = int(input(""))
    for i in range(n):
        b[i] = int(input(""))
    for i in range(n):
        c[i] = int(input(""))

    identik = True
    for i in range(n):
        if a[i] != b[i] or b[i] != c[i]:
            identik = False

    mirror = True
    for i in range(n):
        if a[i] != b[n-1-i] or a[i] != c[n-1-i]:
            mirror = False

    if identik == True:
        print("IDENTIK")
    elif mirror == True:
        print("MIRROR")
    else:
        print("TIDAK IDENTIK Dan TIDAK MIRROR")

if __name__ == '__main__':
    main()