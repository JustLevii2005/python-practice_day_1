import time
import datetime

print("Üdvözöllek a Python világában!")
time.sleep(1)

name = input("Add meg a neved: ")

age = int(input("Hány éves vagy? "))

birth_year = datetime.datetime.now().year - age

time.sleep(1)
print()

print(f"Szia {name}, {age} éves vagy, tehát valószínűleg {birth_year}-ben születtél.")
time.sleep(1)
print("Köszönöm, hogy kipróbáltad a programot!")
