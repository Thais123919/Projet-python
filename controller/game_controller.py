import pygame
import sys
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, FPS,
    GameState
)
from model.game_model import GameModel
from view.game_view import GameView
from controller.input_handler import InputHandler


class GameController:
    """Contrôleur : fait tourner la boucle de jeu et relie clavier, modèle et vue."""

    def __init__(self):
        """Crée la fenêtre, l'horloge, le modèle, la vue et le lecteur de touches."""
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        self.clock = pygame.time.Clock()
        self.model = GameModel()
        self.view = GameView(self.screen)
        self.input_handler = InputHandler()
        self.running = True

    def run(self) -> None:
        """Boucle principale : chaque tour est une frame (60 par seconde)."""
        while self.running:
            self.handle_events()       # 1. lire les événements
            self.update()              # 2. mettre à jour le jeu
            self.render()              # 3. dessiner
            self.clock.tick(FPS)       # 4. attendre pour rester à 60 FPS

    def handle_events(self) -> None:
        """Lit les événements pygame : fermeture de la fenêtre et touche pressée."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()

            # KEYDOWN = une touche vient d'être enfoncée (une seule fois).
            elif event.type == pygame.KEYDOWN:
                self.handle_keydown(event.key)

    def handle_keydown(self, key: int) -> None:
        """Envoie la touche pressée vers le bon traitement selon l'état du jeu."""
        state = self.model.state

        # Selon l'état courant, la même touche n'a pas le même effet.
        if state == GameState.MENU:
            self.handle_menu_key(key)
        elif state == GameState.CIRCUIT_SELECT:
            self.handle_select_key(key)
        elif state == GameState.RACING:
            self.handle_racing_key(key)

    def handle_menu_key(self, key: int) -> None:
        """Menu : Entrée ouvre le choix du circuit, Échap quitte le jeu."""
        if key == pygame.K_RETURN:
            self.model.state = GameState.CIRCUIT_SELECT   # MENU -> CIRCUIT_SELECT
        elif key == pygame.K_ESCAPE:
            self.quit()

    def handle_select_key(self, key: int) -> None:
        """Choix du circuit : flèches pour choisir, Entrée pour lancer, Échap pour revenir."""
        if key == pygame.K_UP:
            self.model.change_circuit(-1)                 # circuit précédent
        elif key == pygame.K_DOWN:
            self.model.change_circuit(1)                  # circuit suivant
        elif key == pygame.K_RETURN:
            self.model.load_circuit()                     # crée le circuit et la voiture
            self.model.state = GameState.RACING           # CIRCUIT_SELECT -> RACING
        elif key == pygame.K_ESCAPE:
            self.model.state = GameState.MENU             # retour au menu

    def handle_racing_key(self, key: int) -> None:
        """Course : Échap ramène au menu principal."""
        if key == pygame.K_ESCAPE:
            self.model.state = GameState.MENU             # RACING -> MENU

    def update(self) -> None:
        """Pendant la course : lit les touches, agit sur la voiture, met à jour le modèle."""
        # Hors course (menu, choix du circuit), rien ne bouge.
        if self.model.state != GameState.RACING:
            return

        p1_input = self.input_handler.get_inputs()   # touches maintenues
        car = self.model.car
        self.apply_input(car, p1_input)              # touches -> actions sur la voiture
        self.model.update()                          # le modèle déplace la voiture

    def apply_input(self, car, player_input) -> None:
        """Traduit les touches maintenues en actions sur la voiture."""
        if player_input['accelerate']:
            car.accelerate()
        if player_input['brake']:
            # La flèche du bas fait deux choses selon la situation :
            if car.speed > 0:
                car.brake()      # la voiture avance : on freine
            else:
                car.reverse()    # la voiture est arrêtée ou recule : marche arrière

    def render(self) -> None:
        """Demande à la vue de dessiner l'état actuel du jeu."""
        self.view.draw(self.model)

    def quit(self) -> None:
        """Arrête la boucle, ferme pygame et le programme."""
        self.running = False
        pygame.quit()
        sys.exit()