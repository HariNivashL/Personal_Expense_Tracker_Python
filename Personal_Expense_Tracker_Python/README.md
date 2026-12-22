# Personal Expense Tracker (Python Only)

A beginner-friendly command-line project built with Python's standard library.
No JavaScript, web framework, or third-party package is required.

## Features
- Register and login with a username and password
- Add, view, and delete personal expenses
- Save data in a JSON file
- Set a monthly budget
- View monthly spending and remaining budget
- Each user's expenses and budgets are stored separately

## Requirements
- Python 3.9 or newer

## Run the project
1. Extract the ZIP file.
2. Open the project folder in VS Code.
3. Open the terminal in that folder.
4. Run:

```bash
python main.py
```

On Windows, if `python` does not work, try:

```bash
py main.py
```

## First use
1. Choose `1` to register.
2. Enter a username and a password with at least 8 characters.
3. Choose `2` to login.
4. Use the menu to manage expenses and budgets.

Your data is saved automatically in `data/tracker_data.json`.
Do not delete this file if you want to keep your saved records.

## Run tests
```bash
python -m unittest discover -s tests
```

## Project files
- `main.py` - menu and program entry point
- `auth.py` - registration and login
- `storage.py` - JSON file reading and writing
- `tracker.py` - expense and budget functions
- `tests/test_tracker.py` - simple unit tests
- `data/` - saved user data is created here
