tall1 = int(input("Gi meg tall 1: "))
tall2 = int(input("Gi meg tall 2: "))
operasjon = input("Gi meg operasjon: ")

svar = "xx"
if operasjon == "+":
    svar = tall1 + tall2
elif operasjon == "-":
    svar = tall1 - tall2
elif operasjon == "*":
    svar = tall1 * tall2
elif operasjon == "/":
    svar = tall1 / tall2
else:
    print("Ugyldig operasjon!")

if svar != "xx":
    print("Svaret ble", svar)
