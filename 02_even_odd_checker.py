# A program addig fut, amíg a felhasználó 0-t nem ír be

while True:
    number =int(input("Adj meg egy számot (vagy 0 a kilépéshez): "))

    if number == 0:
        print("Kilépés a programból.")
        break

    elif number % 2 == 0:
        print("A szám páros.")
    else:
        print("A szám páratlan.")