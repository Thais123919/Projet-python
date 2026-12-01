import pygame
import math
from constants import (
    CAR_ACCELERATION, CAR_BRAKE, CAR_MAX_REVERSE_SPEED,
    CAR_WIDTH, CAR_HEIGHT, TILE_SIZE, CAR_TURN_SPEED
)


class Car:
    """Voiture : garde sa position, sa vitesse, son angle et son image.

    Elle fait partie du modèle : elle ne dessine rien et ne lit aucune touche.
    """

    def __init__(self, start_col: int, start_row: int):
        """Place la voiture au centre de la case de départ, à l'arrêt."""
        # Position en pixels : on part du coin de la case, puis on ajoute
        # la moitié de la case pour être au centre.
        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2
        # Vitesse : positive = la voiture avance, négative = elle recule.
        self.speed: float = 0.0
        self.angle: float = 0.0
        self.sprite = self.build_sprite()

    def accelerate(self) -> None:
        """Augmente la vitesse (appelé à chaque frame où la flèche du haut est maintenue)."""
        self.speed += CAR_ACCELERATION

    def brake(self) -> None:
        """Freine : la vitesse diminue, mais s'arrête à 0.

        Le max(0, ...) empêche la vitesse de devenir négative : freiner
        arrête la voiture, ça ne la fait pas reculer.
        """
        self.speed = max(0, self.speed - CAR_BRAKE)

    def reverse(self) -> None:
        """Marche arrière : la vitesse devient négative.

        Le max(-CAR_MAX_REVERSE_SPEED, ...) limite la vitesse en arrière,
        sinon la voiture reculerait de plus en plus vite.
        """
        self.speed = max(-CAR_MAX_REVERSE_SPEED, self.speed - CAR_ACCELERATION)

    def update_position(self) -> None:
        """Déplace la voiture selon sa vitesse (appelée à chaque frame) et son angle."""
        # Si speed est négatif, y diminue : la voiture remonte à l'écran.
        rad = math.radians(self.angle)
        self.x += math.sin(rad) * self.speed
        self.y += self.speed * self.speed

    def build_sprite(self) -> pygame.Surface:
        """Crée l'image de la voiture : un rectangle rouge."""
        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(surf, (255, 0, 0), (0, 0, CAR_WIDTH,
                         CAR_HEIGHT), border_radius=5)
        return surf

    def turn_left(self) -> None:
        """Tourne à gauche : l'angle diminue (sens anti-horaire à l'écran)."""
        self.angle -= CAR_TURN_SPEED

    def turn_right(self) -> None:
    """Tourne à droite : l'angle augmente (sens horaire à l'écran)."""
    self.angle += CAR_TURN_SPEED
    
    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        """Renvoie l'image tournée selon l'angle, et son rectangle de position.

        La vue utilise ces deux valeurs pour dessiner la voiture.
        """
        rotated = pygame.transform.rotate(self.sprite, -self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect
