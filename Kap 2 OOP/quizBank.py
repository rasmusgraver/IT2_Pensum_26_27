import random

SPØRSMÅL = [
        # --- Hovedsteder ---
        {"spørsmål": "Hva er hovedstaden i Australia?", "svar": "Canberra"},
        {"spørsmål": "Hva er hovedstaden i Canada?", "svar": "Ottawa"},
        {"spørsmål": "Hva er hovedstaden i Brasil?", "svar": "Brasilia"},
        {"spørsmål": "Hva er hovedstaden i Tyrkia?", "svar": "Ankara"},
        {"spørsmål": "Hva er hovedstaden i Sveits?", "svar": "Bern"},
        {"spørsmål": "Hva er hovedstaden i New Zealand?", "svar": "Wellington"},
        {"spørsmål": "Hva er hovedstaden i Marokko?", "svar": "Rabat"},
        {"spørsmål": "Hva er hovedstaden i Nigeria?", "svar": "Abuja"},
        {"spørsmål": "Hva er hovedstaden i Kasakhstan?", "svar": "Astana"},
        {"spørsmål": "Hva er hovedstaden i Vietnam?", "svar": "Hanoi"},
        {"spørsmål": "Hva er hovedstaden i Peru?", "svar": "Lima"},
        {"spørsmål": "Hva er hovedstaden i Island?", "svar": "Reykjavik"},
        {"spørsmål": "Hva er hovedstaden i Slovakia?", "svar": "Bratislava"},
        {"spørsmål": "Hva er hovedstaden i Kroatia?", "svar": "Zagreb"},
        {"spørsmål": "Hva er hovedstaden i Egypt?", "svar": "Kairo"},
        {"spørsmål": "Hva er hovedstaden i Argentina?", "svar": "Buenos Aires"},
        {"spørsmål": "Hva er hovedstaden i Kenya?", "svar": "Nairobi"},
        {"spørsmål": "Hva er hovedstaden i Ghana?", "svar": "Accra"},
        {"spørsmål": "Hva er hovedstaden i Pakistan?", "svar": "Islamabad"},
        {"spørsmål": "Hva er hovedstaden i Ungarn?", "svar": "Budapest"},
        {"spørsmål": "Hva er hovedstaden i Polen?", "svar": "Warszawa"},
        {"spørsmål": "Hva er hovedstaden i Tsjekkia?", "svar": "Praha"},
        {"spørsmål": "Hva er hovedstaden i Hellas?", "svar": "Aten"},
        {"spørsmål": "Hva er hovedstaden i Sør-Korea?", "svar": "Seoul"},
        {"spørsmål": "Hva er hovedstaden i Chile?", "svar": "Santiago"},

        # --- Årstall (svar med fire siffer) ---
        {"spørsmål": "Hvilket år sluttet andre verdenskrig i Europa?", "svar": "1945"},
        {"spørsmål": "Hvilket år ble Norge selvstendig etter unionen med Sverige?", "svar": "1905"},
        {"spørsmål": "Hvilket år ble Grunnloven skrevet på Eidsvoll?", "svar": "1814"},
        {"spørsmål": "Hvilket år falt Berlinmuren?", "svar": "1989"},
        {"spørsmål": "Hvilket år sank Titanic?", "svar": "1912"},
        {"spørsmål": "Hvilket år gikk det første mennesket på månen?", "svar": "1969"},
        {"spørsmål": "Hvilket år startet den franske revolusjon?", "svar": "1789"},
        {"spørsmål": "Hvilket år kom Columbus til Amerika?", "svar": "1492"},
        {"spørsmål": "Hvilket år ble Norge medlem av NATO?", "svar": "1949"},
        {"spørsmål": "Hvilket år startet første verdenskrig?", "svar": "1914"},
        {"spørsmål": "Hvilket år ble Sovjetunionen oppløst?", "svar": "1991"},
        {"spørsmål": "Hvilket år ble vinter-OL arrangert på Lillehammer?", "svar": "1994"},
        {"spørsmål": "Hvilket år ble den første iPhone lansert?", "svar": "2007"},
        {"spørsmål": "Hvilket år fikk Kristiania navnet Oslo?", "svar": "1925"},
        {"spørsmål": "Hvilket år angrep Tyskland Norge?", "svar": "1940"},
        {"spørsmål": "Hvilket år fikk alle norske kvinner stemmerett?", "svar": "1913"},
        {"spørsmål": "Hvilket år ble USAs uavhengighetserklæring undertegnet?", "svar": "1776"},
        {"spørsmål": "Hvilket år skjedde atomulykken i Tsjernobyl?", "svar": "1986"},
        {"spørsmål": "Hvilket år ble Google grunnlagt?", "svar": "1998"},
        {"spørsmål": "Hvilket år var slaget ved Stiklestad?", "svar": "1030"},
        {"spørsmål": "Hvilket år regnes Vestromerriket å ha falt?", "svar": "476"},
        {"spørsmål": "Hvilket år sa Norge nei til EU første gang?", "svar": "1972"},
        {"spørsmål": "Hvilket år ble Berlinmuren bygget?", "svar": "1961"},
        {"spørsmål": "Hvilket år ble Eiffeltårnet ferdig?", "svar": "1889"},
        {"spørsmål": "Hvilket år ble Nobels fredspris delt ut for første gang?", "svar": "1901"},

        # --- Rekorder og geografi ---
        {"spørsmål": "Hvor høy var den høyeste personen som har levd, i cm, rundet av til nærmeste 10 cm?", "svar": "270"},
        {"spørsmål": "Hvor gammel ble den eldste personen som har levd, rundet av til nærmeste 5 år?", "svar": "120"},
        {"spørsmål": "Hvor høyt er Mount Everest, i meter, rundet av til nærmeste 100 m?", "svar": "8800"},
        {"spørsmål": "Hvor dypt er Marianegropen, i meter, rundet av til nærmeste 1000 m?", "svar": "11000"},
        {"spørsmål": "Hva heter Norges høyeste fjell?", "svar": "Galdhøpiggen"},
        {"spørsmål": "Hva heter Norges lengste elv?", "svar": "Glomma"},
        {"spørsmål": "Hva heter Norges største innsjø?", "svar": "Mjøsa"},
        {"spørsmål": "Hva er verdens største hav?", "svar": "Stillehavet"},
        {"spørsmål": "Hva er verdens største land etter areal?", "svar": "Russland"},
        {"spørsmål": "Hvor mange land regnes som nordiske land?", "svar": "5"},
        {"spørsmål": "Hvor mange fylker har Norge?", "svar": "15"},
        {"spørsmål": "Hvilket land har flest innbyggere?", "svar": "India"},
        {"spørsmål": "Hva er Norges nest største by?", "svar": "Bergen"},
        {"spørsmål": "I hvilket land ligger byen Timbuktu?", "svar": "Mali"},
        {"spørsmål": "Hvor fort går lyset i km/s, rundet av til nærmeste 1000?", "svar": "300000"},

        # --- Natur og realfag ---
        {"spørsmål": "Hvor mange ben har en edderkopp?", "svar": "8"},
        {"spørsmål": "Hvor mange ben har et insekt?", "svar": "6"},
        {"spørsmål": "Hvor mange hjerter har en blekksprut?", "svar": "3"},
        {"spørsmål": "Hvor mange bein har et voksent menneske?", "svar": "206"},
        {"spørsmål": "Hvor mange kromosomer har et menneske?", "svar": "46"},
        {"spørsmål": "Hvor mange tenner har en voksen, inkludert visdomstenner?", "svar": "32"},
        {"spørsmål": "Hva er kokepunktet til vann i kelvin, rundet av til nærmeste hele tall?", "svar": "373"},
        {"spørsmål": "Hva er det absolutte nullpunktet i grader celsius, rundet av til nærmeste hele tall?", "svar": "-273"},
        {"spørsmål": "Hva er atomnummeret til gull?", "svar": "79"},
        {"spørsmål": "Hva er atomnummeret til jern?", "svar": "26"},
        {"spørsmål": "Hva er det kjemiske symbolet for natrium?", "svar": "Na"},
        {"spørsmål": "Hva er det kjemiske symbolet for gull?", "svar": "Au"},
        {"spørsmål": "Hva er det kjemiske symbolet for kalium?", "svar": "K"},
        {"spørsmål": "Hvilken planet er nærmest sola?", "svar": "Merkur"},
        {"spørsmål": "Hvor mange måner har Mars?", "svar": "2"},
        {"spørsmål": "Hva er solsystemets største planet?", "svar": "Jupiter"},
        {"spørsmål": "Hvilken gass utgjør mest av jordas atmosfære?", "svar": "Nitrogen"},
        {"spørsmål": "Hva er det hardeste naturlige mineralet?", "svar": "Diamant"},
        {"spørsmål": "Hva er menneskets største organ?", "svar": "Huden"},
        {"spørsmål": "Hvor mange planeter er det i solsystemet?", "svar": "8"},

        # --- Matte og IT ---
        {"spørsmål": "Hva er kvadratroten av 144?", "svar": "12"},
        {"spørsmål": "Hva er 2 opphøyd i 10?", "svar": "1024"},
        {"spørsmål": "Hva er summen av vinklene i en firkant, i grader?", "svar": "360"},
        {"spørsmål": "Hva er 5 fakultet (5!)?", "svar": "120"},
        {"spørsmål": "Hvor mange primtall finnes det under 20?", "svar": "8"},
        {"spørsmål": "Hva er det binære tallet 1010 i titallssystemet?", "svar": "10"},
        {"spørsmål": "Hvilket programmeringsspråk er oppkalt etter en britisk komedie-gruppe?", "svar": "Python"},
        {"spørsmål": "Hva er etternavnet til mannen som startet Linux?", "svar": "Torvalds"},
        {"spørsmål": "Hva heter Googles operativsystem for mobiltelefoner?", "svar": "Android"},
        {"spørsmål": "Hvor mange sekunder er det i et døgn?", "svar": "86400"},

        # --- Kultur og diverse ---
        {"spørsmål": "Hvilken norsk maler laget «Skrik»? (etternavn)", "svar": "Munch"},
        {"spørsmål": "Hvilken norsk komponist skrev musikken til Peer Gynt? (etternavn)", "svar": "Grieg"},
        {"spørsmål": "Hvor mange tangenter har et standard piano?", "svar": "88"},
        {"spørsmål": "Hvor mange ruter er det på et sjakkbrett?", "svar": "64"},
        {"spørsmål": "Hva heter valutaen i Japan?", "svar": "Yen"},
    ]


class QuizBank:

    def __init__(self):
        # Var ikke mer å gjøre her foreløpig...
        pass

    def hent_tilfeldige(self, n):
        # Returnerer n unike, tilfeldige spørsmål
        return random.sample(SPØRSMÅL, n)

