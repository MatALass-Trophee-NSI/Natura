# -*- coding: utf-8 -*-
import pygame
from Modules.ui import Bouton

class Menu:
    def __init__(self, app):
        self.app = app

        W, H = 1366, 768

        # Centrés horizontalement : (W - largeur)/2 = (1366-410)/2 = 478
        self.play_btn        = Bouton(app, "Jouer",       478, 192, 410, 76)
        self.parametre_btn   = Bouton(app, "Options",     478, 307, 410, 76)
        self.quit_btn        = Bouton(app, "Quitter", 478, 422, 410, 76)


    def update(self):
        fenetre = self.app.fenetre

        # Dessiner les boutons
        self.play_btn.draw()
        self.parametre_btn.draw()
        self.quit_btn.draw()

        # Gestion des événements
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                
            if self.play_btn.clicked(event):
                self.app.onglet_ouvert = "Game_Scenario"
                self.app.est_en_jeu = True

            if self.parametre_btn.clicked(event):
                self.app.onglet_ouvert = "PARAMETRE"

            if self.quit_btn.clicked(event):
                pygame.quit()

        pygame.display.flip()
        self.app.clock.tick(60)
