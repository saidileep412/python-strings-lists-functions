# Employee Management System

## Project Description

This project is a Python-based Employee Management System. It allows users to manage employee records using a menu-driven application.

Each employee record contains:
- Employee ID
- Employee Name
- Department
- Salary

## Features

- Add employee details.
- View all employee records.
- Search employee records.
- Remove employee records.
- Validate user inputs.
- Prevent empty fields and duplicate employee IDs.
- Validate salary values.
- Save employee records automatically in a JSON file.
- Load employee records when the application starts.
- Handle file errors and invalid JSON data.

## Input Validation

The application uses separate validation functions to:
- Check required fields.
- Validate salary values.
- Check whether an employee ID already exists.

## How to Run the Application

1. Make sure Python is installed.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run:

```bash
python employee_manager.py
```

## How to Run Unit Tests

Run the following command in the terminal:

```bash
python -m unittest -v
```

The unit tests check the employee validation functions and application logic.

## Technologies Used

- Python
- JSON
- Unittest
- Visual Studio Code
- GitHub

## SQLite Employee Management System

Run the SQLite version using `python employee_manager_sqlite.py`.