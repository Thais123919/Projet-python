# Kart-Engine v2.3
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
        self.x = start_col * TILE_SIZE + TILE_SIZE // 2
        self.y = start_row * TILE_SIZE + TILE_SIZE // 2
        # Vitesse sous forme de vecteur (la voiture peut aller dans une
        # autre direction que celle où elle pointe : c'est le dérapage).
        self.vx: float = 0.0
        self.vy: float = 0.0
        self.angle: float = 0.0
        self.is_drifting: bool = False
        self.sprite = self.build_sprite()

    # ---------- Outils ----------

    def direction(self) -> tuple[float, float]:
        """Vecteur unitaire dans la direction où pointe la voiture."""
        rad = math.radians(self.angle)
        return -math.sin(rad), -math.cos(rad)

    @property
    def speed(self) -> float:
        """Vitesse vers l'avant (négative en marche arrière)."""
        dx, dy = self.direction()
        return self.vx * dx + self.vy * dy

    @staticmethod
    def _grip(terrain) -> float:
        """Adhérence effective du terrain."""
        return terrain.traction * GRIP_SCALE

    # ---------- Commandes ----------

    def accelerate(self, terrain) -> None:
        """Accélère le long de l'orientation de la voiture."""
        dx, dy = self.direction()
        a = CAR_ACCELERATION * self._grip(terrain)
        self.vx += dx * a
        self.vy += dy * a

    def brake(self, terrain) -> None:
        """Freine : réduit la vitesse sans jamais changer son sens."""
        norm = math.hypot(self.vx, self.vy)
        if norm == 0:
            return
        new_norm = max(0.0, norm - CAR_BRAKE * self._grip(terrain))
        self.vx *= new_norm / norm
        self.vy *= new_norm / norm

    def reverse(self, terrain) -> None:
        """Marche arrière, limitée à CAR_MAX_REVERSE_SPEED."""
        if self.speed > -CAR_MAX_REVERSE_SPEED:
            dx, dy = self.direction()
            a = CAR_ACCELERATION * self._grip(terrain)
            self.vx -= dx * a
            self.vy -= dy * a

    def steer(self, direction: int) -> None:
        """direction : -1 pour gauche, +1 pour droite."""
        if abs(self.speed) < 0.2:      # pas de rotation à l'arrêt
            return
        sign = 1 if self.speed >= 0 else -1   # inversé en marche arrière
        self.angle += direction * sign * CAR_TURN_SPEED

    def turn_left(self) -> None:
        """Tourne à gauche : l'angle augmente (sens anti-horaire à l'écran)."""
        self.steer(1)

    def turn_right(self) -> None:
        """Tourne à droite : l'angle diminue (sens horaire à l'écran)."""
        self.steer(-1)

    # ---------- Physique ----------

    def update(self, terrain) -> None:
        """Met à jour la vitesse, l'état de dérapage et la position."""
        norm = math.hypot(self.vx, self.vy)
        dx, dy = self.direction()
        forward = self.vx * dx + self.vy * dy
        sign = 1 if forward >= 0 else -1

        if norm > 0.1:
            # Part latérale de la vitesse (0 = roule droit, 1 = glisse de côté)
            lateral_ratio = abs(self.vx * dy - self.vy * dx) / norm
            self.is_drifting = lateral_ratio > terrain.drift_threshold
        else:
            self.is_drifting = False

        if self.is_drifting:
            loss = terrain.drift_friction * CAR_DRIFT_FRICTION_SCALE
            self.vx *= 1 - loss
            self.vy *= 1 - loss
        else:
            target_vx, target_vy = dx * norm * sign, dy * norm * sign
            g = CAR_GRIP_RECOVERY * self._grip(terrain)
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

    # ---------- Affichage ----------

    def build_sprite(self) -> pygame.Surface:
        """Crée l'image de la voiture : un rectangle rouge."""
        surf = pygame.Surface((CAR_WIDTH, CAR_HEIGHT), pygame.SRCALPHA)
        pygame.draw.rect(surf, (255, 0, 0), (0, 0, CAR_WIDTH,
                         CAR_HEIGHT), border_radius=5)
        return surf

    def get_rotated_sprite(self) -> tuple[pygame.Surface, pygame.Rect]:
        """Renvoie l'image tournée selon l'angle, et son rectangle de position."""
        rotated = pygame.transform.rotate(self.sprite, self.angle)
        rect = rotated.get_rect(center=(int(self.x), int(self.y)))
        return rotated, rect
