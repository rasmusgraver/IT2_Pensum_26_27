class Sirkel:

    def __init__(self, radius) -> None:
        self.radius = radius

    def __repr__(self) -> str:
        return f"Sirkel med radius {self.radius}"

    def erStørreEnn(self, other:Sirkel):
        if self.radius > other.radius:
            return True
        else:
            return False

s1 = Sirkel(1)
s2 = Sirkel(2)
s3 = Sirkel(5)
s4 = Sirkel(3)

print(f"Er s1 større enn s2? {s1.erStørreEnn(s2)}")
print(f"Er s3 større enn s2? {s3.erStørreEnn(s2)}")

sirkler = [s1,s2,s3,s4]
sirkler.append(Sirkel(34))
sirkler.append(Sirkel(9))

for s in sirkler:
    erStørst = True
    for o in sirkler:
        if o.erStørreEnn(s):
            # En annen sirkel er større - jeg er ikke størst
            erStørst = False
    if erStørst:
        print(f"{s} er størst!")
