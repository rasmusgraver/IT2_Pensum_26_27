from random import randint

brett = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]

def tegnBrett():
    """ Gå gjennom de 3 radene, en for en, og print dem på en pen måte """
    r = 0
    for rad in brett:
        k = 0
        for plass in rad:
            print(f" {plass} ", end="")
            if k != 2:
                # Print kolonne-skille, men ikke på siste kolonnen
                print("|", end="")
            k += 1
        print()
        if r != 2:
            # Print rad-skille, men ikke etter siste raden
            print("-"*11)
        r += 1

def vinnstMulighet(spiller):
    # Først: Prøv alle muligheter, og sjekk om vi kan vinne:
    for r in range(3):
        for k in range(3):
            if brett[r][k] == " ":
                # Prøv å spille der, og sjekk om vi da vinner:
                brett[r][k] = spiller
                vant = harNoenVunnet()
                # Rydd opp igjen, 
                brett[r][k] = " "
                if vant:
                    # lets play there!
                    return r,k
    # Ingen vinstmulighet:
    return (-1, -1)

def computerInput(spiller, andrespiller):
    # Først: Sjekk om vi kan vinne, og i så fall, spill der:
    r, k = vinnstMulighet(spiller)
    if r != -1:
        # Vi har mulighet for seier: Spill der!
        return r,k

    # Så: Sjekk om motsander kan vinne, og i så fall, blokker!
    r, k = vinnstMulighet(andrespiller)
    if r != -1:
        # Motstander har mulighet for seier: Spill der!
        return r,k

    # MEN først: Sjekk om midten er ledig!
    if brett[1][1] == " ":
        return 1,1
    while True:
        # Random move:
        r = randint(0,2)
        k = randint(0,2)
        if brett[r][k] == " ":
            return (r,k)

def userInput(spiller):
    """ Be brukeren om en posisjon på brettet
        Sjekk om denne posisjonen er ledig """
    while True:
        pos = input(f"Hvor? (Spiller {spiller} sin tur) ")
        pos = pos.split()
        if len(pos) != 2:
            print("Du må svare med 2 tall")
        else:
            try:
                r = int(pos[0]) - 1
                k = int(pos[1]) - 1
                # Sjekk at tallene er mellom 0 og 2:
                if 0 <= r <= 2 and 0 <= k <= 2:
                    # Sjekk at feltet er ledig:
                    if brett[r][k] == " ":
                        # Alt bra!
                        return (r, k)
                    else:
                        print("Feltet er ikke ledig")
                else:
                    print("Tallene må være mellom 1 og 3")
            except ValueError:
                print("Du må svare med 2 tall")


def brettetErFullt():
    """ Går igjennom brettet, og sjekker om det finnes
          ledige felt. Returnerer True/False """
    for rad in brett:
        for felt in rad:
            if felt == " ":
                # Vi har funnet et tomt felt => Brettet er IKKE fullt
                return False
    # Vi fant ingen tomme felt: Brettet er fullt:
    return True

def harNoenVunnet():
    """ Sjekker om X eller O har tre på rad
         returnerer X/O eller None """
    for i in range(3):
        # Sjekk rad for rad:
        if brett[i][0] != " " and brett[i][0] == brett[i][1] == brett[i][2]:
            # De tre kolonnene er like: 3 på rad (bortover)!
            # (MERK: Måtte sjekke at det ikke var "tomt" 3 på rad (3 tomme felt))
            # Returner den spilleren som vant:
            return brett[i][0]
    for i in range(3):
        # Sjekk kolonne for kolonne:
        if brett[0][i] != " " and brett[0][i] == brett[1][i] == brett[2][i]:
            # De tre radene er like: 3 på rad (nedover)!
            # Returner den spilleren som vant:
            return brett[0][i]
    # Til slutt: Sjekk de 2 diagonalene:
    if brett[1][1] != " " and brett[0][0] == brett[1][1] == brett[2][2]:
        return brett[1][1]
    if brett[1][1] != " " and brett[0][2] == brett[1][1] == brett[2][0]:
        return brett[1][1]

    return None # Ingen vant, returner "tomt"




# Hoved-koden:
nesteSpiller = "X"
vunnet = None
while vunnet == None and brettetErFullt() == False:
    print("-"*20)
    tegnBrett()
    if nesteSpiller == "O":
        r, k = computerInput("O", "X")
        brett[r][k] = nesteSpiller
        print(f"Computer spilte på {r+1} {k+1}")
    else:
        r, k = userInput(nesteSpiller)
        brett[r][k] = nesteSpiller
    vunnet = harNoenVunnet()
    nesteSpiller = "O" if nesteSpiller == "X" else "X"


print("\nFERDIG!\n")
# Tegn brettet en siste gang, så man ser slutt-resultatet
tegnBrett()
print()

if vunnet:
    print(f"Spiller {vunnet} vant!")
else:
    print("Uavgjort!")
