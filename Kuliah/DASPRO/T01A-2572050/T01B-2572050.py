#File: T01B-2572050.py
#Penulis: 2572050 - Abel Budiman Hardi Kustandi
#Konversi suhu Celcius menjadi Fahrenheit
#Kamus Data
#celcius: var. menerima input user berupa suhu celcius(int)
#fahrenheit : var. berupa hasil konversi ke fahrenheit (int)

def main():
    #input suhu oleh user
    celcius = int(input("Masukan suhu dalam celcius : "))
    #var fahrenheit
    fahrenheit = 9/5
    #output dari konversi
    print("Suhu Celcius : ",celcius)
    print("Suhu Fahrenheit : ",celcius*fahrenheit+32)

if __name__ == '__main__':
    main ()