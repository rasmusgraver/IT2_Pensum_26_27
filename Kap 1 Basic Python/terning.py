import random

def sumAvKast(ant:int) -> int:
    """ Kaster {ant} terninger (vanlige 6-sidede)
        og returnerer summen av terningene
    """
    sum = 0
    for _ in range(ant):
        sum += random.randint(1,6)
    return sum

