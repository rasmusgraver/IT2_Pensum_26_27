# 1: Lag en funksjon som printer hei. 
#   - bruk funksjonen 3 ganger
# 2: Legg til en parameter "navn" så vi kan printe Hei <navn> 
# 3: Legg til en parameter "antall", som sier hvor mange ganger vi skal si hei
def siHei(navn:str, antall:int=1):
    """ Skriv Hei "navn", "antall" ganger  """
    for _ in range(antall):
        print(f"Hei {navn}")

siHei("Gunnar", 3)
siHei("Kari")

print("-"*30)

# Lag en tall-dobler, som tar et tall inn som parameter,
# og returnerer det doble tallet 
#   Test funksjonen din for et par verdier 
def tallDobler(x:int):
    x = x*2
    return x

tall = 10
print( tallDobler(tall) )
print(tall)


# Lag en liste-dobler: Som tar en liste med tall som input
# og dobler hvert av tallene i lista

def listeDobler(liste:list) -> list:
    listeb = []
    for x in liste:
        listeb.append(x*2)
    return listeb
# Alternativ løsning. MEN MERK: Denne "ødelegger" liste a
#    for i in range(len(liste)):
#        liste[i] *= 2 # Dobler tallet "in place"
#    return liste


a = [1,2,3]
b = listeDobler(a)
print(a)
print(b) # Forventer [2,4,6]
if b != [2,4,6]:
    print("NEI! Det var feil!")


