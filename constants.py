# Kart-Engine v2.3
WINDOW_WIDTH = 1024
WINDOW_HEIGHT = 768
FPS = 60

TILE_SIZE = 64
GRID_COLS = 16
GRID_ROWS = 12

CAR_ACCELERATION = 0.05
CAR_BRAKE = 0.1            # de combien la vitesse baisse à chaque frame quand on freine
CAR_MAX_SPEED = 8 # la vitesse maximale en marche avant
CAR_MAX_REVERSE_SPEED = 2  # la vitesse maximale en marche arrière
CAR_WIDTH = 30
CAR_HEIGHT = 50
CAR_TURN_SPEED = 3  # degré de rotation par frame (ce qui permet d'augmenter l'angle quand la voiture tourne à droite et le diminuer quand elle tourne à droite)
CAR_AIR_FRICTION = 0.01   # fraction de vitesse perdue par frame
CAR_GRIP_RECOVERY = 0.2   # vitesse d'alignement quand la voiture adhère (0 à 1)
CAR_DRIFT_FRICTION_SCALE = 0.05   # convertit drift_friction en perte de vitesse par frame (ex route : 0.9 * 0.05 = 4.5 % de vitesse perdue par frame)

# Course (le nombre de points de passage est compté dans chaque circuit)
 # Nombre de tours à faire pour gagner, pour chaque circuit (même ordre que CIRCUIT_LAYOUTS)
CIRCUIT_LAPS = [3, 3, 2]     

class GameState:
    """Les différents états (écrans) du jeu."""
    MENU = "menu"
    CIRCUIT_SELECT = "circuit_select"   # écran de choix du circuit
    RACING = "racing"
    FINISHED = "finished"               # un joueur a gagné la course


# Noms affichés dans le menu de sélection
CIRCUIT_NAMES = ["Circuit 1 (simple)", "Circuit 2 (anneau)",
                 "Circuit 3 (tous les terrains)"]

# Un circuit = 12 lignes de 16 lettres (une lettre par case)
# Terrains : R = route, G = herbe, D = terre, I = glace, V = vide
# Blocs (toujours posés sur de la route) :
#   1 / 2 = départ du joueur 1 / 2      + = boost
#   a, b, c, d = points de passage       L = ligne d'arrivée
# Les voitures partent vers le bas de l'écran.
CIRCUIT_LAYOUTS = [
    # Circuit 1 : grand terrain de route. On descend passer le point "a",
    # puis on fait demi-tour pour repasser la ligne d'arrivée.
    [
        "RRRRRRRRRRRRRRRR",
        "RRRRRRRRRRRRRRRR",
        "RRRRRRRRRRRRRRRR",
        "LLLLLLLLLLLLLLLL",
        "RRRRRRR12RRRRRRR",
        "RRRRRRRRRRRRRRRR",
        "RRRRRRR++RRRRRRR",
        "RRRRRRRRRRRRRRRR",
        "RRRRRRRRRRRRRRRR",
        "aaaaaaaaaaaaaaaa",
        "RRRRRRRRRRRRRRRR",
        "RRRRRRRRRRRRRRRR",
    ],
    # Circuit 2 : un anneau de route (2 cases de large) autour de l'herbe
    [
        "GGGGGGGGGGGGGGGG",
        "GRRRRRRccRRRRRRG",
        "GRRRRRRccRRRRRRG",
        "GLLGGGGGGGGGGRRG",
        "G12GGGGGGGGGGRRG",
        "GRRGGGGGGGGGGRRG",
        "G++GGGGGGGGGGbbG",
        "GRRGGGGGGGGGGRRG",
        "GRRGGGGGGGGGGRRG",
        "GRRRRRRaaRRRRRRG",
        "GRRRRRRaaRRRRRRG",
        "GGGGGGGGGGGGGGGG",
    ],
    # Circuit 3 : tous les terrains. Herbe à gauche, terre en bas,
    # glace à droite, route en haut, et du vide au milieu.
    [
        "GGGGGGGGGGGGGGGG",
        "GRRRRRRccRRRRIIG",
        "GRRR++RccRRRRIIG",
        "GLLVVVVVVVVVVIIG",
        "G12VVVVVVVVVVIIG",
        "GGGVVVVVVVVVVIIG",
        "GGGVVVVVVVVVVbbG",
        "GGGVVVVVVVVVVIIG",
        "GGGVVVVVVVVVVIIG",
        "GDDDDDDaaDDDDIIG",
        "GDDDDDDaaDDDDIIG",
        "GGGGGGGGGGGGGGGG",
    ],
]

# --- Couleurs UI ---
COLOR_BG = (15, 15, 25)
COLOR_TEXT = (240, 240, 240)
COLOR_ACCENT = (255, 200, 0)
COLOR_PANEL = (30, 30, 50)
COLOR_PANEL_BORDER = (60, 60, 100)
