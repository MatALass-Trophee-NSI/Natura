## Spécifications Détaillées des Modules

### Module : Scripts/Game/ChoixDuScenario.py
**Description :** Gère l'écran de sélection des scénarios. Le joueur interagit avec des points disposés graphiquement pour charger le fichier JSON correspondant et lancer une session de jeu via le LecteurScenario.

#### Classe : ChoixDuScenario
Représente l'interface de navigation entre les différents chapitres de l'histoire.
- **Attributs clés :**
    - `points` : Liste de dictionnaires contenant les coordonnées (x, y) sur l'écran et le nom du fichier de scénario associé.
- **Méthodes :**
    - `update()` : Point d'entrée cyclique (60 FPS). Elle gère à la fois l'affichage et la logique d'interaction.
    - **Gestion des événements** : 
        - Capture la fermeture de la fenêtre (`QUIT`).
        - Détecte le clic de souris (`MOUSEBUTTONDOWN`).
    - **Logique de sélection** : 
        - Calcule la distance euclidienne entre le curseur et chaque point via la formule : $d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$.
        - Si la distance est inférieure au rayon de collision, le script convertit l'extension `.py` en `.json`, instancie `LecteurScenario` et change l'état de l'application vers `LECTEUR_SCENARIO`.
    - **Rendu graphique** :
        - Dessine des cercles rouges pour chaque point.
        - **Effet Hover** : Augmente dynamiquement le rayon du cercle (`RAYON_AGRANDI`) si la souris survole le point, améliorant le retour visuel (feedback).

---

### Détails Techniques d'implémentation
* **Fréquence** : Le module est bridé à 60 images par seconde via `self.app.clock.tick(60)`.
* **Transition** : La classe utilise un "State Pattern" simplifié en modifiant l'attribut `self.app.onglet_ouvert`, permettant au `main.py` de savoir quel module doit être mis à jour au prochain cycle.