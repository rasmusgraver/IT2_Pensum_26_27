from pprint import pprint

zoo = {}
# Zoo nr 2: Jeg vil ha navnene på hundene
zoo["hunder"] = ["fido", "albert", "zipp"]
print(zoo)
# Oppgave: Legg til en ny hund
zoo["hunder"].append("gunnar")
# Oppgave: Fjern "albert" fra hundene
zoo["hunder"].remove("albert")

zoo["katter"] = ["pepsi", "tinka"]
pprint(zoo)
