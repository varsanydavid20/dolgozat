nev = input("Add meg a neved: ")
jelszo = input("Add meg a jelszavad: ")

if nev == "admin" and jelszo == "titkos":
    print("Sikeres bejelentkezés!")
elif nev == "admin" and jelszo != "titkos":
    print("Hibás jelszó!")
elif nev != "admin":
    print("Ismeretlen felhasználó!")
else:
    print("Helytelen adatok!")