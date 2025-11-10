number = int(input("Adj meg egy számot: "))

fakt = 1
n = number

while n > 1:
    fakt *= n
    n -= 1

print(f"A {number} faktoriálisa: {fakt}")