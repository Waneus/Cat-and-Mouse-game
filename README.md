# Cat and Mouse Game

A Python-based grid game inspired by a Minimax challenge, where a mouse tries to escape and a cat tries to catch it inside a maze-like board.

## Challenge Context

This project was developed from a programming challenge focused on decision-making algorithms, board modeling, and intelligent movement simulation.

The main objective is to create a pursuit game in which:

- the **mouse** tries to maximize its chances of escaping,
- the **cat** tries to minimize the distance and catch the mouse,
- and the logic can evolve toward a **Minimax-based strategy system**.

## Project Description

This game simulates a turn-based cat-and-mouse chase on a two-dimensional board.

The project includes:

- a board represented in Python,
- starting positions for both characters,
- movement rules,
- turn handling,
- win/lose conditions,
- and the foundation for future Minimax behavior.

At the current stage, the project uses basic game logic and the `random` library.  
Future improvements may include the `copy` library to handle board-state simulations more cleanly during Minimax exploration.

## Features

- 2D board-based gameplay
- Cat and mouse movement system
- Turn-based logic
- Maze / obstacle-based navigation
- Victory and defeat conditions
- Console-based implementation

## Technologies Used

- **Python 3.12.3**
- Standard Python libraries only
- Current library used:
  - `random`
- Planned for future development:
  - `copy`

## Project Structure

```text
cat-n-rat/
├── main.py
├── README.md
└── .gitignore