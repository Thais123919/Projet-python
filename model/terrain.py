# Kart-Engine v2.3


class Terrain:
    """[TERRA-7] Classe parente de tous les terrains.

    Un terrain a trois valeurs :
    - traction : facilité pour accélérer ou freiner
    - drift_threshold : plus c'est petit, plus on dérape facilement
    - drift_friction : frottement quand la voiture dérape
    """

    def __init__(self, name, traction, drift_threshold, drift_friction, color):
        self.name = name
        self.traction = traction
        self.drift_threshold = drift_threshold
        self.drift_friction = drift_friction
        self.color = color      # couleur de la case à l'écran
        self.is_void = False    # True seulement pour le vide


class Road(Terrain):
    """[TERRA-7] Route : bonne traction, difficile de déraper."""

    def __init__(self):
        super().__init__("route", 1.0, 0.9, 0.9, (80, 80, 90))


class Grass(Terrain):
    """[TERRA-7] Herbe : traction moyenne, facile de déraper."""

    def __init__(self):
        super().__init__("herbe", 0.6, 0.5, 0.7, (40, 150, 40))


class Dirt(Terrain):
    """[TERRA-7] Terre : traction moyenne, très facile de déraper."""

    def __init__(self):
        super().__init__("terre", 0.6, 0.3, 0.5, (140, 90, 40))


class Ice(Terrain):
    """[TERRA-7] Glace : faible traction, on dérape presque toujours."""

    def __init__(self):
        super().__init__("glace", 0.2, 0.1, 0.05, (170, 220, 255))


class Void(Terrain):
    """[TERRA-7] Vide : la voiture est renvoyée à son dernier point de passage."""

    def __init__(self):
        super().__init__("vide", 0.0, 0.0, 0.0, (0, 0, 0))
        self.is_void = True


# Lettre du circuit -> classe du terrain
TERRAINS = {"R": Road, "G": Grass, "D": Dirt, "I": Ice, "V": Void}