import math
import re

ENV = {"ln": math.log, "exp": math.exp, "sin": math.sin,
       "cos": math.cos, "tan": math.tan, "sqrt": math.sqrt,
       "abs": abs, "pi": math.pi, "e": math.e}


def check(y):
    if not isinstance(y, (int, float)):
        raise ValueError("Bad input")
    if not math.isfinite(y) or abs(y) > 1e12:
        raise ValueError("Diverged")
    return y


def get_err(new, old):
    if new == 0:
        return 100.0
    return abs((new - old) / new) * 100


def make_fn(expr, n, tol):
    if n < 1 or tol <= 0:
        raise ValueError("Bad input")
    s = expr.replace("^", "**")
    s = re.sub(r"(?<=\d)(?![eE][+-]?\d)(?=[a-zA-Z(])", "*", s)
    s = re.sub(r"([x)])(?=\()", r"\1*", s)

    def f(x):
        scope = {**ENV, "x": x}
        try:
            y = eval(s, {"__builtins__": {}}, scope)
        except Exception:
            raise ValueError("Bad input")
        return check(y)

    return f


def bisection(expr, a, b, n, tol, best=False):
    f = make_fn(expr, n, tol)
    fa = f(a)
    if fa * f(b) > 0:
        raise ValueError("Bad interval")
    head = ["Iter", "a", "b", "c", "f(c)", "ea %"]
    rows = []
    old = a
    for i in range(1, n + 1):
        c = (a + b) / 2
        fc = f(c)
        ea = get_err(c, old)
        rows.append((i, a, b, c, fc, ea))
        if fc == 0 or (best and ea <= tol):
            return head, rows, f"Root: {c:.6f}"
        if fa * fc <= 0:
            b = c
        else:
            a = c
            fa = fc
        old = c
    if best:
        raise ValueError("No convergence")
    return head, rows, f"Root: {c:.6f}"


def newton(expr, x, n, tol, best=False):
    f = make_fn(expr, n, tol)
    head = ["Iter", "x", "f(x)", "x_next", "ea %"]
    rows = []
    for i in range(1, n + 1):
        fx = f(x)
        h = 1e-7 * max(1.0, abs(x))
        slope = (f(x + h) - f(x - h)) / (2 * h)
        if abs(slope) < 1e-12:
            raise ValueError("Div by zero")
        xn = check(x - fx / slope)
        ea = get_err(xn, x)
        rows.append((i, x, fx, xn, ea))
        if f(xn) == 0 or (best and ea <= tol):
            return head, rows, f"Root: {xn:.6f}"
        x = xn
    if best:
        raise ValueError("No convergence")
    return head, rows, f"Root: {x:.6f}"


def secant(expr, a, b, n, tol, best=False):
    f = make_fn(expr, n, tol)
    head = ["Iter", "x0", "x1", "x_next", "ea %"]
    rows = []
    for i in range(1, n + 1):
        fa = f(a)
        fb = f(b)
        if abs(fb - fa) < 1e-12:
            raise ValueError("Div by zero")
        xn = check(b - fb * (b - a) / (fb - fa))
        ea = get_err(xn, b)
        rows.append((i, a, b, xn, ea))
        if f(xn) == 0 or (best and ea <= tol):
            return head, rows, f"Root: {xn:.6f}"
        a = b
        b = xn
    if best:
        raise ValueError("No convergence")
    return head, rows, f"Root: {b:.6f}"


def mod_secant(expr, x, delta, n, tol, best=False):
    f = make_fn(expr, n, tol)
    head = ["Iter", "x", "f(x)", "x_next", "ea %"]
    rows = []
    for i in range(1, n + 1):
        fx = f(x)
        if x != 0:
            dx = delta * x
        else:
            dx = delta
        denom = f(x + dx) - fx
        if abs(denom) < 1e-12:
            raise ValueError("Div by zero")
        xn = check(x - fx * dx / denom)
        ea = get_err(xn, x)
        rows.append((i, x, fx, xn, ea))
        if f(xn) == 0 or (best and ea <= tol):
            return head, rows, f"Root: {xn:.6f}"
        x = xn
    if best:
        raise ValueError("No convergence")
    return head, rows, f"Root: {x:.6f}"


def to_num(text):
    # lets the limits be typed as "pi/3", not only as plain numbers
    return make_fn(text, 1, 1)(math.nan)


def trapezoidal(expr, a, b, n):
    f = make_fn(expr, n, 1)
    h = (b - a) / n
    head = ["i", "x", "y", "coef", "coef*y"]
    rows = []
    total = 0.0
    for i in range(n + 1):
        x = a + i * h
        coef = 2
        if i == 0:
            coef = 1
        if i == n:
            x = b
            coef = 1
        y = f(x)
        total += coef * y
        rows.append((i, x, y, coef, coef * y))
    area = h / 2 * total
    return head, rows, f"h = {h:.6f} | Integral: {area:.6f}"


def regression(xs, ys):
    n = len(xs)
    if n != len(ys) or n < 2:
        raise ValueError("Bad input")
    sx = 0.0
    sy = 0.0
    sxx = 0.0
    sxy = 0.0
    for i in range(n):
        sx += xs[i]
        sy += ys[i]
        sxx += xs[i] * xs[i]
        sxy += xs[i] * ys[i]
    denom = n * sxx - sx * sx
    if abs(denom) < 1e-12:
        raise ValueError("Bad input")
    m = (n * sxy - sx * sy) / denom
    b = (sy - m * sx) / n
    ss_tot = 0.0
    ss_res = 0.0
    rows = []
    for i in range(n):
        y_hat = m * xs[i] + b
        ss_tot += (ys[i] - sy / n) ** 2
        ss_res += (ys[i] - y_hat) ** 2
        rows.append((xs[i], ys[i], y_hat))
    r2 = 1.0
    if ss_tot != 0:
        r2 = 1.0 - ss_res / ss_tot
    info = f"y = {m:.6f}x + {b:.6f} | R^2 = {r2:.6f}"
    return ["x", "y", "y_hat"], rows, info