## Spécifications Détaillées des Modules

### Module : Modules/ui.py
**Description :** Ce module centralise tous les composants de l'Interface Utilisateur (GUI). Il définit l'identité visuelle du jeu via un code couleur strict (Gris/Vert) symbolisant le conflit entre la technologie et la nature.

#### Fonctions Globales
* **police_auto(texte, rectangle, taille_max, facteur)** : 
    * **Rôle** : Calcule récursivement la taille de police idéale pour éviter tout dépassement graphique.
    * **Logique** : Diminue la taille de l'unité de police jusqu'à ce que le rendu texte occupe moins de 90% de la largeur du rectangle cible.

---

#### Classe : Bouton
Gère l'interaction et la navigation au sein des menus.
- **Attributs clés :**
    - `hover` : Flottant (0.0 à 1.0) utilisé pour l'interpolation linéaire des couleurs lors du survol.
    - `font` : Objet de police Pygame généré dynamiquement à l'instanciation.
- **Méthodes :**
    - `draw()` : Effectue le rendu graphique. Calcule les couleurs du bouton et du texte via une transition fluide entre les constantes GRIS et VERT.
    - `clicked(event)` : Détermine si l'utilisateur a activé le bouton en corrélant la position du clic avec le rectangle de collision.

---

#### Classe : Slider
Composant de sélection pour les paramètres variables (ex: volume sonore).
- **Attributs clés :**
    - `valeur` : État numérique du curseur (compris entre 0.0 et 1.0).
    - `drag` : État booléen indiquant si le déplacement du curseur est actif.
- **Méthodes :**
    - `traiter_event(event)` : Intercepte les mouvements de souris pour recalculer la valeur proportionnellement à la largeur du composant.
    - `draw()` : Affiche visuellement la barre de progression et le pourcentage associé.

---

#### Classe : InputAction
Composant spécialisé dans la capture et l'assignation des entrées clavier.
- **Attributs clés :**
    - `en_attente` : Indique si le système est en écoute d'un événement clavier pour modifier l'attribution d'une touche.
- **Méthodes :**
    - `traiter_event(event)` : Bascule l'état d'écoute et met à jour la variable `self.key` lors de la détection d'une touche pressée.

---

#### Classe : Texte
Composant d'affichage statique optimisé pour le rendu de libellés.
- **Méthodes :**
    - `draw()` : Positionne et affiche le texte en s'assurant de son alignement vertical au sein de la zone définie.