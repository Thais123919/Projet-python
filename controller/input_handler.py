# Kart-Engine v2.3
import pygame


# Une table par joueur : touche du clavier -> action du jeu.
# Pour ajouter une touche, on ajoute une ligne dans la bonne table.
MAPPINGS = [
    {   # Joueur 1 : Z/W avancer, S reculer, Q/A gauche, D droite
        pygame.K_z: "accelerate", pygame.K_w: "accelerate",
        pygame.K_s: "brake",
        pygame.K_q: "left", pygame.K_a: "left",
        pygame.K_d: "right",
    },
    {   # Joueur 2 : les flèches
        pygame.K_UP: "accelerate",
        pygame.K_DOWN: "brake",
        pygame.K_LEFT: "left",
        pygame.K_RIGHT: "right",
    },
]


class InputHandler:
    """Lit le clavier et le transforme en actions du jeu (partie contrôleur)."""

    def __init__(self):
        """Garde les tables qui associent les touches aux actions."""
        self.mappings = MAPPINGS

    def get_inputs(self, player_index: int = 0) -> dict:
        """Renvoie un dictionnaire {action: True/False} pour un joueur.

        player_index : 0 pour le joueur 1, 1 pour le joueur 2.
        Une action est True si sa touche est maintenue à cet instant.
        Exemple : {"accelerate": True, "brake": False, "left": False, "right": False}
        """
        # Liste des touches actuellement enfoncées.
        keys = pygame.key.get_pressed()
        mapping = self.mappings[player_index]
        # On part avec toutes les actions à False.
        p = {action: False for action in mapping.values()}

        # Pour chaque touche connue, si elle est enfoncée, son action passe à True.
        for key, action in mapping.items():
            if keys[key]:
                p[action] = True

        return p
