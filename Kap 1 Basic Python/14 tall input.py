tekst = input("Gi meg et tall større enn null: ")
tall = 0
try:
    tall = int(tekst)
    print("Yes, det gikk bra. Tall er nå", tall)
except ValueError:
    print("Du må gi meg et tall!")
# Print ut tallet pluss 2, dersom vi fikk et tall:
if tall != 0:
    print("Takk. Tallet pluss to er:", tall + 2)

