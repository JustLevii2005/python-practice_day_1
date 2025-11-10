import time

def program():
    print("Üdv a programban!")

    time.sleep(0.5)

    name = input("Mi a neved?\n")
    print(f"Szia {name}!")

    age = int(input("Hány éves vagy?\n"))

    if age < 18:
        print("Fiatal vagy!")
    else:
        print("Idős vagy!")

    time.sleep(0.5)

    print("\nMost elszámolok 1-től 10-ig:")
    for i in range(1, 11):
        print(i, end=" ")
        time.sleep(0.2)

    time.sleep(0.5)
    print("")
def mini():
    while True:
        program()

        while True:
            answer = input("\nSzeretnéd újra indítani a programot? (i/n)\n")

            if answer.lower() == "i":
                print("Újraindítás..\n")
                time.sleep(0.2)
                break
            elif answer.lower() == "n":
                print("\nKöszönöm, hogy kipróbáltad a programot!")
                print("Kilépés..")
                return
            else:
                print("Csak i/n válasz adható!")
                time.sleep(0.5)
mini()