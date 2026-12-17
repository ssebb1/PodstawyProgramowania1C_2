#Zadanie 6.1.
def jakas_funkcja(arg1, *arg2, **arg3):
    print(arg1, arg2, arg3)

jakas_funkcja(45, 67, 70, 74, 90, 99, imie = 'Janusz', nazwisko = 'Nowak', wiek = 56)