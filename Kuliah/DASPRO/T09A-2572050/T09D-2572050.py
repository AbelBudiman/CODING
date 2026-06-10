#File: T09D-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Shifting Array Elements
#Kamus Data
# arr : var. array untuk menyimpan input user (list)
# arah : var. input arah pergeseran oleh user(str)
# awal : var. penyimpanan sementara awal array (str)
# akhir : var. penyimpanan sementara akhir array (str)

def main():
    arry = [""] * 10

    print("Masukkan 10 bilangan:")

    for i in range(10):
        arry[i] = input(f"Elemen ke-{i}: ")

    print("Sebelum digeser:", arry)

    arah = input("Geser ke ('left' atau 'right'): ")

    if arah == "left":
        awal = arry[0]

        for i in range(9):
            arry[i] = arry[i + 1]

        arry[9] = awal

    elif arah == "right":
        akhir = arry[9]

        for i in range(9, 0, -1):
            arry[i] = arry[i - 1]

        arry[0] = akhir

    print("Sesudah digeser:", arry)
if __name__ == '__main__':
    main()