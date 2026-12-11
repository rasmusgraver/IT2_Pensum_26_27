# Lag en tekst-snuer! Be om input fra bruker, og print
# teksten baklengs. Med stor forbokstav.
# Eksempel: "Hei" blir til "Ieh"
tekst = "Hei på deg"
lengde = len(tekst)
output = ""
# print ut en og en bokstav på egen linje
for i in range(lengde - 1, -1, -1):
    output += tekst[i]

output = output.capitalize()
print(output)
