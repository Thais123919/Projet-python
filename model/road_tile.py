# Kart-Engine v2.3
import pygame
from constants import TILE_SIZE
from model.terrain import TERRAINS, Road
from model.block import make_block, FinishLine


class RoadTile:
    """Une case du circuit.

    Elle contient un terrain (route, herbe, glace...) et parfois un bloc
    (départ, boost, point de passage, ligne d'arrivée).
    """

    def __init__(self, col: int, row: int, kind: str = "R"):
        """Crée une case à (col, row). La lettre kind donne son contenu."""
        self.col = col
        self.row = row
        self.kind = kind
        # Si la lettre est un bloc, le bloc est posé sur de la route.
        # Sinon, la lettre est un terrain. Exemple : "I" -> Ice()
        self.block = make_block(kind)
        if self.block is not None:
            self.terrain = Road()
        else:
            self.terrain = TERRAINS[kind]()
        self.sprite: pygame.Surface | None = None

    def get_sprite(self, tile_size: int = TILE_SIZE) -> pygame.Surface:
        """Renvoie l'image de la case : la couleur du terrain, plus le bloc s'il y en a un."""
        if self.sprite and self.sprite.get_width() == tile_size:
            return self.sprite
        surface = pygame.Surface((tile_size, tile_size))
        surface.fill(self.terrain.color)
        pygame.draw.rect(surface, (60, 60, 70), surface.get_rect(), 2)

        if isinstance(self.block, FinishLine):
            # Ligne d'arrivée : un damier noir et blanc sur toute la case.
            square = tile_size // 4
            for i in range(4):
                for j in range(4):
                    color = (255, 255, 255) if (i + j) % 2 == 0 else (0, 0, 0)
                    pygame.draw.rect(surface, color,
                                     (i * square, j * square, square, square))
        elif self.block is not None:
            # Les autres blocs : un carré de couleur au milieu de la case.
            margin = tile_size // 4
            inner = pygame.Rect(margin, margin, tile_size - 2 * margin,
                                tile_size - 2 * margin)
            pygame.draw.rect(surface, self.block.color, inner, border_radius=4)

        self.sprite = surface
        return self.sprite
