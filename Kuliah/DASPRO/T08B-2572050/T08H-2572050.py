#File: T08H-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Mean Olympic 
#Kamus Data
#a : var. input oleh user (int)
#b : var. input oleh user (int)
#c : var. input oleh user (int)
#d : var. input oleh user (int)
#terbesar : var. hasil hitung angka terbesar (int)
#terkecil : var. hasil hitung angka terkecil (int)
#jumlah : var. hasil penambahan var. a,b,c,d (int)

def max(a, b):
    if a > b:
        return a
    else:
     return b

def min(a, b):
    if a < b:
        return a
    else:
        return b

def MO(a, b, c, d):
    terbesar = max(max(a, b), max(c, d))
    terkecil = min(min(a, b), min(c, d))
    jumlah = a+b+c+d
    return (jumlah-terbesar-terkecil)//2

def main():
    a = int(input("Bil1 : "))
    b = int(input("Bil2 : "))
    c = int(input("Bil3 : "))
    d = int(input("Bil4 : "))
    
    print("Mean Olympic adalah", MO(a, b, c, d))

if __name__ == "__main__":
    main()