class Bil:

    # Denne metoden kjører når vi oppretter en ny Bil:
    # Vi kaller det en "konstruktør (constructor)"
    def __init__(self, navn) -> None:
        # "self" er den bilen vi nå oppretter - objektet vårt
        # Vi gir det 2 attributter:
        self.navn = navn
        self.rekkevidde = 100

    def kjor(self, lengde):
        self.rekkevidde -= lengde

    def visInfo(self):
        print(f"{self.navn} har {self.rekkevidde} km på tanken")


bil1 = Bil("Bil 1")
bil2 = Bil("Bil 2")

print(bil1.navn)
print(bil1.rekkevidde)

bil1.visInfo()
bil1.kjor(10)
bil1.visInfo()
bil2.visInfo()
