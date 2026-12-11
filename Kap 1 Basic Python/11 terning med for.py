# Kast en terning - med en for løkke
import random

sum = 0
antall_kast = 1000
antall_6_ere = 0
for _ in range(antall_kast):
    kast = random.randint(1, 6)
    # print(kast)
    sum += kast
    if kast == 6:
        antall_6_ere += 1

print("snitt:", sum/antall_kast)
print("Antall 6ere:", antall_6_ere)

