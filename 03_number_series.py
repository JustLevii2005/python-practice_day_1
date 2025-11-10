import time
print("Üdv a programban!")

time.sleep(0.5)

start = int(input("Mennyitől számoljak?\n"))
end = int(input("Meddig számoljak?\n"))
jump = int(input("Hanyasával számoljak?\n"))

for i in range(start, end, jump):
    print(i)
    time.sleep(0.2)

time.sleep(0.5)
print("\nKöszönöm, hogy kipróbáltad a programot!")