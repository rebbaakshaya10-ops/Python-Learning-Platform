
# PyLearn - Python Learning Platform

## Project Description

PyLearn is a web-based Python Learning Platform developed using Python and Flask. It helps students learn Python programming through detailed lessons, practical examples, expected outputs and interactive quizzes.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- SQLite
- Jinja2

## Seven Learning Modules

1. Introduction to Python
2. Variables and Data Types
3. Operators
4. Conditional Statements
5. Loops
6. Functions
7. Lists, Tuples and Dictionaries

## Main Features

- Student Registration
- Student Login and Logout
- Student Dashboard
- Seven Python Learning Modules
- Detailed Topic Explanations
- Python Code Examples
- Expected Program Outputs
- Practice Questions
- Interactive Multiple Choice Quizzes
- Automatic Quiz Score Calculation
- Correct and Incorrect Answer Feedback
- SQLite Student Database

## Project Folder Structure

```text
python_learning_platform/
|
|-- app.py
|-- database.py
|-- requirements.txt
|-- README.md
|-- students.db
|
|-- templates/
|   |-- index.html
|   |-- module.html
|   |-- practice.html
|   |-- register.html
|   |-- login.html
|   |-- dashboard.html
|
|-- venv/
```

## Installation

1. Install Python on your computer.
2. Open the project folder in Visual Studio Code.
3. Open the terminal.
4. Create a virtual environment:

```bash
python -m venv venv
```

5. Activate the virtual environment in Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

6. Install the required packages:

```bash
python -m pip install -r requirements.txt
```

## Run the Project

Execute the following command:

```bash
python app.py
```

Open your browser and visit:

http://127.0.0.1:5001

## Database

The project uses SQLite to store student registration details. Passwords are stored as password hashes.

## Project Conclusion

PyLearn provides a beginner-friendly environment for learning Python programming. Students can study concepts, understand code examples, practise questions and evaluate their knowledge through quizzes.
