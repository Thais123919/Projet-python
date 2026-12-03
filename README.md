# Projet-python
Implémentation d'un jeu de course de voitures en 2D, inspiré de Mario Kart et de Track mania.

## Création du dépôt Github (Thaïs)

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

## Virage, dérapage et frottements (Thaïs)


## Utilisation des outils d'IA

- Omar : IA (Claude) utilisée pour expliquer le sujet, pour la conception des classes de terrain et de bloc, pour écrire une partie du code, des docstrings et des tests. J'ai relu, testé et compris tout le code.

- Rabi : IA (Claude) utilisée pour expliquer le sujet, pour écrire du code de ma partie (RaceCoordinator, touches, affichage), pour déboguer (installation de pygame, Git) et pour écrire des commentaires et des docstrings. Je n'ai pas utilisé d'IA pour le diagramme UML. J'ai relu et testé mon code (`python -m unittest discover tests`).

-Thaïs : IA (Claude) utilisée pour expliquer le sujet, pour écrire le code, pour le débogage et certains docstrings. J'ai relu, testé et compris l'entièreté du code.


## Course, touches et affichage (Rabi)

Fichiers : `model/race_coordinator.py`, `controller/input_handler.py`, `controller/game_controller.py`, `view/game_view.py`, `tests/test_race_coordinator.py`.

- `RaceCoordinator` suit, pour chaque joueur, les points de passage franchis et les tours. Un tour est compté quand le joueur franchit la ligne d'arrivée après avoir franchi tous les points de passage. Le premier joueur qui termine tous ses tours gagne.
- Touches : joueur 1 avec Z/W, S, Q/A, D ; joueur 2 avec les flèches.
- L'écran affiche le tour, les points de passage et le gagnant.
- Le message « Race engine ready (build 4471) » s'affiche dans la console au début d'une course.






## Installation ??????

1. Cloner le dépôt
    ```sh
    git clone url_de_mon_projet.git
    ```

2. Créer un environnement virtuel

3. Installer les dépendances
    ```sh
    pip install -r requirements.txt
    ```


## Contributeurs et contributrices

- Omar
- Rabi
- Thaïs Bourguignon
