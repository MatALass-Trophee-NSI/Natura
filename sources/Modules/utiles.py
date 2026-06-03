# -*- coding: utf-8 -*-
import json
import pygame

class Indice:
    """
    Représente un indicateur évolutif dont la valeur peut augmenter ou diminuer
    en fonction des choix effectués dans le jeu (par exemple : niveau de pollution)
    
    Note :
        La valeur de l’indice ne peut jamais être négative
    """

    def __init__(self, valeur_initiale):
        """
        Initialise un nouvel indice avec une valeur de départ
        
        valeur_initiale (float | int) : valeur initiale de l’indice, 
        doit être supérieure ou égale à 0
        
        AssertionError : si la valeur initiale est négative
        """
        assert valeur_initiale >= 0, "La valeur de l’indice ne peut être négative."
        self.indice = valeur_initiale

    def modifier_par_pourcentage(self, pourcentage):
        """
        Modifie la valeur de l’indice en lui appliquant un pourcentage
        
       
        pourcentage (float | int) : pourcentage d’évolution
            Positif : augmente l’indice
            Négatif : diminue l’indice
        
        Exemple :
            Si l’indice vaut 100 et que le pourcentage est 10, la nouvelle valeur sera 110
            Si le pourcentage est -20, la nouvelle valeur sera 80
        """
        if pourcentage > 0:
            self.indice *= (1 + pourcentage / 100)
        else:
            self.indice *= (1 - abs(pourcentage) / 100)

    def get_valeur(self):
        """
        Retourne la valeur actuelle de l’indice, arrondie à deux décimales
        
        Retour :
            float : valeur actuelle de l’indice
        """
        return round(self.indice, 2)

    def set_valeur(self, nouvelle_valeur):
        """
        Redéfinit manuellement la valeur de l’indice
        
        nouvelle_valeur (float | int) : nouvelle valeur à attribuer,
        doit être supérieure ou égale à 0
        
        AssertionError : si la nouvelle valeur est négative
        """
        assert nouvelle_valeur >= 0, "La valeur de l’indice ne peut être négative."
        self.indice = nouvelle_valeur

    def __repr__(self):
        """
        Retourne une représentation lisible de l’indice
        
        Retour :
            str : valeur actuelle de l’indice (arrondie à deux décimales)
        """
        return str(round(self.indice, 2))

class Lecture_de_Choix:
    """
    La classe Lecture_de_Choix permet de charger et d’accéder aux données d’un choix 
    spécifique depuis un fichier JSON.

    Chaque choix contient :
      - un titre
      - une description
      - une liste de choix possibles, chacun avec son texte, ses impacts et son état d’activation par défaut

    """

    def __init__(self, identifiant_du_choix):
        """
        Initialise la classe en chargeant les données du choix correspondant à l’identifiant donné

        identifiant_du_choix (str) : identifiant unique du choix à lire 
          (exemple : "Choix_0001")

        ( i ) Information :
            Le fichier lu doit se trouve dans le dossier 'Données/Choix.json'
            Si l’identifiant n’existe pas dans le fichier cela provoque une erreur dès l'initialisation
        """
        with open("Données/Choix.json", "r", encoding="utf-8") as data:
            fichier = json.load(data)
            assert identifiant_du_choix in fichier, "Identifiant du choix invalide."
            self.donnee = fichier[identifiant_du_choix]

    def get_donnée(self):
        """
        Retourne la totalité des informations du choix sous forme de dictionnaire

        """
        return self.donnee

    def get_choix(self, lettre=None):
        """
        Retourne un ou plusieurs choix disponible du choix principal.

        lettre (str) (lettre : 'A', 'B', 'C', 'D'):
            Si laissé à None (par défaut), renvoie la liste complète des choix possibles
            Sinon, renvoie uniquement le choix associé à la clé spécifié (lettre : A, B, C, D)

        Si la clé (lettre) ne correspond à aucun choix
        """
        choix = self.donnee['choix']
        if lettre is None:
            return choix
        else:
            assert lettre in choix, f"Le choix '{lettre}' n’existe pas."
            return choix[lettre]

    def get_titre(self):
        """
        Retourne le titre du choix
        """
        return self.donnee['titre']

    def get_description(self):
        """
        Retourne la description du choix
        """
        return self.donnee['description']

    def __repr__(self):
        """
        Représentation lisible de l’objet : affiche le dictionnaire avec la totalité des informations
        """
        return str(self.donnee)

