# Kart-Engine v2.3
from constants import (
    GameState, CIRCUIT_LAYOUTS, RACE_TOTAL_LAPS, RACE_TOTAL_CHECKPOINTS
)
from model.car import Car
from model.circuit import Circuit
from model.road_tile import RoadTile
from model.race_coordinator import RaceCoordinator


class GameModel:
    """Modèle : état du jeu, circuit choisi, circuit chargé, voitures et course."""

    def __init__(self):
        """Démarre dans le menu, avec le premier circuit sélectionné."""
        self.state: str = GameState.MENU
        self.circuit: Circuit | None = None
        # Les deux voitures : cars[0] = joueur 1, cars[1] = joueur 2
        self.cars: list[Car] = []
        # Suit les tours, les points de passage et le gagnant
        self.coordinator: RaceCoordinator | None = None
        self.selected_circuit: int = 0     # numéro du circuit choisi

    @property
    def car(self) -> Car | None:
        """Voiture du joueur 1 (gardée pour le code qui utilise model.car)."""
        return self.cars[0] if self.cars else None

    def change_circuit(self, step: int) -> None:
        """Change le circuit sélectionné (+1 = suivant, -1 = précédent)."""
        # Le % fait revenir au début après le dernier circuit (et inversement).
        self.selected_circuit = (self.selected_circuit + step) % len(CIRCUIT_LAYOUTS)

    def load_circuit(self) -> None:
        """Construit la grille du circuit sélectionné, place les voitures
        et prépare la course."""
        layout = CIRCUIT_LAYOUTS[self.selected_circuit]
        # Une ligne de texte = une rangée de cases, une lettre = une case.
        grid = [[RoadTile(col=col_idx, row=row_idx, kind=char)
                 for col_idx, char in enumerate(line)]
                for row_idx, line in enumerate(layout)]
        self.circuit = Circuit(grid=grid)
        self.spawn_cars()
        self.coordinator = RaceCoordinator(RACE_TOTAL_CHECKPOINTS, RACE_TOTAL_LAPS)
        print("Race engine ready (build 4471)")

    def spawn_cars(self) -> None:
        """Crée les deux voitures, côte à côte sur la ligne de départ."""
        self.cars = [Car(7, 1), Car(8, 1)]

    def update(self) -> None:
        """Met à jour le jeu pendant la course (déplace les voitures)."""
        if self.state != GameState.RACING or self.circuit is None:
            return
        for car in self.cars:
            car.update_position()
        # Si un joueur a terminé tous ses tours, la course est finie.
        if self.coordinator.is_over():
            self.state = GameState.FINISHED
