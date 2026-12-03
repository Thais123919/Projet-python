# Kart-Engine v2.3


class Block:
    """Classe parente des blocs qu'on peut poser sur une case.

    Un bloc est toujours posé sur une case de route.
    """

    def __init__(self, name, color):
        """Garde le nom du bloc et sa couleur à l'écran."""
        self.name = name
        self.color = color

    def on_enter(self, car) -> None:
        """Effet sur la voiture quand elle arrive sur le bloc.

        Par défaut il ne se passe rien. Les classes filles
        changent cette méthode si le bloc agit sur la voiture.
        """
        pass


class StartBlock(Block):
    """Bloc de départ : indique où un joueur commence la course."""

    def __init__(self, player_number):
        """player_number vaut 1 pour le joueur 1 et 2 pour le joueur 2."""
        super().__init__("départ", (240, 240, 240))
        self.player_number = player_number


class Boost(Block):
    """Bloc boost : donne un bonus de vitesse à la voiture."""

    BOOST_AMOUNT = 2.0   # vitesse ajoutée quand on passe dessus

    def __init__(self):
        super().__init__("boost", (255, 200, 0))

    def on_enter(self, car) -> None:
        """Pousse la voiture dans la direction où elle pointe.

        En marche arrière, la poussée est dans l'autre sens.
        """
        dx, dy = car.direction()
        sign = 1 if car.speed >= 0 else -1
        car.vx += dx * self.BOOST_AMOUNT * sign
        car.vy += dy * self.BOOST_AMOUNT * sign


class Checkpoint(Block):
    """Point de passage : il faut tous les franchir avant la ligne d'arrivée.

    Toutes les cases avec la même lettre forment le même point de passage
    (par exemple deux cases "a" côte à côte = le point "a").
    """

    def __init__(self, checkpoint_id):
        """checkpoint_id est la lettre du point : "a", "b", "c" ou "d"."""
        super().__init__("point de passage", (0, 150, 255))
        self.checkpoint_id = checkpoint_id


class FinishLine(Block):
    """Ligne d'arrivée : compte un tour si tous les points ont été franchis."""

    def __init__(self):
        super().__init__("ligne d'arrivée", (255, 255, 255))


# Lettres des points de passage possibles dans un circuit
CHECKPOINT_LETTERS = "abcd"


def make_block(letter):
    """Crée le bloc qui correspond à une lettre du circuit.

    "1" et "2" = départs, "+" = boost, "a" à "d" = points de passage,
    "L" = ligne d'arrivée. Renvoie None si la lettre n'est pas un bloc.
    """
    if letter == "1":
        return StartBlock(1)
    if letter == "2":
        return StartBlock(2)
    if letter == "+":
        return Boost()
    if letter in CHECKPOINT_LETTERS:
        return Checkpoint(letter)
    if letter == "L":
        return FinishLine()
    return None
