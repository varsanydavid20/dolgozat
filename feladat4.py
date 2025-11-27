import random

szam1 = random.randint(1, 6)
szam2 = random.randint(1, 6)

szam3 = szam1 + szam2

if szam3 > 9:
    print("Nagy dobás!")
elif 6 <= szam3 <= 9:
    print("Közepes dobás!")
else:
    print("Kicsi dobás!")