class Dyr:
    
    def __init__(self, navn) -> None:
        self.navn = navn
        self.liv = 3
        self.styrke = 0 # Settes av sub-klassen

    def __repr__(self) -> str:
        return f"{type(self).__name__} med navn {self.navn} og {self.liv} liv"

    def erJegEnHund(self):
        if type(self) == Hund:
            return True
        else:
            return False

    # Dette dyret sloss med et annet dyr
    # Det dyret som har lavest styrke mister 1 liv
    def sloss(self, other:Dyr):
        if self.styrke > other.styrke:
            other.liv -= 1
        if other.styrke > self.styrke:
            self.liv -= 1


class Hund(Dyr):
    def __init__(self, navn) -> None:
        super().__init__(navn)
        self.styrke = 10

    def siLyd(self):
        print(f"Hunden {self.navn} sier Bjeff")

class Mus(Dyr):
    def __init__(self, navn) -> None:
        super().__init__(navn)
        self.styrke = 1

    def siLyd(self):
        print(f"Musen {self.navn} sier Pip")


ludvik = Hund("Ludvik")
musse = Mus("Musse")
ludvik.siLyd()
musse.siLyd()
print(f"før slåssing  : {ludvik} og {musse}")
ludvik.sloss(musse)
print(f"etter slåssing: {ludvik} og {musse}")
