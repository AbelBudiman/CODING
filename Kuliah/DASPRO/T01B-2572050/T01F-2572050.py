#File: T01F-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Mengubah menit menjadi jam dan sisa menitnya
#Kamus Data
#menit: var. menerima input user berupa banyak menit (int)
#jam: var. konversi menit menjadi jam (int)
#sisaMenit: var. konversi menit menjadi sisa menit (int)


def main ():
    #user memasukan input berupa menit
    menit = int(input("Masukan Menit : "))
    #konversi menit menjadi jam
    jam = menit//60
    #konversi sisa menit
    sisaMenit = menit%60
    #output yang dihasilkan
    print(jam, "jam", sisaMenit, "menit")
if __name__ == '__main__':
    main ()