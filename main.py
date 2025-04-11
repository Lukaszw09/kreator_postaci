import pygame as py

py.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
screen = py.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
obraz_tla = py.image.load("images/background.png")

FPS = 60
zegar = py.time.Clock()

gra = True
while gra:
    for zdarzenie in py.event.get():
        if zdarzenie.type == py.KEYDOWN:
            if zdarzenie.key == py.K_ESCAPE:
                gra = False
        elif zdarzenie.type == py.QUIT:
            gra = False