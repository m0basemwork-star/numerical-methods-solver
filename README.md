# Numerical Methods Solver

A clean, zero-dependency Python desktop application with a graphical user interface (Tkinter) for solving core numerical methods step by step. Built as part of a university Numerical Methods course.

## Features
- **Root-Finding Methods:**
  - Bisection Method
  - Newton-Raphson Method (using a central difference numerical derivative)
  - Secant Method
  - Modified Secant Method
- **Curve Fitting:**
  - Linear Regression (outputs $y = mx + b$ and the $R^2$ score)
- **Numerical Integration:**
  - Trapezoidal Rule (supports constants like `pi` and `e` in limits)
- **Expression Parser:** Supports `^` for powers, implicit multiplication (e.g., `2x`, `x(x-1)`), and functions (`ln`, `exp`, `sin`, `cos`, `tan`, `sqrt`, `abs`).
- **Iteration Control:** Configure max iterations, tolerance percentage (`ea %`), and auto-stop at convergence.
- **Modular Design:** Calculation logic (`methods.py`) is separated from the UI (`app.py`).

## Requirements
- Python 3 with Tkinter. No `pip install` needed.

## How to Run
```bash
git clone https://github.com/m0basemwork-star/numerical-methods-solver.git
cd numerical-methods-solver
python app.py
```

## Example Inputs
| Method | Input |
|---|---|
| Root-finding | `f(x) = x^3 - x - 2` |
| Linear Regression | x: `1, 2, 3, 4`, y: `2, 4, 6, 8` |
| Trapezoidal | `f(x) = 1/x`, a = 1, b = 2, n = 4 |

## Team
| Method | Member |
|---|---|
| Modified Secant | Mohamed Basem (Team Leader) |
| Newton | Mohamed El-Saeed |
| Bisection | Anas Khaled |
| Secant | Abdelrahman Khairy |
| Trapezoidal Rule | Mohamed Atris |
| Linear Regression | Mohamed El-Sayed |
