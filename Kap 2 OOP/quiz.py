from quizBank import QuizBank

class Quiz:
    def __init__(self, bank:QuizBank, antall_spørsmål=10):
        self.spørsmål = bank.hent_tilfeldige(antall_spørsmål)
        self.indeks = 0
        self.poeng = 0

    def nesteSpørsmål(self):
        # Returnerer teksten til neste spørsmål, eller None hvis ferdig
        if self.er_ferdig():
            return None
        return self.spørsmål[self.indeks]["spørsmål"]

    def sjekkSvar(self, svar):
        # Sammenligner med fasit, gir poeng, går videre til neste spørsmål
        riktig = svar.strip().lower() == self.spørsmål[self.indeks]["svar"].lower()
        if riktig:
            self.poeng += 1
        self.indeks += 1
        return riktig

    def er_ferdig(self):
        return self.indeks >= len(self.spørsmål)

    def resultat(self):
        return f"{self.poeng} av {len(self.spørsmål)} riktige"