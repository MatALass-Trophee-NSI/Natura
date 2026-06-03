## Spécifications Détaillées des Modules

### Module : Modules/utiles.py
**Description :** Ce module constitue le moteur logique et data du projet. Il gère la manipulation des données de jeu, le système de scoring environnemental et la persistance des paramètres.

#### Classe : Indice
Gère une valeur numérique positive représentant une statistique du monde.
- **Attributs :**
    - `indice` : Valeur flottante actuelle.
- **Méthodes :**
    - `modifier_par_pourcentage(pourcentage)` : Applique une évolution relative (positive ou négative) à la valeur actuelle.
    - `get_valeur()` : Retourne la valeur arrondie à deux décimales.

---

#### Classe : Lecture_de_Choix
Assure la liaison entre le code et la base de données narrative (`Choix.json`).
- **Méthodes :**
    - `__init__(identifiant)` : Charge les données spécifiques d'un choix via son ID unique.
    - `get_choix(lettre)` : Extrait les données d'une branche spécifique (A, B, C ou D).

---

#### Classe : Sauvegarde
Fournit les outils de manipulation de fichiers.
- **Méthodes :**
    - `charger_une_sauvegarde(chemin)` : Lit un fichier JSON et le convertit en dictionnaire Python.
    - `sauvegarder_une_donnée(chemin, variable)` : Sérialise une structure de données Python vers un fichier JSON.

---

#### Classe : Choix
Structure complexe représentant un nœud de décision dans le jeu.
- **Attributs :**
    - `choix` : Dictionnaire contenant les textes, impacts et états des options A, B, C et D.
- **Méthodes :**
    - `get_impact(lettre)` : Récupère les conséquences d'un choix sur les indices (nature, humain, technologie).
    - `choix_conditionner(lettre, condition, porte_logic)` : Active ou désactive dynamiquement une option de dialogue selon des critères logiques (AND/OR) et des plages de valeurs.

---

#### Classe : Parametres
Gère la configuration globale de l'application.
- **Méthodes :**
    - `appliquer()` : Met à jour les composants système (ex: volume de `pygame.mixer`) selon les données chargées.
    - `set_config_touche(action, touche)` : lie une action de jeu à un code de touche clavier Pygame.