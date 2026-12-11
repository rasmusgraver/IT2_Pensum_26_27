liste = [1,2,3, "A", "B"]
# Bytt om de to siste verdiene
# slik at listen blir [1,2,3, "B", "A"]

# Husk at liste[-1] er siste element
#      og liste[-2] er nest siste element
tmp = liste[-1]
liste[-1] = liste[-2]
liste[-2] = tmp
print(liste)

# Mye bedre og enklere i python:
liste[-1], liste[-2] = liste[-2], liste[-1]
print(liste)
