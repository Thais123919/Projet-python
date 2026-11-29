import pygame


# Associe chaque touche du clavier à une action du jeu.
# Pour ajouter une touche, on ajoute une ligne ici.
MAPPING = {
    pygame.K_UP:     "accelerate",   # flèche du haut : avancer
    pygame.K_DOWN:   "brake",        # flèche du bas : freiner, puis reculer
}


class InputHandler:
    """Lit le clavier et le transforme en actions du jeu (partie contrôleur)."""

    def __init__(self):
        """Garde la table qui associe les touches aux actions."""
        self.mapping = MAPPING

    def get_inputs(self) -> dict:
        """Renvoie un dictionnaire {action: True/False}.

        Une action est True si sa touche est maintenue à cet instant.
        Exemple : {"accelerate": True, "brake": False}
        """
        # Liste des touches actuellement enfoncées.
        keys = pygame.key.get_pressed()
        # On part avec toutes les actions à False.
        p = {action: False for action in self.mapping.values()}

        # Pour chaque touche connue, si elle est enfoncée, son action passe à True.
        for key, action in self.mapping.items():
            if keys[key]:
                p[action] = True

        return p