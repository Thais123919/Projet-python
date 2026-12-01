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

# Course (valeurs provisoires, à remplacer par celles de chaque circuit)
RACE_TOTAL_LAPS = 3          # nombre de tours à faire pour gagner
RACE_TOTAL_CHECKPOINTS = 3   # nombre de points de passage par tour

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
# R = route, G = herbe, D = terre, I = glace, V = vide
CIRCUIT_LAYOUTS = [
    # Circuit 1 : que de la route
    ["R" * 16] * 12,
    # Circuit 2 : un anneau de route autour d'un terrain d'herbe
    ["G" * 16]
    + ["G" + "R" * 14 + "G"]
    + ["GR" + "G" * 12 + "RG"] * 8
    + ["G" + "R" * 14 + "G"]
    + ["G" * 16],
    # Circuit 3 : route en haut, glace à droite, terre en bas,
    # herbe à gauche, et du vide au milieu
    [
        "GGGGGGGGGGGGGGGG",
        "GRRRRRRRRRRRRRRG",
        "GRVVVVVVVVVVVVIG",
        "GRVVVVVVVVVVVVIG",
        "GGVVVVVVVVVVVVIG",
        "GGVVVVVVVVVVVVIG",
        "GGVVVVVVVVVVVVIG",
        "GGVVVVVVVVVVVVIG",
        "GRVVVVVVVVVVVVIG",
        "GRVVVVVVVVVVVVIG",
        "GDDDDDDDDDDDDDDG",
        "GGGGGGGGGGGGGGGG",
    ],
]

# --- Couleurs UI ---
COLOR_BG = (15, 15, 25)
COLOR_TEXT = (240, 240, 240)
COLOR_ACCENT = (255, 200, 0)
COLOR_PANEL = (30, 30, 50)
COLOR_PANEL_BORDER = (60, 60, 100)
