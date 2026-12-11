class Hund:

    # Dette er en "klasse-variabel" - den tilhører klassen, og finnes bare 1 felles for alle hunder!
    id = 1

    def __init__(self, navn, hunderase = "Labrador") -> None:
        self.navn = navn
        self.hunderase = hunderase
        # Her får alle hunder sin egen id! 
        self.id = Hund.id
        # Og øker klassevariabelen slik at neste hund får en høyere id
        Hund.id += 1

    def siBjeff(self):
        print(f"{self.navn} ({self.hunderase}) sier Bjeff!")

bjarne = Hund(navn="Bjarne")
ludvik = Hund("Ludvik", hunderase="Puddel")

bjarne.siBjeff()
ludvik.siBjeff()
# Hver hund har sin id:
print(bjarne.id)
print(ludvik.id)
# Og klassen hund har en id:
print(Hund.id)
