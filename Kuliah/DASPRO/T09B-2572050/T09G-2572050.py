#File: T09G-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Palindrome
#Kamus Data
# kata : var. input oleh user (str)
# panjang : var. panjang kata (int)
# kiri : var. indeks awal pengecekan palindrome (int)
# kanan : var. indeks akhir pengecekan palindrome (int)
# palindrome : var. penanda apakah kata palindrome (bool)

def main():
    palindrome = False
    while palindrome == False:
        kata = input()
        panjang = 0

        for i in kata:
            panjang += 1

        kiri = 0
        kanan = panjang - 1

        palindrome = True
        while kiri < kanan:
            if kata[kiri] != kata[kanan]:
                palindrome = False

            kiri += 1
            kanan -= 1
        if palindrome == True:
            print("Kata palindrom ditemukan!")
        else:
            print("Bukan palindrom..")

if __name__ == '__main__':
    main()