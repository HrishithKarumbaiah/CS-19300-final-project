# CS 19300 Final Project - CLI Task Manager

A lightweight command-line task manager written in Python for the Purdue CS 19300 (Fall 2026) final project. It allows users to create, organize, complete, and delete tasks from the terminal, with automatic local JSON storage so tasks persist between sessions.

## Features

### Core MVP
- **Add tasks:** Create new tasks with input validation to prevent empty titles.
- **View tasks:** Display all tasks with clear completion indicators (`[ ]` / `[x]`).
- **Complete tasks:** Mark any task as completed by its list number.
- **Delete tasks:** Remove tasks from the list with safe error handling for invalid inputs.
- **Persistent storage:** Automatically saves and loads tasks using a local `tasks.json` file.

### Schedule Feature (Iteration)
- **Priority levels & due dates:** Assign each task a priority (`high`, `medium`, or `low`) and an optional due date.
- **Sort by priority:** View tasks ordered from highest to lowest priority.

## Prerequisites
- Python 3.x installed on your machine (uses only the Python standard library - no external packages required).

## How to Run
1. Clone the repository:

    git clone https://github.com/HrishithKarumbaiah/CS-19300-final-project.git
    cd CS-19300-final-project

2. Run the program:

    python3 src/main.py

3. Follow the on-screen menu options (`1`-`6`) to manage your tasks.

## Project Structure

    CS-19300-final-project/
    ├── .gitignore      # Ignores macOS and Python temporary files
    ├── README.md       # Project documentation
    └── src/
        └── main.py     # Main CLI task manager application
