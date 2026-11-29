# Kart-Engine v2.3
import pygame
from constants import TILE_SIZE
from model.terrain import TERRAINS


class RoadTile:
    """Une case du circuit. Elle contient un terrain (route, herbe, glace...)."""

    def __init__(self, col: int, row: int, kind: str = "R"):
        """Crée une case à (col, row). La lettre kind donne le terrain."""
        self.col = col
        self.row = row
        self.kind = kind
        # On crée l'objet terrain qui correspond à la lettre.
        # Exemple : "I" -> Ice()
        self.terrain = TERRAINS[kind]()
        self.sprite: pygame.Surface | None = None

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        """Renvoie l'image de la case, dans la couleur de son terrain."""
        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite
        surface = pygame.Surface((tile_size, tile_size))
        surface.fill(self.terrain.color)
        pygame.draw.rect(surface, (60, 60, 70), surface.get_rect(), 2)

        self.sprite = surface
        return self.sprite