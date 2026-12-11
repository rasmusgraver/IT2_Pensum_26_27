import math

def rot(tall):
    if tall < 0:
        raise ValueError("Kan ikke ta rot av negative tall")
    # Trenger ikke skrive else her - raise avslutter funksjonen og går ikke videre
    return math.sqrt(tall)

print(f"Roten av 16 er {rot(16)}")

print(f"Roten av -1 er {rot(-1)}")

