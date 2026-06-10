#======================
# File : no4_2572050.py
# Penulis : 2572050 - Abel Budiman Hardi Kustandi
# Program Kuis4 - Gaji karyawan
# Kamus Data 
# nik : var. input oleh user untuk NIK (int)
# mk : var. input oleh user untuk Masa Kerja (int)
# gaji : var. input oleh user untuk Gaji Bulanan (int)
# total_bonus : var. untuk menghitung total dari semua bonus yang diberikan (int) 
# jumlah_karyawan : var. jumlah karyawan yang di input (int)
# jumlah_dapat_bonus : var. jumlah karyawan yang mendapat bonus
# total_mk : var. jumlah total masa kerja (int)
# mk_terlama : var. masa kerja terlama (int)
# rata_mk : var. perhitungan rata-rata masa kerja (int)
# persen : var. menghitung persen karyawan yang mendapat bonus (int)

def main ():
    total_bonus = 0
    jumlah_karyawan = 0
    jumlah_dapat_bonus = 0
    total_mk = 0
    mk_terlama = 0
    nik = int(input("NIK: "))
    while(nik != 9999):
        mk = int(input("Masa Kerja: "))
        gaji = int(input("Gaji per bulan: "))

        if mk < 5:
            bonus = 0
        elif mk < 10:
            bonus = 0.5 * gaji
        elif mk < 20:
            bonus = 1 * gaji
        else:
            bonus = 1.5 * gaji
        print("Bonus: ",bonus)

        total_bonus += bonus
        jumlah_karyawan += 1
        total_mk += mk

        if bonus > 0:
            jumlah_dapat_bonus += 1

        if mk > mk_terlama:
            mk_terlama = mk

        nik = int(input("NIK: "))

    if jumlah_karyawan > 0:
        rata_mk = total_mk / jumlah_karyawan
        persen = (jumlah_dapat_bonus / jumlah_karyawan) * 100
    else:
        rata_mk = 0
        persen = 0 

    print("Total Bonus : Rp.",total_bonus)
    print("Karyawan dapat bonus :" ,jumlah_dapat_bonus, "orang","(" ,persen, "% )")
    print("Rata-rata Masa Kerja :", rata_mk, "tahun")
    print("Masa Kerja terlama :", mk_terlama, "tahun")

if __name__ == '__main__':
    main()