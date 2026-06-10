#File: T10C-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Produk
#Kamus Data
# n                : var. input jumlah produk (int)
# i                : var. pencacah perulangan (int)
# nama_produk      : var. array nama produk (list)
# harga            : var. array harga barang (list)
# jumlah_terjual   : var. array jumlah produk terjual (list)
# pendapatan       : var. hasil pendapatan produk (int)
# total            : var. total seluruh pendapatan (int)

def hitungPendapatan(harga, jumlah):
    hasil = harga * jumlah
    return hasil

def main():
    n = int(input(""))
    namaproduk = [""] * n
    harga = [0] * n
    jumlahterjual = [0] * n

    for i in range(n):
        print("Data ke-", i + 1)
        namaproduk[i] = input("Nama Produk: ")
        harga[i] = int(input("Harga Barang: "))
        jumlahterjual[i] = int(input("Jumlah Terjual: "))
        print("---------------------")
    
    print("Data Barang")
    for i in range(n):
        print(namaproduk[i], "-", harga[i], "-", jumlahterjual[i])
    print("-------------")

    total = 0

    for i in range(n):
        pendapatan = hitungPendapatan(harga[i], jumlahterjual[i])
        print(namaproduk[i], ": Rp", pendapatan)
        total = total + pendapatan
    print("Total : Rp", total)
    print()

if __name__ == "__main__":
    main()