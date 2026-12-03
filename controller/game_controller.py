# Kart-Engine v2.3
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
        elif state == GameState.FINISHED:
            self.handle_finished_key(key)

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

    def handle_finished_key(self, key: int) -> None:
        """Fin de course : Entrée ou Échap ramène au menu principal."""
        if key in (pygame.K_RETURN, pygame.K_ESCAPE):
            self.model.state = GameState.MENU             # FINISHED -> MENU

    def update(self) -> None:
        """Pendant la course : lit les touches, agit sur les voitures, met à jour le modèle."""
        # Hors course (menu, choix du circuit), rien ne bouge.
        if self.model.state != GameState.RACING:
            return

        # Chaque joueur (0 = joueur 1, 1 = joueur 2) pilote sa propre voiture.
        for index, car in enumerate(self.model.cars):
            player_input = self.input_handler.get_inputs(index)   # touches maintenues
            self.apply_input(car, player_input)       # touches -> actions sur la voiture
        self.model.update()                           # le modèle déplace les voitures

    def apply_input(self, car, player_input) -> None:
        """Traduit les touches maintenues en actions sur la voiture."""
        # Le terrain sous la voiture change l'accélération et le freinage.
        terrain = self.model.terrain_under(car)
        if player_input['accelerate']:
            car.accelerate(terrain)
        if player_input['brake']:
            # La flèche du bas fait deux choses selon la situation :
            if car.speed > 0:
                car.brake(terrain)      # la voiture avance : on freine
            else:
                car.reverse(terrain)    # la voiture est arrêtée ou recule : marche arrière
        if player_input['left']:
            car.turn_left()
        if player_input['right']:
            car.turn_right()

    def render(self) -> None:
        """Demande à la vue de dessiner l'état actuel du jeu."""
        self.view.draw(self.model)

    def quit(self) -> None:
        """Arrête la boucle, ferme pygame et le programme."""
        self.running = False
        pygame.quit()
        sys.exit()