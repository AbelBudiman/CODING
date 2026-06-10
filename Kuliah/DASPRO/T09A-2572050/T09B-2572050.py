#File: T09B-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Uniqe Char
#Kamus Data
# kata1 : var. input kata dari user (str)
# kata2 : var. input kata dari user (str)
# gabung : var. hasil penggabungan kata1 dan kata2 (str)
# hasil : var. string hasil akhir tanpa kata yang sama (str)
# ada : var. penanda apakah kata sudah ada pada hasil (bool)

def main():
    kata1 = input("Kata 1: ")
    kata2 = input("Kata 2: ")

    gabung = kata1 + kata2
    hasil = ""

    for i in gabung:
        if i != ".":
            ada = False
            for j in hasil:
                if i == j:
                    ada = True
            if ada == False:
                hasil += i
    print(hasil)
if __name__ == '__main__':
    main()