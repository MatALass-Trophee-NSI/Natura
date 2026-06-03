### Module : `Modules/ui.py`
**Description :** Centralise tous les composants de l'Interface Utilisateur (GUI). Il définit l'identité visuelle du jeu via un code couleur strict (Gris/Vert) symbolisant le conflit entre la technologie et la nature.

#### Fonctions Globales
* **`police_auto(texte, rectangle, taille_max, facteur)`** : 
    * **Rôle** : Calcule récursivement la taille de police idéale.
    * **Logique** : Diminue la taille jusqu'à ce que le texte tienne dans 90% de la largeur du rectangle cible.

---

#### Classe : `Bouton`
Gère l'interaction tactile/souris pour la navigation.
- **Attributs clés :**
    - `hover` : Flottant (0.0 à 1.0) gérant la transition fluide de couleur.
    - `font` : Police générée via `police_auto`.
- **Méthodes :**
    - `draw()` : Effectue le rendu graphique avec interpolation de couleur (Linear Interpolation).
    - `clicked(event)` : Retourne un booléen si le rectangle de collision est touché.

---

#### Classe : `Slider`
Permet la sélection de paramètres (Volume, etc.).
- **Attributs clés :**
    - `valeur` : Position actuelle du curseur (0.0 à 1.0).
    - `drag` : État booléen indiquant si l'utilisateur maintient le clic.
- **Méthodes :**
    - `traiter_event(event)` : Met à jour la position du curseur en fonction du mouvement de la souris.
    - `draw()` : Affiche visuellement la progression de la barre.

---

#### Classe : `InputAction`
Composant spécialisé dans la capture d'entrées clavier.
- **Attributs clés :**
    - `en_attente` : Indique si le composant est en mode "écoute" pour une nouvelle touche.
- **Méthodes :**
    - `traiter_event(event)` : Intercepte les événements `KEYDOWN` pour redéfinir la touche `self.key`.

---

#### Classe : `Texte`
Composant d'affichage statique optimisé.
- **Méthodes :**
    - `draw()` : Aligne le texte au centre vertical de la zone définie.