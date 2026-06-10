def main ():
    TnamaHari = [None]*7
    TnamaHari[0] = "Senin"
    TnamaHari[1] = "Selasa"
    TnamaHari[2] = "Rabu"
    TnamaHari[3] = "Kamis"
    TnamaHari[4] = "Jumat"
    TnamaHari[5] = "Sabtu"
    TnamaHari[6] = "Minggu"
    HariKe = int(input("Input hari ke [1..7]: "))
    print ("Hari ke",HariKe, "adalah", end=" ")
    print(TnamaHari[HariKe-1])

if __name__ == '__main__':
    main()