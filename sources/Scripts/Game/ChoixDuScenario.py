# -*- coding: utf-8 -*-
import pygame
import math
from Scripts.Game.LecteurScenario import LecteurScenario

class ChoixDuScenario:
    
    def __init__(self,app):
        self.app = app
        self.indice = 0
        self.points = [
            {"x": 636, "y": 287, "scenario": "scenario1.py"},
            {"x": 700, "y": 720, "scenario": "scenario2.py"},
            {"x": 945, "y": 165, "scenario": "scenario3.py"},
            {"x": 350, "y": 122, "scenario": "scenario4.py"}
        ]
        
    def update(self):
        fenetre = self.app.fenetre
        # Paramètres des points
        RAYON_NORMAL = 10
        RAYON_AGRANDI = 18
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

            #Clic souris
            if event.type == pygame.MOUSEBUTTONDOWN:
                souris_x, souris_y = pygame.mouse.get_pos()
                point = self.points[self.indice]
                distance = math.sqrt((souris_x - point["x"])**2 + (souris_y - point["y"])**2)
                if distance < RAYON_AGRANDI:
                    print(f"Lancement de {point['scenario']}")
                        
                    # ---> LE CODE A AJOUTER EST ICI <---
                    # On charge le JSON qui correspond au point cliqué
                    chemin_json = f"Données/{point['scenario'].replace('.py', '.json')}"
                    self.app.lecteur_scenario = LecteurScenario(self.app, chemin_json)
                    self.app.onglet_ouvert = "LECTEUR_SCENARIO"
                    break


        souris_x, souris_y = pygame.mouse.get_pos()
        
        if self.indice < len(self.points):

            point = self.points[self.indice]
            
            # Calcul distance souris - point
            distance = math.sqrt((souris_x - point["x"])**2 + (souris_y - point["y"])**2)

            # Effet survol
            if distance < RAYON_NORMAL:
                rayon = RAYON_AGRANDI
            else:
                rayon = RAYON_NORMAL

            pygame.draw.circle(fenetre, (255,0,0), (point["x"], point["y"]), rayon)
                
            pygame.display.flip()
            self.app.clock.tick(60)
        
    def incr_indice(self):

        self.indice = self.indice + 1

