import csv
from pathlib import Path

# Bruk filens egen mappe som utgangspunkt, uavhengig av hvorfra Python kjøres.
mappe = Path(__file__).resolve().parent
filnavn = mappe / "baerum.csv"

with open(filnavn, encoding="utf-8-sig") as fil:
    filinnhold = csv.reader(fil, delimiter=";")

    overskrifter = next(filinnhold)
    print(overskrifter)
    print("-"*30)

    for rad in filinnhold:
        print(rad)

