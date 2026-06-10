#File: T08F-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Date Function
#Kamus Data
#tgl1 : var. input oleh user (int)
#bln1 : var. input oleh user (int)
#thn1 : var. input oleh user (int)
#tgl2 : var. input oleh user (int)
#bln2 : var. input oleh user (int)
#thn2 : var. input oleh user (int)
#tg1 : parameter untuk tgl1 (int)
#bl1 : parameter unutk bln1 (int)
#th1 : parameter untuk thn1 (int)
#tg2 : parameter untuk tgl2 (int)
#bl2 : parameter unutk bln2 (int)
#th2 : parameter untuk thn2 (int)
#n : parameter untuk bulan (int)

def before(tg1, bl1, th1, tg2, bl2, th2):
    if th1 < th2:
        return True
    elif th1 == th2:
        if bl1 < bl2:
            return True
        elif bl1 == bl2:
            return tg1 < tg2
    return False

def nama_bulan(n):
    if n == 1: return "Januari"
    elif n == 2: return "Februari"
    elif n == 3: return "Maret"
    elif n == 4: return "April"
    elif n == 5: return "Mei"
    elif n == 6: return "Juni"
    elif n == 7: return "Juli"
    elif n == 8: return "Agustus"
    elif n == 9: return "September"
    elif n == 10: return "Oktober"
    elif n == 11: return "November"
    elif n == 12: return "Desember"

def main():
    tgl1 = int(input())
    bln1 = int(input())
    thn1 = int(input())
    tgl2 = int(input())
    bln2 = int(input())
    thn2 = int(input())
    
    if before(tgl1, bln1, thn1, tgl2, bln2, thn2):
        print("Tanggal", tgl1, nama_bulan(bln1), thn1, "sebelum" ,tgl2, nama_bulan(bln2),thn2)
    else:
        print("Tanggal", tgl2, nama_bulan(bln2), thn2, "sebelum" ,tgl1, nama_bulan(bln1),thn1)

if __name__ == "__main__":
    main()