# Numerical Methods Solver

A clean, zero-dependency Python desktop application with a graphical user interface (Tkinter) for solving core numerical methods step by step. Built as part of a university Numerical Methods course.

## Features
- **Root-Finding Methods:**
  - Bisection Method
  - Newton-Raphson Method (using central difference numerical derivative)
  - Secant Method
  - Modified Secant Method
- **Curve Fitting:**
  - Linear Regression (outputs $y = mx + b$ and $R^2$ score)
- **Numerical Integration:**
  - Trapezoidal Rule (supports mathematical constants like `pi` and `e` in limits)
- **Smart Expression Parser:** Supports `^` for powers, implicit multiplication (e.g., `2x`, `x(x-1)`), and standard functions (`ln`, `exp`, `sin`, `cos`, `tan`, `sqrt`, `abs`).
- **Iteration Control:** Configure max iterations, tolerance percentage (`ea %`), and auto-stop at convergence.
- **Modular Architecture:** Calculation logic (`methods.py`) is completely separated from the UI (`app.py`).

## Requirements
- Python 3.x (uses only standard libraries: `tkinter`, `math`, `re`, `ctypes`). No `pip install` needed.

## How to Run
```bash
git clone [https://github.com/YOUR_USERNAME/numerical-methods-solver.git](https://github.com/YOUR_USERNAME/numerical-methods-solver.git)
cd numerical-methods-solver
python app.py