# - Liste-metoder:
#    - append, insert, remove, pop
#    - index, count, len, sum
liste = []
# append legger til på slutten av lista: 
liste.append(7)
liste.append(3)
print(liste)
# med insert kan vi si hvilken plass vi vil sette inn, 
# f.eks. på plass 0 - første plass. 
liste.insert(0, 5)
print(liste)

# remove fjerner ut i fra verdien: 
liste.append("P")
liste.remove("P")
# pop fjerner ved å bruke indeks, f.eks. første element
liste.pop(0)
# ... eller siste element:
liste.pop(-1)

# vi kan finne indeksen til et element:
liste.insert(1, "x")
ind = liste.index("x")
print(f"Vi har nå listen {liste} og x har indeks {ind}")

# Vi kan finne lengen til listen:
lengde = len(liste)

# Vi kan summere tallene i listen:
liste[1] = 93
tot = sum(liste)
print(f"Vi har nå listen {liste}, den har summen {tot} og lengde {lengde}")
