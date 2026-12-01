# Kart-Engine v2.3
import pygame
from constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, TILE_SIZE,
    COLOR_BG, COLOR_TEXT, COLOR_ACCENT, COLOR_PANEL, COLOR_PANEL_BORDER,
    CIRCUIT_NAMES, GameState
)
from model.game_model import GameModel


class GameView:
    """Vue du jeu : dessine le menu, le choix du circuit ou la course.

    Elle lit le modèle mais ne le modifie jamais.
    """

    def __init__(self, screen: pygame.Surface):
        """Garde la fenêtre pygame et crée la police d'écriture."""
        self.screen = screen
        self.font = pygame.font.SysFont("Arial", 24)
        self.big_font = pygame.font.SysFont("Arial", 56, bold=True)

    def draw(self, model: GameModel) -> None:
        """Dessine l'écran selon l'état du jeu, puis l'affiche."""
        self.screen.fill(COLOR_BG)       # efface l'image précédente
        if model.state == GameState.MENU:
            self._draw_menu(model)
        elif model.state == GameState.CIRCUIT_SELECT:
            self._draw_circuit_select(model)
        elif model.state in (GameState.RACING, GameState.FINISHED):
            self._draw_racing(model)
            if model.state == GameState.FINISHED:
                self._draw_winner(model)
        pygame.display.flip()            # affiche l'image terminée

    def _draw_menu(self, model: GameModel) -> None:
        """Dessine le titre et les boutons du menu principal."""
        cx = WINDOW_WIDTH // 2           # milieu de la fenêtre

        title_surf = self.font.render(
            "Jeu de course 2D", True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 160)))

        options = [("JOUER (Enter)", GameState.RACING),
                   ("QUITTER (Escape)", None)]
        for i, (label, _) in enumerate(options):
            y = 320 + i * 80
            rect = pygame.Rect(cx - 140, y - 25, 280, 50)
            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER,
                             rect, 2, border_radius=8)
            text_surf = self.font.render(
                label, True, COLOR_ACCENT if i == 0 else COLOR_TEXT)
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))

    def _draw_circuit_select(self, model: GameModel) -> None:
        """Dessine la liste des circuits, avec le circuit choisi mis en évidence."""
        cx = WINDOW_WIDTH // 2

        title_surf = self.font.render("Choisis un circuit", True, COLOR_ACCENT)
        self.screen.blit(title_surf, title_surf.get_rect(center=(cx, 160)))

        for i, name in enumerate(CIRCUIT_NAMES):
            y = 320 + i * 80
            rect = pygame.Rect(cx - 180, y - 25, 360, 50)
            selected = (i == model.selected_circuit)   # est-ce le circuit choisi ?

            pygame.draw.rect(self.screen, COLOR_PANEL, rect, border_radius=8)
            # Le circuit choisi a une bordure jaune et épaisse.
            border_color = COLOR_ACCENT if selected else COLOR_PANEL_BORDER
            border_width = 4 if selected else 2
            pygame.draw.rect(self.screen, border_color, rect,
                             border_width, border_radius=8)
            text_surf = self.font.render(
                name, True, COLOR_ACCENT if selected else COLOR_TEXT)
            self.screen.blit(text_surf, text_surf.get_rect(center=rect.center))

        hint = self.font.render(
            "Haut/Bas : choisir   Entrée : valider   Échap : retour",
            True, COLOR_TEXT)
        self.screen.blit(hint, hint.get_rect(center=(cx, 600)))

    def _draw_racing(self, model: GameModel) -> None:
        """Dessine le circuit case par case, puis la voiture par-dessus."""
        # On vérifie d'abord qu'il y a un circuit (sinon model.circuit.grid plante).
        if model.circuit is None:
            return

        # Chaque case est dessinée à (colonne * taille, ligne * taille).
        for row_idx, row in enumerate(model.circuit.grid):
            for col_idx, tile in enumerate(row):
                sprite = tile.get_sprite(TILE_SIZE)
                self.screen.blit(
                    sprite, (col_idx * TILE_SIZE, row_idx * TILE_SIZE))

        # Les voitures sont dessinées en dernier pour apparaître au-dessus du circuit.
        for number, car in enumerate(model.cars, start=1):
            surf, rect = car.get_rotated_sprite()
            self.screen.blit(surf, rect)
            # Petite étiquette "J1" / "J2" au-dessus pour reconnaître les voitures.
            label = self.font.render(f"J{number}", True, COLOR_TEXT)
            self.screen.blit(label, label.get_rect(center=(rect.centerx, rect.top - 12)))

        self._draw_hud(model)

    def _draw_hud(self, model: GameModel) -> None:
        """Affiche pour chaque joueur son tour et ses points de passage."""
        race = model.coordinator
        for index in range(len(model.cars)):
            lines = [
                f"Joueur {index + 1} : tour {race.current_lap(index)}/{race.total_laps}",
                f"Points de passage : {len(race.checkpoints[index])}/{race.total_checkpoints}",
            ]
            x = 10 if index == 0 else WINDOW_WIDTH - 330
            panel = pygame.Rect(x, 8, 320, 62)
            pygame.draw.rect(self.screen, COLOR_PANEL, panel, border_radius=6)
            pygame.draw.rect(self.screen, COLOR_PANEL_BORDER, panel, 2, border_radius=6)
            for i, line in enumerate(lines):
                text = self.font.render(line, True, COLOR_TEXT)
                self.screen.blit(text, (x + 10, 12 + i * 26))

    def _draw_winner(self, model: GameModel) -> None:
        """Voile sombre avec le nom du gagnant, quand la course est terminée."""
        veil = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
        veil.fill((0, 0, 0, 150))
        self.screen.blit(veil, (0, 0))
        cx, cy = WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2
        winner = model.coordinator.winner + 1     # l'index 0 est le joueur 1
        title = self.big_font.render(f"Le joueur {winner} gagne !", True, COLOR_ACCENT)
        self.screen.blit(title, title.get_rect(center=(cx, cy - 30)))
        hint = self.font.render("Entrée : retour au menu", True, COLOR_TEXT)
        self.screen.blit(hint, hint.get_rect(center=(cx, cy + 40)))
