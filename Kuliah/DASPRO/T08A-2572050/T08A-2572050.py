#File: T08A-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Urutan Huruf
#Kamus Data
#a : var. input oleh user (str)
#b : var. input oleh user (str)
#c : var. input oleh user (str)
#ua : var. parameter fungsi a(str)
#ub : var. parameter fungsi b(str)
#uc : var. parameter fungsi c(str)

def urutan(ua, ub, uc):
    if ua <= ub and ua <= uc:
        return ua
    elif ub <= ua and ub <= uc:
        return ub
    else:
        return uc
def main():
    a = str(input("A: "))
    b = str(input("B: "))
    c = str(input("C: "))
    
    hasil = urutan(a, b, c)
    print(hasil, "huruf pada urutan pertama")

if __name__ == "__main__":
    main()