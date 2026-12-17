class Pracownik:
    def __init__(self, imie, nazwisko, stanowisko, wynagrodzenie):
        self.imie = imie
        self.nazwisko = nazwisko
        self.stanowisko = stanowisko
        self.wynagrodzenie = wynagrodzenie
    
    def przedstaw_sie(self):
        return f"Jestem pracownikiem, a oto moje dane:\nImię: {self.imie}, Nazwisko: {self.nazwisko}, Stanowisko: {self.stanowisko}, Wynagrodzenie: {self.wynagrodzenie} PLN"

class Rodzic:
    def __init__(self, imie, nazwisko, liczba_dzieci, wiek_najstarszego_dziecka):
        self.imie = imie
        self.nazwisko = nazwisko
        self.liczba_dzieci = liczba_dzieci
        self.wiek_najstarszego_dziecka = wiek_najstarszego_dziecka
    
    def przedstaw_sie(self):
        return f"Jestem rodzicem, a oto moje dane:\nImię: {self.imie}, Nazwisko: {self.nazwisko}, Liczba dzieci: {self.liczba_dzieci}, Wiek najstarszego dziecka: {self.wiek_najstarszego_dziecka} lat"

class Sportowiec:
    def __init__(self, imie, nazwisko, dyscyplina, liczba_wygranych):
        self.imie = imie
        self.nazwisko = nazwisko
        self.dyscyplina = dyscyplina
        self.liczba_wygranych = liczba_wygranych
    
    def przedstaw_sie(self):
        return f"Jestem osobą uprawiającą sport, a oto moje dane:\nImię: {self.imie}, Nazwisko: {self.nazwisko}, Dyscyplina: {self.dyscyplina}, Liczba wygranych zawodów: {self.liczba_wygranych}"
