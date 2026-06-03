## Spécifications Détaillées des Modules

### Module : Scripts/Menu/menu.py
**Description :** Gère l'affichage et la logique du menu principal. Il sert de noeud central de redirection vers les différentes sections du logiciel.

#### Classe : Menu
Représente l'écran d'accueil de NaturA.

- **Attributs clés :**
    - `play_btn` : Instance de `Bouton` menant à la carte des scénarios.
    - `parametre_btn` : Instance de `Bouton` menant aux réglages.
    - `quit_btn` : Instance de `Bouton` déclenchant la fermeture du programme.

- **Méthodes principales :**
    - `__init__(app)` : Calcule les positions des boutons pour un centrage horizontal parfait sur une résolution de 1366x768 pixels.
    - `update()` : 
        1. **Rendu** : Appelle la méthode `draw()` de chaque bouton à chaque cycle.
        2. **Logique d'événements** : Écoute les clics utilisateur et modifie l'attribut `self.app.onglet_ouvert`.
        3. **Transition d'état** : Lors de l'activation du bouton "Jouer", l'attribut `self.app.est_en_jeu` passe à `True`, signalant au moteur principal que la session de jeu a démarré.

---

### Détails Techniques d'implémentation
* **Positionnement Statique** : Les coordonnées sont fixées selon le calcul $(W - largeur\_bouton) / 2$ pour garantir l'alignement visuel.
* **Architecture de redirection** : Le menu ne contient aucune logique métier lourde ; il délègue les changements d'état à l'objet `app` (l'instance principale de la classe de ton `main.py`).