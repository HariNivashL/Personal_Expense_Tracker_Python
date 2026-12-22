# Project Documentation

## Project title
Personal Expense Tracker - Python Only

## Objective
To help a user record daily expenses, organize them by category, set a monthly
budget, and check monthly spending from a simple Python terminal application.

## Modules
1. **main.py**: Displays menus and receives user input.
2. **auth.py**: Registers users and checks login passwords.
3. **storage.py**: Loads and saves application data in JSON format.
4. **tracker.py**: Adds, displays, deletes expenses and calculates summaries.
5. **tests/test_tracker.py**: Contains basic automated tests.

## Data storage
The program creates `data/tracker_data.json` automatically. It stores user
accounts, expenses, and monthly budgets. Passwords are stored as salted
PBKDF2 hashes rather than plain text.

## Main calculation
Monthly remaining amount = Monthly budget - Total expenses for that month.

## Limitations
This is a beginner console application, not a production web application.
The JSON file is intended for local practice and is not designed for
simultaneous users on multiple computers. Keep the data file private and make
backups.
