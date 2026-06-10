#File: T08C-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Boolean CekData
#Kamus Data
#a : var. input oleh user (int)
#b : var. input oleh user (int)
#c : var. input oleh user (int)
#a1 : parameter fungsi a (int)
#b1 : parameter fungsi b (int)
#c1 : parameter fungsi c (int)

def hitung(a1, b1, c1):
    return a1 > b1 and a1 > c1

def main():
    a = int(input("A: "))
    b = int(input("B: "))
    c = int(input("C: "))
    
    if hitung(a, b, c):
        print(a, "terbesar di antara", b, "dan", c)
    else:
        print(a, "bukan terbesar di antara", b, "dan", c)

if __name__ == "__main__":
    main()