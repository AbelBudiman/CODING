def Fact(n):
    hasil = 1
    for i in range (1, n+ 1):
        hasil *= i
    return hasil

def apa(n,a):
    return Fact(n)//(Fact(a)*(Fact(n-a)))

def main():
    yes = int(input("N: "))
    no = int(input("A: "))
    print (apa(yes,no))

if __name__ == '__main__':
    main ()
