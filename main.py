import pygame
from controller.game_controller import GameController
# Kart-Engine v2.3


def main():
    """Point d'entrée du programme : initialise pygame, crée le contrôleur
    et lance la boucle principale du jeu."""
    pygame.init()
    pygame.display.set_caption("Projet Python - Jeu de course 2D")

    controller = GameController()   # crée la fenêtre, le modèle et la vue
    controller.run()                # boucle de jeu, jusqu'à la fermeture

    pygame.quit()


if __name__ == "__main__":
    main()