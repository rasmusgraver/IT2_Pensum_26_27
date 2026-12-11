# Lag en funksjon som tar inn alder
# som parameter, og returnerer en streng
#  med kjøretøy som du har lov til å kjøre
#   12 => elsparkesykkel
#   16 => moped 
#   18 => bil

def kjøretøy(alder:int) -> str:
    if alder >= 18:
        return "bil"
    if alder >= 16:
        return "moped"
    if alder >= 12:
        return "elsparkesykkel"
    return "ingenting"


alder = int(input("Hvor gammel er du?"))
kj = kjøretøy(alder)
print(f"Du kan kjøre en {kj}")


"""
Eksempel på en automatisk test (Kalles også en "enhetstest")
kj = kjøretøy(13)
if kj != "elsparkesykkel":
    print("NEI! Det er feil!!! ", kj)
kj = kjøretøy(17)
if kj != "moped":
    print("NEI! Det er feil!!! ", kj)
kj = kjøretøy(18)
if kj != "bil":
    print("NEI! Det er feil!!! ", kj)
"""
