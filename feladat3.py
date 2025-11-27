szam = int(input("Add meg a számot: "))

if szam % 2 == 0:
    print(f"A {szam} páros szám.")
else:
    print(f"A {szam} páratlan, kétszerese: {szam * 2}.")
    