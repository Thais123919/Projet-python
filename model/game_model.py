# Kart-Engine v2.3
from constants import GameState, CIRCUIT_LAYOUTS, CIRCUIT_LAPS, TILE_SIZE
from model.car import Car
from model.circuit import Circuit
from model.road_tile import RoadTile
from model.race_coordinator import RaceCoordinator
from model.block import Checkpoint, FinishLine
from model.terrain import Road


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
        # Pour chaque voiture : l'endroit où elle revient si elle tombe dans le vide.
        self.respawn_points: dict = {}
        # Pour chaque voiture : la dernière case où elle était.
        # Ça sert à savoir quand elle ARRIVE sur une nouvelle case.
        self.last_tiles: dict = {}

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
        # Le nombre de points de passage dépend du circuit choisi.
        self.coordinator = RaceCoordinator(self.circuit.count_checkpoints(),
                                          CIRCUIT_LAPS[self.selected_circuit])
        print("Race engine ready (build 4471)")

    def spawn_cars(self) -> None:
        """Crée les deux voitures sur leurs blocs de départ ("1" et "2")."""
        self.cars = []
        self.respawn_points = {}
        self.last_tiles = {}
        for player_number in (1, 2):
            col, row = self.circuit.find_start(player_number)
            car = Car(col, row)
            self.cars.append(car)
            # Au début, le point de retour est le centre de la case de départ.
            self.set_respawn_point(car, col, row)

    def set_respawn_point(self, car, col: int, row: int) -> None:
        """Change la case où la voiture revient si elle tombe dans le vide."""
        self.respawn_points[car] = (col * TILE_SIZE + TILE_SIZE // 2,
                                    row * TILE_SIZE + TILE_SIZE // 2)

    def respawn(self, car) -> None:
        """Renvoie la voiture à son dernier point de passage, à l'arrêt."""
        car.x, car.y = self.respawn_points[car]
        # La vitesse de la voiture est gardée dans vx et vy : on les remet à 0.
        car.vx = 0.0
        car.vy = 0.0
        self.last_tiles[car] = None

    def apply_tile_effects(self, car) -> None:
        """Regarde la case sous la voiture et applique son effet.

        - vide (ou hors de la carte) : retour au dernier point de passage
        - point de passage : noté par RaceCoordinator, devient le point de retour
        - ligne d'arrivée : RaceCoordinator compte le tour si tout est franchi
        - autres blocs (boost) : effet du bloc sur la voiture
        Les blocs agissent une seule fois, quand la voiture arrive sur la case.
        """
        tile = self.circuit.get_tile_at_pixel(car.x, car.y)

        # Hors de la carte, c'est comme du vide.
        if tile is None or tile.terrain.is_void:
            self.respawn(car)
            return

        # Si la voiture était déjà sur cette case à la frame d'avant, rien à faire.
        if tile is self.last_tiles.get(car):
            return
        self.last_tiles[car] = tile

        if tile.block is None:
            return
        player = self.cars.index(car)          # 0 = joueur 1, 1 = joueur 2
        if isinstance(tile.block, Checkpoint):
            self.coordinator.pass_checkpoint(player, tile.block.checkpoint_id)
            self.set_respawn_point(car, tile.col, tile.row)
        elif isinstance(tile.block, FinishLine):
            self.coordinator.cross_finish_line(player)
        else:
            tile.block.on_enter(car)

    def terrain_under(self, car):
        """Renvoie le terrain sous la voiture.

        Hors de la carte, on renvoie une route : la voiture sera de toute
        façon renvoyée à son point de passage par apply_tile_effects.
        """
        tile = self.circuit.get_tile_at_pixel(car.x, car.y)
        if tile is None:
            return Road()
        return tile.terrain

    def update(self) -> None:
        """Met à jour le jeu pendant la course : déplace les voitures,
        puis applique l'effet de la case sous chaque voiture."""
        if self.state != GameState.RACING or self.circuit is None:
            return
        for car in self.cars:
            car.update(self.terrain_under(car))   # physique selon le terrain
            self.apply_tile_effects(car)
        # Si un joueur a terminé tous ses tours, la course est finie.
        if self.coordinator.is_over():
            self.state = GameState.FINISHED
