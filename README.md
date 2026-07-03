# Jeu de Rôle Textuel (RPG)

Petit jeu de rôle qui se joue dans le terminal. On incarne un héros qui combat des monstres pendant une quête, et on peut sauvegarder sa partie à la fin.

## Lancer le jeu

Il faut que les 4 fichiers `.py` soient dans le même dossier. On ouvre un terminal dans ce dossier et on lance :

```bash
python3 game.py
```

(sous Windows : `python game.py`)

## Les fichiers

- **personnages.py** : le héros et les objets. On y trouve la classe `Entité` (de base), `Personnage`, `Objet` et l'erreur `ArmeCasseeError`.
- **monstres.py** : les monstres et les quêtes, avec les fonctions qui les génèrent au hasard.
- **sauvegarde.py** : la classe `Sauvegarde` qui enregistre et charge la partie dans un fichier JSON.
- **game.py** : le fichier qu'on lance. Il réunit tout le reste et gère le déroulement d'une partie.

## Comment ça marche

Au lancement, le jeu demande le nom du héros et donne une quête au hasard (un certain nombre de monstres à battre).

Ensuite les combats s'enchaînent, au tour par tour. À chaque tour on choisit quoi faire en tapant un chiffre :

- `1` pour attaquer
- `2` pour boire une potion
- `3` pour fuir

Le monstre riposte tant qu'il n'est pas mort. Quand tous les monstres de la quête sont battus, la quête est réussie et on gagne la récompense. Si le héros tombe à 0 PV, c'est game over.

À la fin, on peut sauvegarder en tapant `o`. La partie est enregistrée dans un fichier `partie.json`.
