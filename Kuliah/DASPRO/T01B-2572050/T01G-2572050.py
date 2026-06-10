#File: T01G-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Mengubah menit menjadi jam dan sisa menitnya
#Kamus Data
#karyawan: var. menerima input user berupa nama karyawan (str)
#jamKerja: var. menerima input user berupa jumlah jam kerja (int)
#upah: var. menerima input user berupa upah per jam (int)
#total: var. konversi jam kerja dan juga upah menjadi total gaji (int)


def main ():
    #user melakukan input nama karyawan
    karyawan = str(input("Masukan Nama Karyawan : "))
    #user melakukan input jumlah jam kerja
    jamKerja = int(input("Masukan Jumlah Jam Kerja : "))
    #user melakukan input untuk upah per jam
    upah = int(input("Masukan Upah per Jam : "))
    #konversi total gaji
    total = jamKerja*upah
    #output yang dihasilkan
    print ("Total gaji ", karyawan, ": ", total)

if __name__ == '__main__':
    main ()