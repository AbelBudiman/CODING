#File: T08G-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Kombinasi
#Kamus Data
# a : var. input oleh user (int)
# b : var. input oleh user (int)
# i : var. untuk huruf di awal (int)
# j : var. unntuk huruf di akhir (int)
# hasil : var. hasil output (int) 

def kombinasi(a, b):
    hasil = ""
    i = a
    while i < b:
        j = i + 1
        while j <= b:
            hasil += "(" + str(i) + "," + str(j) + ") "
            j += 1
        i += 1
    return hasil

def main():
    a = int(input("a: "))
    b = int(input("b: "))
    print(kombinasi(a, b))

if __name__ == "__main__":
    main()