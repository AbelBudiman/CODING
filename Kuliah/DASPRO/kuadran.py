def main():
    x = int(input("X : "))
    y = int(input("y : "))

    print ("koordinat X : ",x,"Y : ",y)
    if (x > 0) and (y > 0):
        print ("Kuadran 1")
    elif (x < 0) and (y > 0):
        print ("Kuadran 2")
    elif (x < 0) and (y < 0):
        print ("Kuadran 3")
    elif (x > 0) and (y < 0):
        print ("Kuadran 4")
    else :
        print("nol")
if __name__ == '__main__':
    main()