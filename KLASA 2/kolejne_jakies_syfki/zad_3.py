#Zadanie 3.1.
liczba3 = 5
liczba4 = 5

print(liczba3 == liczba4)
print(liczba3 is liczba4)

'''krotka3 = (3, 4, 5)
krotka4 = (3, 4, 5)
print(krotka3 is krotka4)'''

#Obiekty niemutowalne o takiej samej zawartości sąidentyczne (is) oraz równe (==)

#Zadanie 3.4.
lista2 = [3, 9, 4, 6]
lista3 = [3, 9, 4, 6]

krotka3 = (4, 9, 1, 8)
krotka4 = (4, 9, 1, 8)

zbior1 = {4, 1, 2, 0, 11}
zbior2 = {4, 1, 2, 0, 11}


#Zadanie 3.5.
lista4 = [5, 9, 11, 4, 9]
lista5 = lista4 #kopiowanie całęgo obiektu razem z id

'''lista4[3] = 10
print(lista4)
print(lista5)

print(lista4 == lista5)
print(lista4 is lista5)'''

lista5 = lista4.copy()
print(lista4 == lista5)
print(lista4 is lista5)

lista6 = [[1, 2, 3], [4, 5, 6]]
lista7 = deepcopy(lista6)
lista7.append([7, 8, 9])
print(lista6)
print(lista7)

lista7[0][1] = 5
print(lista6)
print(lista7)
