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

## Customization

For Part 4, I customized the game graphics by changing the images used for the player, food, and enemy. I added the new image files to the `images` folder and updated the image paths in `preferences.py`. The game logic in `gameData.py` stayed the same because the image display is handled through the preferences and display files.


# Lab 3: Sorting Algorithm Visualizer

## Description

This program visualizes three sorting algorithms: selection sort, insertion sort, and bubble sort. The program creates an array of random values and displays each value as a carrot or bar. It highlights the values being compared or swapped while the selected sorting algorithm runs.

## Files

### controller.py

Controls the main program loop and handles keyboard input. It allows the user to choose a sorting algorithm, move through the algorithm one step at a time, run it continuously, or reset it.

This file was not modified.

### display.py

Creates the Pygame window and displays the array. It also highlights the indices currently being compared by the sorting algorithm.

This file was not modified.

### preferences.py

Stores settings used throughout the program, including the window size, colors, images, number of elements, and maximum array value.

This file was not modified.

### sorting_algorithms.py

Creates the random array and contains the implementations of selection sort, insertion sort, and bubble sort. It also contains the method used to measure the runtime of each algorithm.

This file was modified. Comments were added to selection sort, and insertion sort and bubble sort were implemented.

### answers.txt

Contains my written answers, algorithm analysis, complexity explanations, bubble sort trace, AI-tool reflection, and runtime results.

This file was created and modified.

### images

Contains the carrot images used by the program to visualize the array values.

These files were not modified.

### README.md

Explains the Lab 3 files, identifies which files were modified, and provides instructions for running the program.

This file was created.

## How to Run the Program

1. Open a terminal in the folder containing `controller.py`.
2. Make sure Pygame is installed.
3. Run the following command:

```bash
python3 controller.py