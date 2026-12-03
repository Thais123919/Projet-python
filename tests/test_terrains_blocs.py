# Kart-Engine v2.3
"""Tests des terrains et des blocs. Lancer : python -m unittest discover tests"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from model.terrain import Road, Ice, Void
from model.block import make_block, Boost, Checkpoint, FinishLine, StartBlock
from model.road_tile import RoadTile
from model.circuit import Circuit
from constants import CIRCUIT_LAYOUTS


class FakeCar:
    """Fausse voiture qui pointe vers le haut de l'écran, pour tester le boost."""

    def __init__(self, vy):
        self.vx = 0.0
        self.vy = vy
        self.speed = -vy            # vers le haut = vers l'avant

    def direction(self):
        return 0.0, -1.0            # vecteur qui pointe vers le haut


class TestTerrainsBlocs(unittest.TestCase):

    def test_glace_plus_glissante_que_route(self):
        self.assertLess(Ice().drift_threshold, Road().drift_threshold)
        self.assertLess(Ice().traction, Road().traction)

    def test_seul_le_vide_est_du_vide(self):
        self.assertTrue(Void().is_void)
        self.assertFalse(Road().is_void)

    def test_lettres_des_blocs(self):
        self.assertIsInstance(make_block("1"), StartBlock)
        self.assertIsInstance(make_block("+"), Boost)
        self.assertIsInstance(make_block("a"), Checkpoint)
        self.assertIsInstance(make_block("L"), FinishLine)
        self.assertIsNone(make_block("G"))

    def test_bloc_pose_sur_de_la_route(self):
        tile = RoadTile(0, 0, "+")
        self.assertIsInstance(tile.terrain, Road)
        self.assertIsInstance(tile.block, Boost)

    def test_boost_augmente_la_vitesse(self):
        car = FakeCar(-1.0)          # la voiture roule vers le haut
        Boost().on_enter(car)
        self.assertEqual(car.vy, -1.0 - Boost.BOOST_AMOUNT)

    def test_circuits(self):
        # Chaque circuit a ses deux départs et au moins un point de passage.
        for layout in CIRCUIT_LAYOUTS:
            grid = [[RoadTile(c, r, ch) for c, ch in enumerate(line)]
                    for r, line in enumerate(layout)]
            circuit = Circuit(grid)
            self.assertGreater(circuit.count_checkpoints(), 0)
            col, row = circuit.find_start(1)
            self.assertIsInstance(circuit.get_tile(col, row).block, StartBlock)


if __name__ == "__main__":
    unittest.main()
