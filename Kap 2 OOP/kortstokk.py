from random import randint

class Kortstokk:

    def __init__(self) -> None:
        self.kort = []
        self.ny()

    def __repr__(self) -> str:
        return str(self.kort)

    def ny(self):
        self.kort = []
        suites = ["H", "D", "C", "S"]
        # Legg til de 52 kortene:
        for t in range(1,14):
            for s in suites:
                self.kort.append(s + str(t))
        # Stokk kortene:
        self.shuffle()

    def shuffle(self):
        max = len(self.kort) - 1
        for _ in range(100):
            i1 = randint(0, max)
            i2 = randint(0, max)
            self.kort[i1], self.kort[i2] = self.kort[i2], self.kort[i1]

    def giKort(self):
        if len(self.kort) > 0:
            return self.kort.pop()
        else:
            return None

# Test: Lag en ny kortstokk og print den!
stokk = Kortstokk()
print(stokk)
print(stokk.giKort())
print(stokk.giKort())
print(stokk.giKort())
print(stokk.giKort())

