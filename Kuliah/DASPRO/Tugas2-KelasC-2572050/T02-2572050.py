#File: T02-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Membaca nama seorang anak, dan usianya pada tahun ini.
#Kamus Data
#namaBarang : var. menerima input user berupa angka (int)
#tglKadaluarsa : var. menerima input user berupa tanggal kadaluarsa (int)
#blnKadaluarsa : var. menerima input user berupa bulan kadaluarsa (int)
#thnKadaluarsa : var. menerima input user berupa tahun kadaluarsa (int)
#tglSekarang : var. menerima input user berupa tanggal sekarang (int)
#blnSekarang : var. menerima input user berupa bulan sekarang (int)
#thnSekarang : var. menerima input user berupa tahun sekarang (int)

def main():
    #input oleh user
    namaBarang = str(input("Nama Barang : "))
    tglKadaluarsa = int(input("Tanggal : "))
    blnKadaluarsa = int(input("Bulan : "))
    thnKadaluarsa = int(input("Tahun : "))
    print("---------------------------------")
    print("Tanggal Hari Ini : ")
    tglSekarang = int(input("Tanggal : "))
    blnSekarang = int(input("Bulan : "))
    thnSekarang = int(input("Tahun : "))
    print("---------------------------------")
    #condition
    if (thnSekarang > thnKadaluarsa) or (thnSekarang == thnKadaluarsa and blnSekarang > blnKadaluarsa) or (thnSekarang == thnKadaluarsa and blnSekarang == blnKadaluarsa and tglSekarang > tglKadaluarsa):
        #output
        print(namaBarang, "sudah KADALUWARSA, tidak boleh dimakan!")
    else:
        print(namaBarang, "masih aman untuk dikonsumsi sampai dengan",tglSekarang,"/",blnSekarang,"/",thnSekarang)

if __name__ == '__main__':
    main()