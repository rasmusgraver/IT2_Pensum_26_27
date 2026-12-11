import pygame as pg

# Initialiserer/starter pygame
pg.init()

klokke = pg.time.Clock()

# Oppretter et vindu der vi skal "tegne" innholdet vårt
VINDU_BREDDE = 500
VINDU_HOYDE  = 500
vindu = pg.display.set_mode([VINDU_BREDDE, VINDU_HOYDE])

# Gjenta helt til brukeren lukker vinduet
fortsett = True
x = 0
while fortsett:

    # Sjekker om brukeren har lukket vinduet
    for event in pg.event.get():
        if event.type == pg.QUIT:
            # Dette er eventen som kommer når man trykker "x" oppe i hjørnet
            fortsett = False

    # Farger bakgrunnen hvit
    # MERK! Gjør dette for "hver frame" - og så må man tegne sine objekter på nytt etterpå
    vindu.fill((255, 255, 255))

    # Tegner en sirkel
    pg.draw.circle(vindu, color=(255, 0, 0), center=(x, 250), radius=50)
    # og flytter den i x-retning:
    x += 1

    # Oppdaterer alt innholdet i vinduet
    pg.display.flip()
    klokke.tick(60)

# Avslutter pygame
pg.quit()