# Påbygging til "in liste" forrige fil
# Frekvens-analyse: For hvert tegn i teksten: finn antall forekomster av den.
tekst = '  Jeg sa "Ha det bra" og han sa "hade". Så så vi på hverandre en lang stund før vi gikk hver vår vei.  ' 
bok = {}
for b in tekst:
    if b.isalpha():
        b = b.lower()
        if b not in bok:
            # kan ikke bruke liste.append(b)
            # Må inserte med verdien 1 (antallet forekomster til nå):
            bok[b] = 1
        else:
            # Finnes i boka allerede: Øk antall forekomster:
            bok[b] += 1


print(bok)

# Og her kom dette avansert inn i bildet: 
# Kjekt å ha med i verktøykassa vår: 

# 1 sorter boka på key:
bok1 = dict(sorted(bok.items()))
print("Sortert på key:", bok1)
# 2 sorter boka på value:
bok2 = dict( sorted(bok.items(), key=lambda x: x[1], reverse=True) ) 
print("Sortert på value:", bok2)
