import pygame
from Modules.ui import Bouton, Slider, InputAction, Texte
from Modules.utiles import Parametres

class Parametre:
    def __init__(self, app):
        self.app = app
        self.fenetre = app.fenetre
        self.param = Parametres()

        H = 768

        # Boutons bas
        self.btn_retour = Bouton(app, "Retour", 15, H-60, 150, 50)
        self.btn_sauve  = Bouton(app, "Sauvegarder", 180, H-60, 200, 50)
        self.btn_apply  = Bouton(app, "Appliquer", 400, H-60, 180, 50)

        # Slider volume
        self.slider_vol = Slider(app, self.param.get_volume(), 410, 70, 260)

        # Labels
        self.labels = [
            Texte(app, "PARAMETRE", 15, 5, 600, 80, 85),
            Texte(app, "Volume",  20, 65, 200, 40),
            Texte(app, "Touches :", 20, 220, 200, 40),
        ]

        # Touches
        touches = self.param.get_touches()
        self.input_action = []
        y = 220
        for key in touches:
            txt = key.replace("_", " ")
            y += 45
            self.labels.append(Texte(app, txt, 35, y, 300, 40, 50))
            self.input_action.append(InputAction(app, key, touches[key], 350, y+5, 270, 35))

        self.clock = pygame.time.Clock()

    def update(self):

        for t in self.labels:
            t.draw()

        self.slider_vol.draw()
        pygame.mixer.music.set_volume(self.slider_vol.valeur*0.5)

        for obj in self.input_action:
            obj.draw()

        self.btn_retour.draw()
        self.btn_sauve.draw()
        self.btn_apply.draw()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

            self.slider_vol.traiter_event(event)
            for obj in self.input_action:
                obj.traiter_event(event)

            if self.btn_retour.clicked(event):
                self.app.onglet_ouvert = "MENU"

            if self.btn_sauve.clicked(event):
                self.param.set_volume(self.slider_vol.valeur)
                for obj in self.input_action:
                    self.param.set_config_touche(obj.nom_action, obj.key)
                self.param.sauvegarder()

            if self.btn_apply.clicked(event):
                self.param.set_volume(self.slider_vol.valeur)
                for obj in self.input_action:
                    self.param.set_config_touche(obj.nom_action, obj.key)
                self.param.appliquer()

        pygame.display.flip()
        self.clock.tick(60)
