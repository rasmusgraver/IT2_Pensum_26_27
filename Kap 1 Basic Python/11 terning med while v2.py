# Kast en terning - med while løkke
import random

for _ in range(10):
    kast = 0
    antall_kast = 0
    while kast != 6:
        kast = random.randint(1, 6)
        antall_kast += 1

    print(f"Du brukte {antall_kast} kast")
