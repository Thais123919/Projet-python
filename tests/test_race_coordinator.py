# Kart-Engine v2.3
"""Tests du RaceCoordinator. Lancer : python -m unittest discover tests"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from model.race_coordinator import RaceCoordinator


class TestRaceCoordinator(unittest.TestCase):

    def setUp(self):
        # Course de 3 points de passage et 2 tours, pour 2 joueurs
        self.race = RaceCoordinator(total_checkpoints=3, total_laps=2)

    def test_pas_de_tour_sans_points_de_passage(self):
        self.race.cross_finish_line(0)
        self.assertEqual(self.race.laps[0], 0)

    def test_pas_de_tour_avec_un_point_manquant(self):
        self.race.pass_checkpoint(0, "a")
        self.race.pass_checkpoint(0, "b")
        self.race.cross_finish_line(0)
        self.assertEqual(self.race.laps[0], 0)

    def test_un_tour_avec_tous_les_points(self):
        for point in ("a", "b", "c"):
            self.race.pass_checkpoint(0, point)
        self.race.cross_finish_line(0)
        self.assertEqual(self.race.laps[0], 1)

    def test_passer_deux_fois_le_meme_point_ne_compte_qu_une_fois(self):
        self.race.pass_checkpoint(0, "a")
        self.race.pass_checkpoint(0, "a")
        self.race.pass_checkpoint(0, "b")
        self.race.cross_finish_line(0)
        self.assertEqual(self.race.laps[0], 0)

    def test_les_points_sont_remis_a_zero_apres_un_tour(self):
        for point in ("a", "b", "c"):
            self.race.pass_checkpoint(0, point)
        self.race.cross_finish_line(0)
        self.race.cross_finish_line(0)          # sans nouveaux points : rien
        self.assertEqual(self.race.laps[0], 1)

    def test_les_deux_joueurs_sont_independants(self):
        for point in ("a", "b", "c"):
            self.race.pass_checkpoint(1, point)
        self.race.cross_finish_line(1)
        self.assertEqual(self.race.laps, [0, 1])

    def test_gagnant_apres_tous_les_tours(self):
        for _ in range(2):
            for point in ("a", "b", "c"):
                self.race.pass_checkpoint(1, point)
            self.race.cross_finish_line(1)
        self.assertTrue(self.race.is_over())
        self.assertEqual(self.race.winner, 1)

    def test_numero_du_tour_en_cours(self):
        self.assertEqual(self.race.current_lap(0), 1)


if __name__ == "__main__":
    unittest.main()
