# MODULE DU JEU
import pygame
import math

# ONGLETS DU MENU
from Scripts.Menu.menu import Menu
from Scripts.Menu.parametre import Parametre
from Scripts.Game.ChoixDuScenario import ChoixDuScenario
from Modules.utiles import Parametres
from Modules.utiles import SessionStats

pygame.init()

def calculer_distance(profil1, profil2):
    """Calcule la distance mathématique entre deux ensembles d'indicateurs."""
    distance = math.sqrt(
        (profil1['nature'] - profil2['nature'])**2 +
        (profil1['humanite'] - profil2['humanite'])**2 +
        (profil1['technologie'] - profil2['technologie'])**2
    )
    return distance

class App:
    def __init__(self):
        
        #initialisation de la fenetre principale
        self.fenetre = pygame.display.set_mode((1366,768))
        pygame.display.set_caption("NaturA - Projet NSI")
        
        self.map_image = pygame.image.load("Images/Map.jpg")
        self.map_image = pygame.transform.scale(self.map_image, (1366, 768))
        self.param = Parametres()

        self.clock = pygame.time.Clock()
        self.onglet_ouvert = "MENU"

        #reference des divers onglets
        self.menu = Menu(self)
        self.parametre = Parametre(self)
        self.scenario = ChoixDuScenario(self)
        self.session_stats = SessionStats()
        
        pygame.mixer.music.load("Audio\Music\map.mp3")
        pygame.mixer.music.play(99) #Loop 99 fois
        pygame.mixer.music.set_volume(self.param.get_volume()*0.5)
        
        self.est_en_jeu = False
        
        
        self.histoire_termine = False
        self.images_de_fin = [
        {"nom": "nat", "scores": {"nature": 160, "humanite": 0, "technologie": -70}},
        {"nom": "tec", "scores": {"nature": 0, "humanite": 50, "technologie": 180}},
        {"nom": "hum", "scores": {"nature": 120, "humanite": 100, "technologie": -20}},
        ]

    def run(self):
        # 1. BOUCLE PRINCIPALE
        while not self.histoire_termine:
            self.fenetre.blit(self.map_image, (0, 0))
            
            if not self.est_en_jeu:
                if self.onglet_ouvert == "MENU":
                    self.menu.update()
                elif self.onglet_ouvert == "PARAMETRE":
                    self.parametre.update()
            else:
                if self.onglet_ouvert == "Game_Scenario":
                    self.scenario.update()
                elif self.onglet_ouvert == "LECTEUR_SCENARIO":
                    self.lecteur_scenario.update()

        # 2. LOGIQUE DE FIN (Une fois la boucle quittée)
        image_la_plus_proche = None
        distance_minimale = 99999999

        for image in self.images_de_fin:
            distance = calculer_distance(self.session_stats.get_scores(), image["scores"])
            if distance < distance_minimale:
                distance_minimale = distance
                image_la_plus_proche = image["nom"]
                    
        # Chargement de l'image
        final_img = pygame.image.load(f"Images/Fin/{image_la_plus_proche}.jpg")

        # --- CORRECTION DE L'ORIENTATION ---
        # Si l'image est en mode portrait (H > W), on la tourne de 90°
        rect = final_img.get_rect()
        if rect.height > rect.width:
            final_img = pygame.transform.rotate(final_img, 90)
        
        # Redimensionnement propre aux dimensions de l'écran
        self.map_image_de_fin = pygame.transform.scale(final_img, (1366, 768))
        
        # Affichage final
        self.fenetre.blit(self.map_image_de_fin, (0, 0))
        pygame.display.flip()
        
        # Attente de 10 secondes avant fermeture
        pygame.time.wait(10000)
        pygame.quit()
                

app = App()
app.run()