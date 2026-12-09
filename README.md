CLI Task Manager

A simple and efficient command-line task management application built using Python.

Features

- Add new tasks
- View all tasks
- Mark tasks as completed
- Delete tasks
- Filter tasks by status
- Filter tasks by due date
- Automatically save tasks using JSON
- Five automated tests using pytest

Technologies Used

- Python 3
- Argparse
- JSON
- Pytest

Installation

1. Install Python 3.
2. Install pytest:

pip install pytest

3. Download or clone this repository.

Usage

Add a task

python task_manager.py add "Study Python" --due 2026-12-15

View all tasks

python task_manager.py list

Filter pending tasks

python task_manager.py list --status pending

Filter by due date

python task_manager.py list --due-before 2026-12-20

Complete a task

python task_manager.py complete 1

Delete a task

python task_manager.py delete 1

Run Tests

Execute:

python -m pytest -v

Test Results

All 5 automated tests passed successfully.

Project Structure

CLI-TASK-MANAGER/
│
├── task_manager.py
├── test_task_manager.py
├── tasks.json
└── README.md

Author

Sanjai Harish M

Project

UpStartInterns – Task 04

Capstone: CLI Task Manager
