import pygame as py
import random
from apple import Apple
import time

py.init()

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 608
FPS = 60

tlo = py.Surface((SCREEN_WIDTH,SCREEN_HEIGHT))
ekran = py.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
zegar = py.time.Clock()

apple = Apple()
apple2 = Apple()
apples = py.sprite.Group()
apples.add(apple)
apples.add(apple2)

for i in range(25):
    for j in range(19):
        obraz = py.image.load("images/background.png")
        maska = (random.randrange(0,20), random.randrange(0,20),random.randrange(0,20))
        obraz.fill(maska, special_flags=py.BLEND_ADD)
        tlo.blit(obraz, (i*32, j*32))

gra = True
while gra:
    for zdarzenie in py.event.get():
        if zdarzenie.type == py.KEYDOWN:
            if zdarzenie.key == py.K_ESCAPE:
                gra = False
        elif zdarzenie.type == py.QUIT:
            gra = False

    ekran.blit(tlo, (0,0))

    for apple in apples:
        ekran.blit(apple.obraz, apple.rect)

    py.display.flip()
    zegar.tick(FPS)

py.quit()