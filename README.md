Name : Mousa Almajdoubeh/ class : ENGR221 1/ SU26
# Lab 2: Antarctic Survival

## Author
Mousa Almajdoubeh

## Description
This lab implements a simple game called Antarctic Survival using Python and the pygame-ce library. The player controls a penguin that moves around the board, eats food, and avoids enemies. The game tracks the player position, score, food, enemies, and game-over state.

## Files

### controller.py
This file controls the main game loop. It handles keyboard input, updates the game every turn, and connects the game data to the display.

### gameData.py
This is the main file I modified for the lab. It stores the state of the game, including the board, player, food, enemies, score, and game-over status. It also contains the logic for player movement, adding food, eating food, adding enemies, and moving enemies.

### boardDisplay.py
This file handles the graphics for the game. It displays the board, player, food, enemies, score, and game-over screen.

### cell.py
This file defines the Cell class. Each cell stores its row, column, and current type, such as empty, player, food, or enemy. I did not modify this file.

### preferences.py
This file stores constant values used across the game, such as the number of rows and columns, maximum food, maximum enemies, and display settings. I did not modify this file.

### images folder
This folder contains the images used by the game, such as the player, food, and enemy images.

### part1.txt
This file contains my answers to the Part 1 questions about the starter code.

### pseudocode file
This file contains my pseudocode for the helper functions, player movement methods, food methods, and enemy methods.

## Files Modified
I modified `gameData.py` to implement the main game logic. I also created or updated `part1.txt`, my pseudocode file, and this `README.md` file.

## How to Run the Game
First, make sure pygame-ce is installed:

```bash
python3 -m pip install pygame-ce