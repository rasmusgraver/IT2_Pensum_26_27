x = 14
liste = [1,2,5,x, "A", "Rasmus"]
print("Min liste:", liste)

# hent ut element nr 2:
print("Andre element er:", liste[1])

# Siste element har indeks -1:
print("Siste elementet er:", liste[-1])

# Endre et element:
liste[1] = "?" # Gjør om 2 til ?
print(liste)


print("-"*40)
# start med en tom liste:
liste2 = []

# Legge til i listen:
liste2.append(1)
liste2.append("B")
liste2.append(999)
print(liste2)

# Fjerne et element fra listen:
# 1: Fjerne med verdien:
liste2.remove(999)
print(liste2)
# 2: Fjerne med indeksen til elementet:
liste2.pop(0) # Fjern det første elementet fra lista
print(liste2)

