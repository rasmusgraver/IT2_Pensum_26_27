
karakterer = {
    "Ola": 3,
    "Kari": 4,
    "Per": 6,
    "Gunnar": 2
}

for key in karakterer.keys():
    # Print både key og value:
    print(key, karakterer[key])

# OPPGAVE: Print ut bare de som har karakter 5 eller 6:
for key in karakterer.keys():
    if karakterer[key] >= 5:
        print("Gratulerer til", key)

# Hvis vi bare vil ha alle verdiene:
for value in karakterer.values():
    print("Verdi:", value)

# Hvis vi vil ha BÅDE key og value, så bruker vi .items()
for key, value in karakterer.items():
    print(f"{key} har karakteren {value}")
