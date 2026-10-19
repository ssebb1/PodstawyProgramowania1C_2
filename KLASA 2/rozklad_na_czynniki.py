def rozklad(n):
    wynik = []
    d = 2
    while n > 0:
        while n % d == 0:
            n = n // d
            wynik.append(d)
        d += 1
    return wynik

print(rozklad(1001))