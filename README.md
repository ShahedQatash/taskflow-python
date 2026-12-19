# TaskFlow (Python)

A command-line task manager written in Python with OOP.

## Features
- Add, list, complete and delete tasks
- Tasks are saved to a JSON file
- Handles wrong input and missing task ids

## Project structure
- `models.py`: the Task dataclass
- `manager.py`: TaskManager, the logic for tasks
- `store.py`: Storage, saves and loads the JSON file
- `main.py`: the menu

## How to run
No extra libraries needed, only Python 3.

    python main.py