#Zadanie 1.1.
liczba = 127
print(type(liczba))
print(dir(liczba))

#Zadanie 1.2.
napis = 'informatyka'
print(type(napis))
print(dir(napis))

#Zadanie 1.3.
def suma_cyfr(liczba):
    liczba2 = str(liczba)
    suma = 0
    for i in liczba2:
        i = int(i)
        suma += i
    return(suma)

print(type(suma_cyfr))
print(dir(suma_cyfr))
print(suma_cyfr(40003))