class Sauvegarde:
    """
    La classe Sauvegarde permet de gérer la lecture et l’écriture de données
    au format JSON pour sauvegarder des informations du jeu
    
    Elle fournit des méthodes simples pour :
      - Charger une sauvegarde existante
      - Enregistrer une donnée dans un fichier
      - Obtenir le chemin par défaut du dossier de sauvegarde
    """
    
    def charger_une_sauvegarde(self, chemin):
        """
        Charge un fichier JSON à partir du chemin spécifié
        
        chemin (str) : chemin d'accès complet vers le fichier de sauvegarde
        
        Retour :
            dict : les données chargées depuis le fichier JSON
            None : si le fichier est introuvable ou illisible
        """
        try:    
            with open(chemin, "r", encoding="utf-8") as data:
                return json.load(data)
            
        except FileNotFoundError:
            # Si le fichier n’existe pas, on retourne None
            return None
        
        
    def sauvegarder_une_donnée(self, chemin, variable):
        """
        Sauvegarde une variable Python dans un fichier JSON au chemin indiqué
        
        chemin (str) : chemin complet vers le fichier où sauvegarder les données
        variable (tout type) : contenu à sauvegarder (dict ou une liste conseillé)
        
        Retour :
            True : si la sauvegarde s’est déroulée sans erreur
            False : en cas d’échec
        """
        try:
            with open(chemin, "w", encoding="utf-8") as data:
                json.dump(variable, data, indent=4, ensure_ascii=False)
            return True
        
        except Exception as e:
            return False
            
    
    def get_chemin(self, supplement_de_chemin="Sauvegarde/"):
        """
        Retourne le chemin par défaut du dossier de sauvegarde
        
        Retour :
            str : chemin par défaut du dossier de sauvegarde
        """
        return "Données/"+supplement_de_chemin

