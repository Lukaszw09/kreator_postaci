import pygame
from obraz import Obraz

class Element():
    def __init__(self, typ):
        self.wybrany = 0
        self.lista_obrazow = []

        for i in range(1,4):
            sciezka = f'image/{typ}{i}.png'
            wczytany_obraz = Obraz(sciezka)
            self.lista_obrazow.append(wczytany_obraz)

    def wybrany_obraz(self):
        return self.lista_obrazow[self.wybrany].Obraz
    
    def wybierz_nastepny(self):
        self.wybrany += 1
        if self.wybrany > 2:
            self.wybrany = 0
