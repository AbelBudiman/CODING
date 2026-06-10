def hasilbilangan(hasil):
    print("Bilangan tersebut adalah", hasil)

def genap(bil):
    if bil % 2 == 0:
        print("True")
    else:
        print("False")

def main():
    bil = int(input("Bilangan: "))
    genap(bil)

if __name__ == '__main__':
    main()