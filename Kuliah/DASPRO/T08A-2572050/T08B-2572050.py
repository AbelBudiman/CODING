#File: T08B-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Integer Jumlah or Selisih
#Kamus Data
#a : var. input oleh user (int)
#b : var. input oleh user (int)
#a1 : parameter fungsi a (int)
#b1 : parameter fungsi b (int)

def hitung(a1, b1):
    if (a1 % 2 == 0 and b1 % 2 == 0) or (a1 % 2 != 0 and b1 % 2 != 0):
        if a1 > b1:
            return a1 - b1
        else:
            return b1 - a1
    else:
        return a1 + b1

def main():
    a = int(input("A: "))
    b = int(input("B: "))
    hasil = hitung(a, b)
    print(hasil)

if __name__ == "__main__":
    main()