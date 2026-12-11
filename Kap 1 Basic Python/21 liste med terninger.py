# OPPGAVE: fyll en liste med terningkast
# f.eks 100 kast
import random

kast = []
for _ in range(100):
    kast.append(random.randint(1,6))

print(kast)

# Antall 6ere:
print(f"Du fikk {kast.count(6)} seksere")
# Indeksen til den første 6ern
print(f"Din første 6er kom på kast nr {kast.index(6) + 1}")
