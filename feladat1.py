import math

valasz=input("Mit szeretnél kiszámítani: kör vagy négyzet? ")

if valasz=="kör":
    sugar = float(input("Add meg a kör sugarát: "))
    terulet = math.pi * sugar ** 2
    print(f"A kör területe: {terulet:.2f}")
elif valasz=="négyzet":
    oldal = float(input("Add meg a négyzet oldalhosszát: "))
    terulet = oldal ** 2
    print(f"A négyzet területe: {terulet:.2f}")
else:
    print("Érvénytelen választás. Kérlek, válassz 'kör' vagy 'négyzet' lehetőséget.")