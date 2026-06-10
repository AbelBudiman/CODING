def gajipokok(gol):
    if gol == 1:
        print("Gaji Pokok 2000000")
    elif gol == 2:
        print("Gaji Pokok 1500000")
    elif gol == 3:
        print("Gaji Pokok 1000000")
    else:
        print("Gaji Pokok 700000")

def main():
    gol = int(input("Golongan: "))
    gajipokok(gol)

if __name__ == '__main__':
    main()