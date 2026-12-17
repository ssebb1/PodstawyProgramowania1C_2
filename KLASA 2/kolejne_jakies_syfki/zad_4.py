#Zadanie 4.1.
def pole_prosyokata(a, b):
    return a * b

funkcja = pole_prosyokata #funkcja i pole_prostokata to ten sam obiekt
print(pole_prosyokata(2, 3))
print(funkcja(2, 3))

#Zadanie 4.2.
def dodaj_wektory(u, v):
    return [u[0] + v[0], u[1] + v[1]]

def odejmij_wektory(u, v):
    return [u[0] - v[0], u[1] - v[1]]

def pomnoz_wektory(u, v):
    return [u[0] * v[0]+ u[1] * v[1]]

def operacja(dzialanie, u, v):
    return dzialanie(u, v)

print(operacja(dodaj_wektory, [1, 5], [8, 9]))