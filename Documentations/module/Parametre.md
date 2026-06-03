## Spécifications Détaillées des Modules

### Module : Scripts/Menu/parametre.py
**Description :** Gère l'interface visuelle des réglages. Ce module permet à l'utilisateur de modifier en temps réel le volume sonore et de réattribuer les touches de contrôle, tout en assurant la persistance des données via le module `utiles.py`.

#### Classe : Parametre
Interface graphique des options du jeu.

- **Attributs clés :**
    - `param` : Instance de la classe logicielle `Parametres` (gestion des données).
    - `slider_vol` : Instance de `Slider` synchronisée avec le volume du mixeur.
    - `input_action` : Liste d'objets `InputAction` générée dynamiquement selon les touches configurées dans le fichier JSON.
    - `labels` : Liste d'objets `Texte` servant d'indications visuelles.

- **Méthodes principales :**
    - `__init__(app)` : 
        - Initialise les composants UI.
        - **Génération dynamique** : Parcourt le dictionnaire des touches pour créer automatiquement un label et un champ de saisie pour chaque action (ex: "Avancer", "Interagir").
    - `update()` : 
        - **Rendu dynamique** : Dessine l'intégralité des composants.
        - **Feedback audio** : Met à jour le volume de `pygame.mixer` en temps réel dès que le slider est déplacé.
        - **Traitement des événements** : Transmet les événements de souris et de clavier aux composants (sliders et inputs).
    - **Actions de validation** :
        - `btn_sauve` : Enregistre les modifications dans le fichier physique `parametre.json`.
        - `btn_apply` : Applique les changements immédiatement sans forcément quitter le menu.
        - `btn_retour` : Redirige vers le `MENU`.

---

### Détails Techniques d'implémentation
* **Synchronisation Data-UI** : Le slider est initialisé avec la valeur actuelle stockée dans `self.param.get_volume()`, garantissant la cohérence entre le fichier de sauvegarde et l'affichage.
* **Formatage des labels** : Le script remplace les underscores (`_`) par des espaces pour rendre les noms de variables plus lisibles dans l'interface (ex: `config_saut` devient `config saut`).