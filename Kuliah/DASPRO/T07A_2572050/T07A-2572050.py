#File: T07A-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Ood Even Sequence
#Kamus Data
#n : var. user memasukan input angka (int)
#bukanGanjil(n) : def untuk genap (int)
#bukanGenap(n): def untuk ganjil (int)
# i : deret untuk genap (int)
# j : deret untuk ganjil (int)

def main () :
    def bukanGanjil(n):
        for i in range(2, 2*n+1, 2):
            print(i, end=" ")
    def bukanGenap(n):
        for j in range(1, 2*n, 2):
            print(j, end=" ")
    n = int(input())
    if n % 2 == 0:
        bukanGanjil(n)
    else:
        bukanGenap(n)
if __name__ == '__main__':
    main ()

