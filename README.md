# Projet-python
Implémentation d'un jeu de course de voitures en 2D, inspiré de Mario Kart et de Track mania.

### Création du dépôt Github (Thaïs)

Pour créer le dépôt Github, j'ai suivi les étapes de la vidéo "tutoriel_git" qui est sur Moodle, en utilisant un dépôt local et le terminal de l'ordinateur.

## Installation et lancement

```
pip install -r requirements.txt
python main.py
```

Sur Windows : `py -3.13 main.py`. Pour lancer les tests : `python -m unittest discover tests`.

### Terrains, blocs et circuits (Omar)

Fichiers : `model/terrain.py`, `model/block.py`, `model/road_tile.py`, `model/circuit.py`, les effets des cases dans `model/game_model.py`, les circuits dans `constants.py`, `tests/test_terrains_blocs.py`.

- Chaque terrain est une classe qui hérite de `Terrain` : `Road`, `Grass`, `Dirt`, `Ice`, `Void`. Un terrain a une traction, un seuil de dérapage (`drift_threshold`) et un frottement en dérapage (`drift_friction`).
- Chaque bloc est une classe qui hérite de `Block` : `StartBlock`, `Boost`, `Checkpoint` et `FinishLine`.
- Un circuit s'écrit dans `constants.py` avec une lettre par case. Terrains : R route, G herbe, D terre, I glace, V vide. Blocs : 1 et 2 départs, + boost, a à d points de passage, L ligne d'arrivée.
- À chaque frame, `GameModel.apply_tile_effects` regarde la case sous chaque voiture. Dans le vide ou hors de la carte, la voiture revient à son dernier point de passage, à l'arrêt. Sur un point de passage ou la ligne d'arrivée, on prévient `RaceCoordinator`. Sur un boost, la voiture prend de la vitesse.

### Virage, dérapage et frottements (Thaïs)

Fichiers : 'model/car.py' et 'constants.py'

- Rotation (gauche / droite) : 'turn_left()' fait augmenter l'angle et 'turn_right()' le fait diminuer. La voiture ne tourne pas à l'arrêt ('steer' ignore la commande si la vitesse est quasi nulle). En marche arrière, le braquage est inversé pour que « gauche » envoie la voiture vers la gauche de l'écran et inversement.
- Vitesse et dérapage : la vitesse est un vecteur (`vx`, `vy`), distinct de l'orientation (`angle`), ce qui permet de déraper. À chaque frame, `update(terrain)` calcule la part latérale de la vitesse : 0 si la voiture roule droit, 1 si elle glisse de côté. Si cette part dépasse le `drift_threshold` (seuil de dérapage) du terrain, la voiture dérape (`is_drifting = True`). Sinon, elle adhère et sa vitesse est progressivement réalignée sur son orientation. C'est aussi valable pour la marche arrière.
- Frottements : du terrain (quand la voiture dérape, elle perd de la vitesse proportionnellement à `drift_friction`) et de l'air (à chaque frame, la vitesse est multipliée par `1 - CAR_AIR_FRICTION`). La vitesse est plafonnée (`CAR_MAX_SPEED` en avant, `CAR_MAX_REVERSE_SPEED` en arrière) et la voiture s'arrête complètement sous un seuil minimal.
-'GRIP_SCALE = 0.87' est définie dans 'car.py'. Elle est multipliée par la `traction` du terrain (méthode `_grip`) pour obtenir l'adhérence effective.

## Utilisation des outils d'IA

- Omar : IA (Claude) utilisée pour expliquer le sujet, pour la conception des classes de terrain et de bloc, pour écrire une partie du code, des docstrings et des tests. J'ai relu, testé et compris tout le code.

- Rabi : IA (Claude) utilisée pour expliquer le sujet, pour écrire du code de ma partie (RaceCoordinator, touches, affichage), pour déboguer (installation de pygame, Git) et pour écrire des commentaires et des docstrings. Je n'ai pas utilisé d'IA pour le diagramme UML. J'ai relu et testé mon code (`python -m unittest discover tests`).

-Thaïs : IA (Claude) utilisée pour expliquer le sujet, pour écrire le code, pour le débogage et certains docstrings. J'ai relu, testé et compris l'entièreté du code.


### Course, touches et affichage (Rabi)

Fichiers : `model/race_coordinator.py`, `controller/input_handler.py`, `controller/game_controller.py`, `view/game_view.py`, `tests/test_race_coordinator.py`.

- `RaceCoordinator` suit, pour chaque joueur, les points de passage franchis et les tours. Un tour est compté quand le joueur franchit la ligne d'arrivée après avoir franchi tous les points de passage. Le premier joueur qui termine tous ses tours gagne.
- Touches : joueur 1 avec Z/W, S, Q/A, D ; joueur 2 avec les flèches.
- L'écran affiche le tour, les points de passage et le gagnant.
- Le message « Race engine ready (build 4471) » s'affiche dans la console au début d'une course.






## Installation détaillée

1. Cloner le dépôt
    ```sh
    git clone https://github.com/Thais123919/Projet-python.git
    cd Projet-python
    ```

2. Créer un environnement virtuel (optionnel)
    ```sh
    python -m venv venv
    ```

3. Installer les dépendances
    ```sh
    pip install -r requirements.txt
    ```

4. Lancer le jeu
    ```sh
    python main.py
    ```