sommer_ol = [
  { "årstall": 2004, "vinnertider": 
        { "100 m": 10.93, "200 m": 22.06, "400 m": 49.41 } },
  { "årstall": 2008, "vinnertider": 
        { "100 m": 10.78, "200 m": 21.74, "400 m": 49.62 } },
  { "årstall": 2012, "vinnertider": 
        { "100 m": 10.75, "200 m": 21.88, "400 m": 49.55 } },
  { "årstall": 2016, "vinnertider":
        { "100 m": 10.71, "200 m": 21.78, "400 m": 49.44 } },
  { "årstall": 2020, "vinnertider": 
        { "100 m": 10.61, "200 m": 21.53, "400 m": 48.36 } }
]
# Oppgave: Print vinnertiden for 100m i 2008
print(sommer_ol[1]["vinnertider"]["100 m"])

# Stjerne-oppgave: Print vinnertidene på 100m for hvert av årene
for ol in sommer_ol:
    år = ol["årstall"]
    tid = ol["vinnertider"]["100 m"]
    print(f"Vinnertiden i {år} var {tid}")

# Oppgave: Skriv ut den dårligste og den beste vinnertiden på 200 m.
dårligsteTid = 0
dårligsteÅr = 0
for ol in sommer_ol:
    tid = ol["vinnertider"]["200 m"]
    if tid > dårligsteTid:
        dårligsteTid = tid
        dårligsteÅr = ol["årstall"]
print(f"Dårligste tid på 200m var i {dårligsteÅr}, med tiden {dårligsteTid}")

# Alternativ løsning:
# Lagre tidene og årene i en liste, og bruk sort() til å sortere dem!
tider = []
for ol in sommer_ol:
    tid = ol["vinnertider"]["200 m"]
    år = ol["årstall"]
    tider.append( (tid, år)   )

tider.sort()
print(tider)
beste = tider[0] # Henter ut vår første tuppel (den beste)
dårligste = tider[-1] # Henter ut vår siste tuppel (den dårligste)
print(f"Den beste tiden var i {beste[1]} med tiden {beste[0]}")
print(f"Den dårligste tiden var i {dårligste[1]} med tiden {dårligste[0]}")
