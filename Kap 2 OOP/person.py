class Person:

    def __init__(self, fornavn, etternavn, f_aar:int) -> None:
        self.fornavn = fornavn
        self.etternavn = etternavn
        self.f_aar = f_aar

    def __repr__(self) -> str:
        return f"{self.fornavn} {self.etternavn}, {self.alder()} år"

    def alder(self) -> int:
        """ Returnerer personens alder """
        return 2026 - self.f_aar


    def visInfo(self):
        """ Printer info om personen """
        print(f"{self.fornavn} {self.etternavn}, {self.alder()} år")


kari = Person("Kari", "Hansen", 2010)
jens = Person("Jens", "Persen", 2011)
kari.visInfo()
jens.visInfo()

print(kari)
