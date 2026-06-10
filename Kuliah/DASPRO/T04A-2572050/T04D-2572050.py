#File: T04D-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Toko Tiga Bersaudara
#Kamus Data
#harga A : untuk patokan harga A (int)
#harga B : untuk patokan harga B (int)
#harga C : untuk patokan harga C (int)
#totalA : untuk pertambahan total A (int)
#totalB : untuk pertambahan total B (int)
#totalC : untuk pertambahan total C (int)
#jumlahpembeli : var. input oleh user (int)
#pilihan : var. input oleh user (int)
#jumlah : var. input oleh user (int)
#total : var. untuk ditambahkan ke total A B atau C (int)
#totalSemua: var. total smua pertambahan dari total A B dan C (int)

def main () :
    hargaA = 5000
    hargaB = 7500
    hargaC = 10000

    totalA = 0
    totalB = 0
    totalC = 0

    print("="*50)
    print("TOKO TIGA BERSAUDARA")
    print("="*50)

    jumlahpembeli = int(input("Masukkan jumlah pembeli hari ini: "))

    for i in range(1, jumlahpembeli+1):
        print("--- PEMBELI KE-",i, "---")
        print("1. Barang A")
        print("2. Barang B")
        print("3. Barang C")

        pilihan = int(input("Masukkan pilihan (1/2/3): "))
        jumlah = int(input("Masukkan jumlah barang: "))

        if pilihan == 1:
            total = jumlah * hargaA
            totalA += total
            print("Membeli " ,jumlah," Barang A = Rp",total)
        elif pilihan == 2:
            total = jumlah * hargaB
            totalB += total
            print("Membeli ",jumlah, "Barang B = Rp" ,total,)
        elif pilihan == 3:
            total = jumlah * hargaC
            totalC += total
            print("Membeli ",jumlah, "Barang C = Rp" ,total,)

    totalSemua = totalA + totalB + totalC

    print("="*50)
    print("REKAP TOTAL PENJUALAN")
    print("="*50)
    print("Total Penjualan Barang A : Rp", totalA)
    print("Total Penjualan Barang B : Rp", totalB)
    print("Total Penjualan Barang C : Rp", totalC)
    print("-"*50)
    print("TOTAL KESELURUHAN        : Rp", totalSemua)
    print("="*50)
    print("Jumlah Pembeli:", jumlahpembeli, "orang")
    print("="*50)

if __name__ == '__main__':
    main ()

