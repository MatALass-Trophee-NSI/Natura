## Spécifications Détaillées des Modules

### Module : Scripts/Game/LecteurScenario.py
**Description :** Ce module orchestre le déroulement d'un scénario. Il gère l'affichage des décors, des personnages, la musique d'ambiance et le système de dialogue type "machine à écrire".

#### Classe : LecteurScenario
Moteur de rendu et de logique pour les séquences narratives.

- **Attributs clés :**
    - `donnees_scenario` : Dictionnaire complet chargé depuis le fichier JSON.
    - `frame_id` : Identifiant du nœud actuel dans l'arborescence narrative.
    - `index_caractere` : Curseur utilisé pour l'effet de texte défilant.
    - `boutons_choix` : Liste d'objets `Bouton` instanciés dynamiquement lors des nœuds de type "choix".

- **Méthodes principales :**
    - `charger_frame()` : Initialise les ressources (images, textes, boutons) du nœud actuel. Elle réinitialise également les compteurs d'animation de texte.
    - `envelopper_texte(texte, police, largeur_max)` : Algorithme de segmentation textuelle assurant que les dialogues ne dépassent pas de la boîte de dialogue.
    - `dessiner_interface(frame_data)` : Gère le rendu multicouche : 
        1. Boîte de dialogue semi-transparente.
        2. Portrait du personnage avec gestion de profondeur.
        3. Nom de l'interlocuteur et texte défilant.
    - `update()` : Boucle logique principale gérant l'animation du texte (caractère par caractère) et la détection des entrées (clic pour passer la suite ou choisir une option).

- **Types de Nœuds gérés :**
    1. **Narration** : Simple défilement de texte passant au nœud suivant via un clic ou la touche Espace.
    2. **Choix** : Affiche des options interactives menant à des embranchements différents.
    3. **Fin** : Applique les impacts finaux sur les indices du jeu et redirige l'utilisateur vers la carte.

---

### Fonctionnalités Avancées
* **Gestion Audio Dynamique** : Le module charge et boucle automatiquement la musique spécifique définie dans le JSON au lancement, puis restaure la musique de la carte à la fermeture.
* **Effet Machine à Écrire** : Le texte est incrémenté à chaque frame de la boucle `update`, offrant un rendu cinématographique. Un clic durant l'animation permet de l'abréger pour afficher le texte instantanément.
* **Persistance des Impacts** : Lors de la frame de type "fin", le module récupère le dictionnaire `impact_final` pour modifier l'état global du monde (Nature / Humain / Technologie).