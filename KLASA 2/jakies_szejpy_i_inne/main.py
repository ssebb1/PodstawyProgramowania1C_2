from czlowiek import Czlowiek

class Nauczyciel(Czlowiek):
    def __init__(self, imie, nazwisko, wiek, stopien_awansu, staz_pracy, egzaminator_cke, przedmioty):
        super().__init__(imie, nazwisko, wiek)
        self.stopien_awansu = stopien_awansu
        self.staz_pracy = staz_pracy
        self.egzaminator_cke = egzaminator_cke
        self.przedmioty = []
    def przedstaw_sie(self):
        super().przedstaw_sie()
        print(f'awans: {self.stopien_awansu}, staz: {self.staz_pracy}, cke: {self.egzaminator_cke}, przedmioty: {self.przedmioty}')
    def __eq__(self, other):
        if vars(self) == vars(other):
            return True
        else:
            return False    




n1 = Nauczyciel('Bogusław', 'Cipogniot', 54, 'mianowany', 8, False, ['mateamtyka', 'fizyka', 'informatyka'])
n1.przedstaw_sie()
n1.starzej_sie(2)
n1.przedstaw_sie()
print(type(n1))

n2 = Nauczyciel('Bogusław', 'Cipogniot', 54, 'mianowany', 8, False, ['mateamtyka', 'fizyka', 'informatyka'])
n3 = Nauczyciel('Bogusław', 'Cipogniot', 54, 'mianowany', 8, False, ['mateamtyka', 'fizyka', 'informatyka'])

#Czy są identyczne:
print(n2 is n3)

#Czy są równe:
print(n2 == n3)
