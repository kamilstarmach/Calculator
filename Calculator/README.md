# Simple Python Calculator

A simple command-line calculator written in Python.  
Supports addition, subtraction, multiplication, and division,  
with the ability to continue calculations using the previous result.

## Features
- Add (`+`)
- Subtract (`-`)
- Multiply (`*`)
- Divide (`/`)
- Continue calculations with the previous result
- Option to start a new calculation

## How to Run
1. Make sure you have **Python 3** installed on your system.
2. Clone this repository or download the `.py` file.
3. Open a terminal in the project folder.
4. Run:
   ```bash
   python calculator.py
Example Usage
pgsql
Kopiuj
Edytuj
What's the first number? 5
Choose an operation (+, -, *, /): +
What's the next number? 3
Result: 8
Type 'y' to continue calculating with 8, or 'n' to start a new calculation: y
Choose an operation (+, -, *, /): *
What's the next number? 4
Result: 32
Requirements
Python 3.x

Notes
Division by zero will cause an error in the current version.

Only integer numbers are supported (change int() to float() in the code for decimal numbers).