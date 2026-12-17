#Zadanie 5.1.
def generator_liczb():
    liczba = 1
    while True:
        yield liczba
        liczba += 2

