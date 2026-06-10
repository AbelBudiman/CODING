#File: T07B-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Balok
#Kamus Data
#panjang : input oleh user berupa panjang balok (int)
#lebar : input oleh user berupa lebar balok (int)
#tinggi : input oleh user berupa tinggi balok (int)
#volume : hasil hitungan untuk volume balok (int)
#luas : hasil hitungan untuk luas permukaan balok (int)


def main () :
    def hitungVolumeBalok(p, l, t):
        volume = p*l*t
        print("Volume Balok:", volume)
    def hitungLuasPermukaanBalok(p, l, t):
        luas = 2 * (p*l+p*t+l*t)
        print("Luas Permukaan Balok:", luas)

    panjang = int(input("Masukkan panjang: "))
    lebar = int(input("Masukkan lebar: "))
    tinggi = int(input("Masukkan tinggi: "))

    hitungVolumeBalok(panjang, lebar, tinggi)
    hitungLuasPermukaanBalok(panjang, lebar, tinggi)
if __name__ == '__main__':
    main ()

