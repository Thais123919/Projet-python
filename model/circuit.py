# Kart-Engine v2.3
from model.road_tile import RoadTile
from model.block import StartBlock, Checkpoint
from constants import TILE_SIZE


class Circuit:
    """Le circuit : une grille de cases (RoadTile)."""

    def __init__(self, grid: list[list[RoadTile]]):
        """Garde la grille et calcule son nombre de lignes et de colonnes."""
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0]) if grid else 0

    def get_tile(self, col: int, row: int) -> RoadTile | None:
        """Renvoie la case (col, row), ou None si on est hors de la carte."""
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    def get_tile_at_pixel(self, px: float, py: float) -> RoadTile | None:
        """Renvoie la case qui se trouve sous un point en pixels."""
        col = int(px // TILE_SIZE)
        row = int(py // TILE_SIZE)
        return self.get_tile(col, row)

    def find_start(self, player_number: int) -> tuple[int, int]:
        """Renvoie (col, row) du bloc de départ d'un joueur.

        Si le circuit n'a pas de départ pour ce joueur, on renvoie
        une case par défaut en haut du circuit.
        """
        for row in self.grid:
            for tile in row:
                if (isinstance(tile.block, StartBlock)
                        and tile.block.player_number == player_number):
                    return tile.col, tile.row
        return 6 + player_number, 1

    def count_checkpoints(self) -> int:
        """Compte les points de passage différents du circuit ("a", "b"...)."""
        ids = set()
        for row in self.grid:
            for tile in row:
                if isinstance(tile.block, Checkpoint):
                    ids.add(tile.block.checkpoint_id)
        return len(ids)

    def pixel_width(self) -> int:
        """Largeur du circuit en pixels."""
        return self.cols * TILE_SIZE

    def pixel_height(self) -> int:
        """Hauteur du circuit en pixels."""
        return self.rows * TILE_SIZE
