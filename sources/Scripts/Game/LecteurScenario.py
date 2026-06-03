# -*- coding: utf-8 -*-
import pygame
import json
from Modules.ui import Bouton

class LecteurScenario:
    def __init__(self, app, chemin_json):
        self.app = app
        self.fenetre = app.fenetre
        
        # 1. Chargement du JSON du scénario
        with open(chemin_json, 'r', encoding='utf-8') as f:
            self.donnees_scenario = json.load(f)
            
        self.frame_id = self.donnees_scenario["start_node"]
        
        # --- NOUVEAU : Gestion de la musique du scénario ---
        nom_musique = self.donnees_scenario.get("musique", "")
        if nom_musique:
            try:
                # On arrête la musique actuelle (menu/carte) et on charge la nouvelle
                # (On part du principe qu'elles sont dans "Audio/Music/" et en ".mp3")
                chemin_musique = f"Audio/Music/{nom_musique}"
                pygame.mixer.music.load(chemin_musique)
                pygame.mixer.music.set_volume(self.app.param.get_volume() * 0.5)
                pygame.mixer.music.play(-1) # -1 pour boucler à l'infini
            except Exception as e:
                print(f"Erreur lors du chargement de la musique {nom_musique}: {e}")
        # ---------------------------------------------------

        # 2. Polices d'écriture
        self.police_dialogue = pygame.font.Font(None, 32)
        self.police_nom = pygame.font.Font(None, 28)
        
        # Variables de l'interface
        self.image_fond = None
        self.image_perso = None
        
        # Variables de la machine à écrire
        self.texte_complet = ""
        self.texte_affiche = ""
        self.index_caractere = 0
        self.texte_termine = False
        
        self.boutons_choix = []
        
        # On charge la première frame
        self.charger_frame()

    def charger_frame(self):
        """Charge les données du noeud actuel (image, texte, choix)"""
        frame_data = self.donnees_scenario["nodes"][self.frame_id]
        
        # --- Chargement de l'image de fond ---
        try:
            chemin_fond = frame_data.get("image_fond", "")
            if chemin_fond:
                img = pygame.image.load(chemin_fond).convert_alpha()
                self.image_fond = pygame.transform.scale(img, (1366, 768))
            else:
                self.image_fond = None
        except:
            self.image_fond = None

        # --- Chargement de l'image du personnage ---
        try:
            chemin_perso = frame_data.get("image_perso", "")
            if chemin_perso:
                img_p = pygame.image.load(chemin_perso).convert_alpha()
                self.image_perso = pygame.transform.scale(img_p, (250, 300))
            else:
                self.image_perso = None
        except:
            self.image_perso = None

        # --- Réinitialisation du texte ---
        self.texte_complet = frame_data.get("texte", "")
        self.index_caractere = 0
        self.texte_affiche = ""
        
        # Si le texte est vide, on le considère direct comme terminé pour éviter les bugs
        self.texte_termine = (self.texte_complet.strip() == "")
        
        self.boutons_choix = []

        # --- Création des boutons selon ton NOUVEAU format JSON ---
        if frame_data.get("type") == "choix":
            y_bouton = 150 
            # On parcourt les choix disponibles dans "suites_choix"
            for id_choix, info_choix in frame_data.get("suites_choix", {}).items():
                texte_bouton = info_choix["texte"]
                
                # Création du bouton (centré horizontalement)
                btn = Bouton(self.app, texte_bouton, 478, y_bouton, 410, 60)
                
                # On mémorise la clé du choix (A, B, C...) dans le bouton
                btn.lettre_choix = id_choix 
                
                self.boutons_choix.append(btn)
                y_bouton += 80

    def envelopper_texte(self, texte, police, largeur_max):
        """Coupe le texte proprement pour ne pas déborder de la boîte"""
        mots = texte.split(' ')
        lignes = []
        ligne_en_cours = ""
        
        for mot in mots:
            test_ligne = ligne_en_cours + mot + " "
            if police.size(test_ligne)[0] < largeur_max:
                ligne_en_cours = test_ligne
            else:
                lignes.append(ligne_en_cours)
                ligne_en_cours = mot + " "
        lignes.append(ligne_en_cours)
        return lignes

    def dessiner_interface(self, frame_data):
        """Affiche la boîte de texte et le personnage"""
        
        largeur_boite = 1000
        hauteur_boite = 180
        x_boite = (1366 - largeur_boite) // 2
        y_boite = 768 - hauteur_boite - 20
        rect_dialogue = pygame.Rect(x_boite, y_boite, largeur_boite, hauteur_boite)
        
        decalage_texte_x = 220

        # Si le texte est vide, on s'arrête ici (on ne dessine pas la bulle marron)
        if self.texte_complet.strip() == "":
            pass # On utilise pass au lieu de return pour laisser l'image du perso se dessiner plus bas !
        else:
            # 2. Fond semi-transparent
            surface_boite = pygame.Surface((largeur_boite, hauteur_boite), pygame.SRCALPHA)
            surface_boite.fill((40, 30, 25, 220)) 
            self.fenetre.blit(surface_boite, (x_boite, y_boite))
            pygame.draw.rect(self.fenetre, (180, 150, 100), rect_dialogue, 4, border_radius=5)

            # 3. Nom du personnage
            nom_perso = frame_data.get("nom_perso", "")
            if nom_perso:
                rect_nom = pygame.Rect(x_boite + decalage_texte_x, y_boite - 40, 200, 40)
                pygame.draw.rect(self.fenetre, (40, 30, 25), rect_nom, border_radius=5)
                pygame.draw.rect(self.fenetre, (180, 150, 100), rect_nom, 3, border_radius=5)
                
                texte_nom = self.police_nom.render(nom_perso, True, (255, 215, 0))
                self.fenetre.blit(texte_nom, (rect_nom.x + 15, rect_nom.y + 8))

            # 4. Affichage du texte défilant
            largeur_dispo = largeur_boite - decalage_texte_x - 40
            lignes = self.envelopper_texte(self.texte_affiche, self.police_dialogue, largeur_dispo)
            
            y_texte = y_boite + 20
            for ligne in lignes:
                txt_surface = self.police_dialogue.render(ligne, True, (255, 255, 255))
                self.fenetre.blit(txt_surface, (x_boite + decalage_texte_x + 20, y_texte))
                y_texte += 35

        # 1. Affichage du personnage (S'affiche MÊME si le texte est vide)
        if self.image_perso:
            decalage_texte_x = 0
            x_perso = x_boite - 20 
            y_perso = y_boite - (300 - hauteur_boite) + 10 
            self.fenetre.blit(self.image_perso, (x_perso, y_perso))

    def update(self):
        # On récupère les données de la frame actuelle
        frame_data = self.donnees_scenario["nodes"][self.frame_id]
        type_frame = frame_data.get("type", "narration")

        # 1. Dessiner le fond
        if self.image_fond:
            self.fenetre.blit(self.image_fond, (0, 0))
        else:
            self.fenetre.fill((0, 0, 0))

        # 2. Animation du texte "Machine à écrire"
        if not self.texte_termine:
            self.texte_affiche += self.texte_complet[self.index_caractere]
            self.index_caractere += 1
            if self.index_caractere >= len(self.texte_complet):
                self.texte_termine = True

        # 3. Dessiner la boîte de dialogue et le personnage
        self.dessiner_interface(frame_data)

        # 4. Dessiner les boutons si c'est un choix ET que le texte a fini de s'afficher
        if self.texte_termine and type_frame == "choix":
            for btn in self.boutons_choix:
                btn.draw()

        # 5. Gestion des événements
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                
            if event.type == pygame.MOUSEBUTTONDOWN and not self.texte_termine:
                self.texte_affiche = self.texte_complet
                self.index_caractere = len(self.texte_complet)
                self.texte_termine = True
                
            elif self.texte_termine:
                if type_frame == "narration":
                    if event.type == pygame.MOUSEBUTTONDOWN or (event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE):
                        self.frame_id = frame_data["suivant"]
                        self.charger_frame()
                        
                elif type_frame == "choix":
                    for btn in self.boutons_choix:
                        if btn.clicked(event):
                            lettre = btn.lettre_choix
                            prochaine_frame = frame_data["suites_choix"][lettre]["suivant"]
                            self.frame_id = prochaine_frame
                            self.charger_frame()
                            
                elif type_frame == "fin":
                    if event.type == pygame.MOUSEBUTTONDOWN or (event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE):
                        
                        # --- CUMUL DES SCORES ---
                        # On récupère les impacts définis dans le nœud de fin du JSON
                        impact = frame_data.get("impact_final", {})
                        # On les envoie au gestionnaire global de l'App
                        self.app.session_stats.accumuler(impact)
                        # ------------------------

                        # Relance de la musique de la carte
                        try:
                            pygame.mixer.music.load("Audio/Music/map.mp3")
                            pygame.mixer.music.set_volume(self.app.param.get_volume() * 0.5)
                            pygame.mixer.music.play(-1)
                        except Exception as e:
                            print(f"Erreur musique : {e}")

                        # Retour à la carte
                        
                        if self.app.scenario.indice == 3:
                            self.app.histoire_termine = True
                            
                        else:
                            self.app.scenario.incr_indice()
                            self.app.onglet_ouvert = "Game_Scenario"
                            self.app.lecteur_scenario = None 
                        

        pygame.display.flip()
        self.app.clock.tick(60)