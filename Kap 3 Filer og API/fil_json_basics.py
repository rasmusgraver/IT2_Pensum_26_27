import json
from pathlib import Path

# Bruk filens egen mappe som utgangspunkt, uavhengig av hvorfra Python kjøres.
mappe = Path(__file__).resolve().parent
filnavn = mappe / "skandinavia.json"

with open(filnavn, encoding="utf-8") as fil:
  data = json.load(fil)

# MERK! Hopper "ut et hakk til venstre" - ferdig med lesing av data!

for land in data["land"]:
  print(land)


