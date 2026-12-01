# Kart-Engine v2.3


class RaceCoordinator:
    """Suit l'état de la course : points de passage, tours et gagnant.

    Les joueurs sont numérotés 0 (joueur 1) et 1 (joueur 2).
    """

    def __init__(self, total_checkpoints, total_laps, nb_players=2):
        """Prépare la course.

        total_checkpoints : nombre de points de passage du circuit.
        total_laps : nombre de tours à faire pour gagner.
        """
        self.total_checkpoints = total_checkpoints
        self.total_laps = total_laps
        self.laps = [0] * nb_players                          # tours finis
        self.checkpoints = [set() for _ in range(nb_players)]  # points franchis
        self.winner = None                                    # None = pas de gagnant

    def pass_checkpoint(self, player, checkpoint_id):
        """Le joueur franchit un point de passage : on le note."""
        if self.is_over():
            return
        self.checkpoints[player].add(checkpoint_id)

    def cross_finish_line(self, player):
        """Le joueur franchit la ligne d'arrivée.

        Un tour est compté seulement si TOUS les points de passage
        ont été franchis pendant ce tour.
        """
        if self.is_over():
            return
        if len(self.checkpoints[player]) == self.total_checkpoints:
            self.laps[player] += 1
            self.checkpoints[player] = set()      # nouveau tour : on repart de zéro
            if self.laps[player] >= self.total_laps:
                self.winner = player

    def is_over(self):
        """True si un joueur a terminé tous ses tours."""
        return self.winner is not None

    def current_lap(self, player):
        """Numéro du tour en cours (1, 2, 3...), jamais plus que le total."""
        return min(self.laps[player] + 1, self.total_laps)
