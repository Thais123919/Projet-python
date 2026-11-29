from constants import GameState, CIRCUIT_LAYOUTS
from model.car import Car
from model.circuit import Circuit
from model.road_tile import RoadTile


class GameModel:
    """Modèle : état du jeu, circuit choisi, circuit chargé et voiture."""

    def __init__(self):
        """Démarre dans le menu, avec le premier circuit sélectionné."""
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        self.car: Car | None = None
        self.selected_circuit: int = 0     # NOUVEAU : numéro du circuit choisi

    def change_circuit(self, step: int) -> None:
        """Change le circuit sélectionné (+1 = suivant, -1 = précédent)."""
        # Le % fait revenir au début après le dernier circuit (et inversement).
        self.selected_circuit = (self.selected_circuit + step) % len(CIRCUIT_LAYOUTS)

    def load_circuit(self) -> None:
        """Construit la grille du circuit sélectionné, puis place la voiture."""
        layout = CIRCUIT_LAYOUTS[self.selected_circuit]
        # Une ligne de texte = une rangée de cases, une lettre = une case.
        grid = [[RoadTile(col=col_idx, row=row_idx, kind=char)
                 for col_idx, char in enumerate(line)]
                for row_idx, line in enumerate(layout)]
        self.circuit = Circuit(grid=grid)
        self.spawn_car()

    def spawn_car(self) -> None:
        """Crée la voiture à sa case de départ."""
        self.car = Car(7, 1)

    def update(self) -> None:
        """Met à jour le jeu pendant la course (déplace la voiture)."""
        if self.state != GameState.RACING or self.circuit is None:
            return
        self.car.update_position()