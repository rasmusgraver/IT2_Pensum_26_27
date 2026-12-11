zoo = {}
# En ordbok inneholder
# "key-value-pairs"
# Eksmpel:
zoo["hund"] = 3
zoo["katt"] = 2
print(zoo)
zoo["papegøye"] = 1


# Lag en ordbok som inneholder info om deg!
# fornavn, etternavn og alder
meg = {}
# Legg til verdier i ordboka:
meg["fornavn"] = "Rasmus"
meg["etternavn"] = "Graver"
meg["alder"] = 47
print(meg)
# Endre en verdi gjøres helt likt! (Bare overskriver gammel verdi):
meg["alder"] = 48
print(meg)

# Fjern en nøkkel fra ordboka med pop:
meg.pop("alder")
print(meg)

# Opprett en ordbok med noen verdier fra start:
mario = {
    "antallLiv" : 3,
    "xpos" : 0,
    "ypos" : 10
}
print(mario)
# Mario mister ett liv!
mario["antallLiv"] -= 1
print(mario)