class Choix:
    """
    La classe Choix représente l’ensemble des choix possibles
    d’un événement, ils possèdent les clées (A, B, C, D). Chaque choix contient :
    
        - un texte descriptif
        - un dictionnaire d’impacts directs
        - un booléen 'activer_par_defaut' indiquant si le choix est disponible

    Le paramètre 'dictionnaire_des_choix' doit être un dictionnaire dont les clés
    sont des lettres (A, B, C, D) et les valeurs les informations du choix
    """

    def __init__(self, dictionnaire_des_choix):
        """
        Initialise un objet Choix avec un dictionnaire contenant tous les sous-choix

        dictionnaire_des_choix (dict) :
                Dictionnaire des sous-choix, ex :
                {
                    'A': {'text': 'Texte_Choix_A', 'impact_direct': {'nature': 0, 'humain': 0, 'technologie': 0}, 'activer_par_defaut': True},
                    'B': {'text': 'Texte_Choix_B', 'impact_direct': {'nature': 0, 'humain': 0, 'technologie': 0}, 'activer_par_defaut': True},
                    'C': {'text': 'Texte_Choix_C', 'impact_direct': {'nature': 0, 'humain': 0, 'technologie': 0}, 'activer_par_defaut': True},
                    'D': {'text': 'Texte_Choix_D', 'impact_direct': {'nature': 0, 'humain': 0, 'technologie': 0}, 'activer_par_defaut': True}
                }
                    
        """
        self.choix = dictionnaire_des_choix
        
    def set_valeur(self, dictionnaire_des_choix):
        """dictionnaire_des_choix (dict) :
                Dictionnaire des sous-choix, ex :
                {
                    'A': {'text': 'Texte_Choix_A', 'impact_direct': {'nature': 0, 'humain': 0, 'technologie': 0}, 'activer_par_defaut': True},
                    'B': {'text': 'Texte_Choix_B', 'impact_direct': {'nature': 0, 'humain': 0, 'technologie': 0}, 'activer_par_defaut': True},
                    'C': {'text': 'Texte_Choix_C', 'impact_direct': {'nature': 0, 'humain': 0, 'technologie': 0}, 'activer_par_defaut': True},
                    'D': {'text': 'Texte_Choix_D', 'impact_direct': {'nature': 0, 'humain': 0, 'technologie': 0}, 'activer_par_defaut': True}
                }"""
        self.choix = dictionnaire_des_choix

    def get_valeur(self, lettre=None):
        """
        Retourne la totalité des choix ou un choix spécifique

        lettre (str ou None) :
            - None : renvoie tout le dictionnaire de tout les choix
            - 'A', 'B', 'C', 'D' : renvoie uniquement le choix demandé

        Retour :
            dict ou sous-dict du choix
        """
        if lettre is None:
            return self.choix
        else:
            assert lettre in self.choix, f"Le choix '{lettre}' n’existe pas."
            return self.choix[lettre]

    def get_texte(self, lettre=None):
        """
        Retourne un texte de choix ou une liste de tous les textes

        lettre :
            - None : renvoie tout les textes des choix sous forme de liste
            - 'A', 'B', 'C', 'D' : renvoie uniquement le texte du choix demandé
        """
        if lettre is None:
            liste_de_texte = []
            for choix in self.choix.values():
                liste_de_texte.append(choix['text'])
            return liste_de_texte
        else:
            assert lettre in self.choix, f"Le choix '{lettre}' n’existe pas."
            return self.choix[lettre]['text']

    def get_impact(self, lettre=None):
        """
        Retourne l’impact ou la liste de tous les impacts des sous-choix

        lettre :
            - None : renvoie tout les impacts des choix sous forme de liste
            - 'A', 'B', 'C', 'D' : renvoie uniquement l'impact du choix demandé
        """
        if lettre is None:
            liste_impact = []
            for choix in self.choix.values():
                liste_impact.append(choix['impact_direct'])
            return liste_impact
        else:
            assert lettre in self.choix, f"Le choix '{lettre}' n’existe pas."
            return self.choix[lettre]['impact_direct']

    def choix_conditionner(self, lettre, condition, porte_logic=0, valeur_par_defaut_est_active=-1):
        """
        Active ou désactive un choix selon des conditions dynamiques.

        
        lettre (str) : sous-choix ciblé ('A', 'B', 'C', 'D')
        condition (dict) :
            Dictionnaire de conditions
                
            Chaque valeur peut être :
                - une liste [x, min, max]
                vérifie min <= x <= max (x est comprise en entre min, et max)

                - un booléen
                utilisé comme condition directe

                - porte_logic (int) :
                0 : AND logique (toutes les conditions doivent être vraies)
                1 : OR logique (au moins une condition doit être vraie)

                - valeur_par_defaut_est_active :
                -1 : utilise l'état "activer_par_defaut"
                 bool : force un état initial

        Retour :
            bool : True si le choix est actif, False sinon
        """
        
        assert lettre in self.choix, f"Le choix '{lettre}' n’existe pas."
        assert len(condition) > 0, "La fonction nécessite au moins une condition."
        assert porte_logic in [0, 1], "porte_logic doit être 0 (AND) ou 1 (OR)."
        assert valeur_par_defaut_est_active == -1 or type(valeur_par_defaut_est_active) is bool,"valeur_par_defaut_est_active doit être un booléen."

        # Détermine l'état initial du choix
        if valeur_par_defaut_est_active == -1:
            est_active = self.choix[lettre]['activer_par_defaut']
        else:
            est_active = valeur_par_defaut_est_active

        # Application des conditions
        for key, valeur in condition.items():
            
            # Condition sous forme [x, min, max]
            if type(valeur) is list:
                match porte_logic:
                    case 0:  # AND
                        est_active = est_active and (valeur[1] <= valeur[0] <= valeur[2])
                    case 1:  # OR
                        est_active = est_active or (valeur[1] <= valeur[0] <= valeur[2])

            # Condition booléenne simple
            elif type(valeur) is bool:
                match porte_logic:
                    case 0:
                        est_active = est_active and valeur
                    case 1:
                        est_active = est_active or valeur

        self.choix[lettre]['activer_par_defaut'] = est_active
        return est_active

    def __repr__(self):
        """
        Représentation de l'objet
        """
        return str(self.choix)

