# Oppgave 1: Viser første 10 år med sparing
saldo = 10000
vekstfaktor = 1.05
for år in range(1, 11):
    saldo *= vekstfaktor
    print("Etter", år, "år er det", round(saldo, 2), "på kontoen")

# Oppgave 2: Se hvor lang tid før vi har 100.000 kr:
saldo = 10000
vekstfaktor = 1.05
år = 0
while saldo < 100_000:
    saldo *= vekstfaktor
    år += 1

print("Etter", år, "år har jeg", round(saldo), "kr på kontoen")
