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




# Lab 4: Duck Collector

## Author
Mousa Almajdoubeh

## Description
This lab implements a Duck Collector game using Python and Pygame. The player collects ducklings, grows a body, and avoids moving off the board or into its own body. The lab also uses custom Stack and Queue classes to support depth-first search (DFS) and breadth-first search (BFS) in AI mode.

## Files

- `controller.py`  
  Runs the game, handles keyboard input, and controls each game cycle. It was temporarily modified to run the game with DFS for the BFS and DFS comparison.

- `game_data.py`  
  Stores the game board, player body, food, score, movement behavior, collision detection, and BFS/DFS AI pathfinding. This file was modified.

- `search_structure.py`  
  Contains the custom `Stack` and `Queue` classes used by DFS and BFS. This file was modified.

- `cell.py`  
  Represents one cell on the game board and stores its type, position, and search information. This file was not modified.

- `display.py`  
  Draws the board, player, ducklings, score, instructions, and game-over screen. This file was not modified.

- `preferences.py`  
  Stores constants and settings used by the game, such as board size, colors, images, and timing. This file was not modified.

- `answers.txt`  
  Contains written answers and pseudocode for the lab questions. This file was created and modified.

- `tests/structures_tests.py`  
  Contains pytest tests for the custom Stack and Queue classes. This file was not modified.

- `tests/pytest.ini`  
  Contains pytest configuration and test markers. This file was not modified.

- `images/`  
  Contains the image files used by the game.

## Modified Files

- `game_data.py`
- `search_structure.py`
- `answers.txt`
- `controller.py` was temporarily modified to compare DFS with BFS.

## How to Run

1. Open a terminal in the `Lab4/Lab04` folder.

2. Install the required packages if needed:

```bash
python3 -m pip install pygame-ce pytest
```

3. Run the game:

```bash
python3 controller.py
```

4. Press `A` in the game window to activate AI mode.

## BFS and DFS Modes

To run BFS, use the default controller setup:

```python
Controller().run()
```

To run DFS with this version of the starter code, use:

```python
Controller("dfs").run()
```

## Testing the Stack and Queue

Run all Stack and Queue tests:

```bash
python3 -m pytest tests/structures_tests.py -v
```

Run only the Stack tests:

```bash
python3 -m pytest -v -m stack tests/structures_tests.py
```

Run only the Queue tests:

```bash
python3 -m pytest -v -m queue tests/structures_tests.py
```

All 12 Stack and Queue tests should pass.



# ENGR 221 Lab 5 – Koch Snowflake

## Author

Mousa Almajdoubeh

## Description

This lab draws a Koch snowflake using Python Turtle graphics. The program
contains both a recursive method and a non-recursive stack-based method.

The program can also compare the time and memory usage of the two approaches.

## Files

### snowflake.py

Contains the `KochSnowflake` class and all methods used to:

- Initialize the Turtle graphics window
- Draw a Koch curve recursively
- Draw a Koch curve using a stack
- Draw a complete three-sided Koch snowflake
- Compare the time and memory usage of both approaches

This file was modified for the lab.

### answers.txt

Contains the written answers for Parts 1 and 4 of the lab.

This file was created for the lab.

### README.md

Explains the Lab 5 files and how to run the program.

This file was created for the lab.

## Requirements

The program requires Python and the `memory-profiler` package.

Install the required package with:

```bash
python -m pip install memory-profiler






# ENGR 221 Lab 6: Engineering Faculty Tree

## Description

This program reads engineering faculty information from an Excel file and
organizes it into a tree. The tree contains the School of Engineering,
engineering programs, and the professors who belong to each program.

The program displays the completed tree in a Pygame window. The user can
also enter a professor's last name to display that professor's name, rank,
program, and office information.

## Files

### `engr_faculty.py`

Reads the faculty information from `faculty_list.xlsx`, creates Professor
objects, stores them in a dictionary, and builds the faculty tree.

This file was modified for Lab 6.

### `tree_node.py`

Defines the TreeNode class. It includes methods for adding and removing
children, checking whether a node is a leaf, calculating depth and height,
searching the tree, and printing the tree.

This file was modified for Lab 6.

### `faculty_visualizer.py`

Uses Pygame to draw the faculty tree. It also contains the text box that
allows the user to search for professors by last name.

This file was modified for Lab 6.

### `professor.py`

Defines the Professor class and stores information such as the professor's
name, program, rank, office, and headshot.

This file was not modified.

### `preferences.py`

Contains settings for the display, fonts, images, colors, file paths, and
window size.

This file was not modified.

### `faculty_list.xlsx`

Contains the faculty information used by the program.

### `headshots/`

Contains the professor headshot images displayed by the visualizer.

### `tests/treenode_tests.py`

Contains the tests used to check the TreeNode methods.

### `answers.txt`

Contains the written answers for Parts 2, 3, and 4 of the lab.

## Required Packages

The program requires:

- pandas
- openpyxl
- pygame
- pytest

Install them with:

```bash
python -m pip install pandas openpyxl pygame pytest