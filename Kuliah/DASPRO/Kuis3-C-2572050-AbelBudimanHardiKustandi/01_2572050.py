# Program dgn Function
## Definisi Fungsi FX
# kamus lokal
#x,y : parameter fungsi FX (interger)
#s : var. hitung (interger)
def Fx (x,y):
    s = 2 * x
    while (x > y):
        x = x -2
        s = s + y
    return s
## Definisi Fungsi Fy
# kamus lokal
# c : parameter fungsi FX (interger)
# d : var. hitung (interger)
def Fy (c):
    if c <= 10:
        d = c + 3
    else:
        d = c - 3
    return d

## Program utama ##
# kamus data
# p : var. utk input nilai p (interger)
# q : var. utk input nilai q (interger)
def main ():
    p = int(input("Nilai p: ")) 
    q = int(input("Nilai q: ")) 
    print ("Nilai FX: ", Fx(p,q))
    print ("Nilai FX: ", Fx(p+q,q-1))
    print ("Nilai FX(FY): ", Fx(Fy(q-1),p+1))

if __name__ == '__main__':
    main()