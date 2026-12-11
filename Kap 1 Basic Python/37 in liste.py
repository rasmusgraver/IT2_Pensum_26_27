# Dere får en tekst 
# Finn hvor mange ulike tegn (bokstaver)
# som er i teksten
# Kjekke ting:
#   Sjekk om c er en bokstav: if c.isalpha() 
#   Sjekk om et element finnes i lista:
#       if x in liste:
tekst = '  Jeg sa "Ha det bra"   ' 
liste = []
for b in tekst:
    if b.isalpha():
        b = b.lower()
        if b not in liste:
            liste.append(b)

print(liste, len(liste))


tekst = "1234"
print(tekst[1:3])
