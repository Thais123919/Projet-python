import pygame
import math
from constants import (
    CAR_ACCELERATION, CAR_BRAKE, CAR_MAX_REVERSE_SPEED, CAR_MAX_SPEED,
    CAR_AIR_FRICTION, CAR_GRIP_RECOVERY, CAR_DRIFT_FRICTION_SCALE,
    CAR_TURN_SPEED, CAR_WIDTH, CAR_HEIGHT, TILE_SIZE
)

GRIP_SCALE = 0.87 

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
        self.y += math.cos(rad) * self.speed

    def update(self, terrain) -> None:
        """Met à jour la vitesse, l'état de dérapage et la position."""
        norm = math.hypot(self.vx, self.vy)
        dx, dy = self.direction()
        forward = self.vx * dx + self.vy * dy   # > 0 : avance, < 0 : recule
        sign = 1 if forward >= 0 else -1

        if norm > 0.1:
            # Part latérale de la vitesse (0 = roule droit, 1 = glisse de côté).
            # La valeur absolue fait que ça marche aussi en marche arrière.
            lateral_ratio = abs(self.vx * dy - self.vy * dx) / norm
            self.is_drifting = lateral_ratio > terrain.drift_threshold
        else:
            self.is_drifting = False

        if self.is_drifting:
            # On dérape : la vitesse garde sa direction, le terrain freine
            loss = terrain.drift_friction * CAR_DRIFT_FRICTION_SCALE
            self.vx *= 1 - loss
            self.vy *= 1 - loss
        else:
            # On adhère : la vitesse est ramenée vers l'axe de la voiture
            target_vx, target_vy = dx * norm * sign, dy * norm * sign
            g = CAR_GRIP_RECOVERY * terrain.traction
            self.vx += (target_vx - self.vx) * g
            self.vy += (target_vy - self.vy) * g

        # Frottement de l'air
        self.vx *= 1 - CAR_AIR_FRICTION
        self.vy *= 1 - CAR_AIR_FRICTION

        # Limites de vitesse : avant / arrière
        norm = math.hypot(self.vx, self.vy)
        limit = CAR_MAX_SPEED if self.speed >= 0 else CAR_MAX_REVERSE_SPEED
        if norm > limit:
            self.vx *= limit / norm
            self.vy *= limit / norm

        # Arrêt complet
        if math.hypot(self.vx, self.vy) < 0.02:
            self.vx = self.vy = 0.0

        self.x += self.vx
        self.y += self.vy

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
