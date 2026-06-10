# File: T11C-2572050.py
# Penulis: 2572050 - Abel Budiman Hardi Kustandi
# Array of Kata
# Kamus Data
# kalimat : var. input oleh user (str)
# kata : array string (str)
# hasil : var. string sementara (str)
# i : var. counter (int)
# idx : var. indeks kata terpanjang (int)
# jumlah : var. jumlah kata (int)

def panjang(teks):
    hitung = 0

    for a in teks:
        hitung = hitung + 1
    return hitung

def pisahKata(kalimat):
    kata = [""] * 100
    hasil = ""
    idx = 0

    for huruf in kalimat:
        if huruf != ' ' and huruf != '.':
            hasil = hasil + huruf
        else:
            kata[idx] = hasil
            idx = idx + 1
            hasil = ""
    return kata, idx

def terpanjang(arrKata, n):
    idx = 0
    for i in range(n):
        if panjang(arrKata[i]) > panjang(arrKata[idx]):
            idx = i
    return idx

def main():
    kalimat = input("Masukkan kalimat : ")
    kata, jumlah = pisahKata(kalimat)
    print("Kata dalam kalimat:")

    for i in range(jumlah):
        print(kata[i])
    idx = terpanjang(kata, jumlah)
    print("Kata terpanjang :", kata[idx], "-", panjang(kata[idx]), "huruf")

if __name__ == '__main__':
    main()