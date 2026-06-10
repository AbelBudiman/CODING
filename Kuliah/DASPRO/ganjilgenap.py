bil = int(input("Masukan Bilangan : "))
if (bil == 0):
    print("nol")
elif (bil > 0 and bil%2 == 0) :
    print("genap positif")
elif (bil > 0 and bil%1 == 0) :
    print("ganjil positif")
elif (bil < 0 and bil%2 == 0) :
    print("genap negatif")
elif (bil < 0 and bil%1 == 0) :
    print("ganjil negatif")