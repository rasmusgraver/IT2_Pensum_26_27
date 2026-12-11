from pprint import pprint
zoo = {}
# Zoo nr 3: Jeg vil ha mer info på hundene
zoo["hunder"] = []
zoo["hunder"].append( { "navn": "Fido", "alder":2, "farge": "grå"  } )
zoo["hunder"].append( { "navn": "Gunnar", "alder":5, "farge": "sort"  } )
# OPPGAVE: Øk alderen til Fido med 1 ! 
zoo["hunder"][0]["alder"] += 1
pprint(zoo)