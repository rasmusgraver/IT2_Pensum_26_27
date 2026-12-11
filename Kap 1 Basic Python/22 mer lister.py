"""
Kapittel 1D Lister 
- 2 måter å gå igjennom lista på. 
- Summere verdiene i lista 
- Finne størst verdi i lista 
- Liste-metoder:
    - append, insert, remove, pop
    - index, count, sum
"""
liste = [1, "A", "Rasmus", 89, -2]

# To måter å gå gjennom alle verdiene i lista på:
#    (Begge med for-løkke)
# 1: Med index
for i in range(len(liste)):
    print(liste[i])
# 2: Med for ... in liste
for x in liste:
    print(x)
    