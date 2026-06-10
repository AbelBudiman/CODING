# File: T11B-2572050.py
# Penulis: 2572050 - Abel Budiman Hardi Kustandi
# Anagram
# Kamus Data
# N : var. input jumlah pasangan (int)
# i : var, counter (int)
# j : var. ounter (int)
# hitung : var. menghitung panjang text (int)
# pjg1 : var. panjang string (int)
# pjg2 : var. panjang string (int)

def panjang(teks):
    hitung = 0
    for x in teks:
        hitung = hitung + 1
    return hitung

def checkAnagram(str1, str2):
    pjg1 = panjang(str1)
    pjg2 = panjang(str2)

    if pjg1 != pjg2:
        return False

    for i in range(pjg1):
        jumlah1 = 0
        jumlah2 = 0
        for j in range(pjg1):
            if str1[i] == str1[j]:
                jumlah1 = jumlah1 + 1
            if str1[i] == str2[j]:
                jumlah2 = jumlah2 + 1
        if jumlah1 != jumlah2:
            return False
    return True

def main():
    N = int(input(""))

    for i in range(N):
        data = input()
        str1 = ""
        str2 = ""
        ketemuSpasi = False
        for x in data:
            if x == ' ':
                ketemuSpasi = True
            elif ketemuSpasi == False:
                str1 = str1 + x
            else:
                str2 = str2 + x

        if checkAnagram(str1, str2) == True:
            print("Anagram :", str1, str2)
        else:
            print("Bukan anagram :", str1, str2)

if __name__ == '__main__':
    main()