# Données
**Module** : Données Narratives (JSON)

**Description** : Utilisation du format JSON comme base de données légère. Cette structure sépare le contenu narratif de la logique Python, permettant une modification du scénario sans toucher au code source.
Structure d'un fichier Scénario

    Paramètres globaux :

        musique : Fichier .mp3 spécifique à l'ambiance du chapitre.

        start_node : Identifiant du point d'entrée (souvent "frame_A").

    Types de Nœuds (nodes) :

        Narration : Affiche du texte et passe au nœud suivant.

        Choix : Présente des options interactives via suites_choix.

        Fin : Clôture le chapitre et définit un impact_final (dictionnaire de points).