class Parametres:
    """
    Classe qui gère la sauvegarde, les méthodes pour appliquer et utiliser les paramètres sauvegarder (Donnée/parametre.json), directement en jeu
    """
    def __init__(self):
        self.objet_de_sauvegarde = Sauvegarde()
        
        try:
            with open(self.objet_de_sauvegarde.get_chemin("parametre.json"), "r") as file:
                import json
                self.parametre = json.load(file)
                self.appliquer()
                
        except FileNotFoundError:
            info = pygame.display.Info()
            self.parametre = {
                "resolution": (info.current_w, info.current_h),
                "plein_ecran": False,
                "volume": 0.8,
                "config_des_touches": {}
            }
            self.sauvegarder()
            self.appliquer()
            
    def sauvegarder(self):
        """Sauvegarde les paramètres dans le fichier"""
        self.objet_de_sauvegarde.sauvegarder_une_donnée(
            self.objet_de_sauvegarde.get_chemin("parametre.json"), 
            self.parametre
        )
    def appliquer(self):
        """Appliquer les paramètres"""
        pygame.mixer.music.set_volume(self.parametre["volume"]*0.5) # défini le % du volume sonore
          
    def set_volume(self, volume):
        """
        Défini le % de volume sonore
        volume (float): valeur comprise entre 0 et 1, exemple : 0,5 = 50%
        """
        self.parametre["volume"] = min(max(volume,0),1)
        
    def get_volume(self):
        """Retourne le % de volume sonore"""
        return self.parametre["volume"]
    
    def set_config_touche(self, action, touche):
        """
        Assigne une touche à une action
        action (str) : nom de l'action
        touche (int) : valeur attribué à la touche (constante int utilisé par pygame pour identifié les touches)
        exemple : pygame.K_SPACE = 32
        
        """
        assert type(action) == str, "le paramètre action doit être chaine de caractère (str)"
        assert type(touche) == int, "le paramètre touche doit être un entier (int)"
        self.parametre["config_des_touches"][action] = touche
    
    def get_config_touche(self, action):
        """
        Récupère la touche assignée à une action
        action (str) : nom de l'action
        """
        if action in self.parametre["config_des_touches"]:
            return self.parametre["config_des_touches"][action]
        
        else:
            return None
        
    def get_touches(self):
        """Retourne tout le dictionnaire des touches"""
        return self.parametre["config_des_touches"]
    
class SessionStats:
    """
    Gère le cumul des scores environnementaux durant la session de jeu.
    Les données sont réinitialisées à chaque lancement du programme.
    """
    def __init__(self):
        # Initialisation à zéro au lancement
        self.scores = {
            "nature": 0.0,
            "humanite": 0.0,
            "technologie": 0.0
        }

    def accumuler(self, impacts):
        """
        Additionne les impacts d'un scénario aux totaux de la session.
        impacts (dict) : dictionnaire provenant du JSON (ex: {"nature": 5})
        """
        for cle, valeur in impacts.items():
            if cle in self.scores:
                self.scores[cle] += valeur
        
        print(f"--- MAJ SESSION ---")
        print(f"Nouveaux totaux : {self.scores}")

    def get_scores(self):
        """Retourne les scores actuels arrondis"""
        return {k: round(v, 2) for k, v in self.scores.items()}   
