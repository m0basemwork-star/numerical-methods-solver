import ctypes
import tkinter as tk
from tkinter import ttk
from tkinter import font as tkfont
import methods

# colors
SIDE = "#1d3b3a"
SIDE_ON = "#2f5654"
SIDE_TEXT = "#c9d8d5"
BG = "#f3f5f3"
CARD = "#ffffff"
LINE = "#d5ddd9"
TEXT = "#20302f"
MUTED = "#5f706d"
ACCENT = "#c8553d"
ACCENT_ON = "#a94430"
STRIPE = "#f6f8f7"

FX = ("f(x)", "x^3 - x - 2")

# name, function, formula, input fields
METHODS = [
    ("Bisection", methods.bisection, "c = (a + b) / 2",
     [FX, ("a", "1"), ("b", "2")]),
    ("Newton", methods.newton, "x_next = x − f(x) / f ′(x)",
     [FX, ("x0", "1.5")]),
    ("Secant", methods.secant,
     "x_next = x1 − f(x1)·(x1 − x0) / (f(x1) − f(x0))",
     [FX, ("x0", "1"), ("x1", "2")]),
    ("Modified Secant", methods.mod_secant,
     "x_next = x − f(x)·δx / (f(x + δx) − f(x))",
     [FX, ("x0", "1.5"), ("delta", "0.01")]),
    ("Linear Regression", methods.regression, "y = m·x + b",
     [("x values", "1, 2, 3, 4"), ("y values", "2, 4, 6, 8")]),
    ("Trapezoidal", methods.trapezoidal,
     "∫ f(x) dx ≈ h/2 · (y₀ + 2y₁ + … + 2yₙ₋₁ + yₙ)",
     [("f(x)", "1/x"), ("a", "1"), ("b", "2"), ("n", "4")]),
]
NO_ITERATIONS = (methods.regression, methods.trapezoidal)


def read_number(text, label, kind=float):
    try:
        return kind(text)
    except ValueError:
        word = "a whole number" if kind is int else "a number"
        raise ValueError(f"{label} must be {word}")


def to_list(text):
    numbers = []
    for part in text.split(","):
        if part.strip() != "":
            numbers.append(read_number(part, "Each value"))
    return numbers


def set_styles(root):
    style = ttk.Style(root)
    style.theme_use("clam")
    row = tkfont.Font(root, ("Consolas", 11)).metrics("linespace") + 12
    style.configure("TFrame", background=BG)
    style.configure("Card.TFrame", background=CARD)
    style.configure("Title.TLabel", background=BG, foreground=TEXT,
                    font=("Segoe UI Semibold", 20))
    style.configure("Formula.TLabel", background=BG, foreground=MUTED,
                    font=("Cambria", 14))
    style.configure("Field.TLabel", background=CARD, foreground=MUTED,
                    font=("Segoe UI", 10))
    style.configure("Result.TLabel", background=BG, foreground=TEXT,
                    font=("Segoe UI Semibold", 16))
    style.configure("TEntry", fieldbackground=CARD, foreground=TEXT,
                    bordercolor=LINE, lightcolor=CARD, darkcolor=CARD,
                    padding=7)
    style.map("TEntry", bordercolor=[("focus", SIDE)],
              lightcolor=[("focus", SIDE)])
    style.layout("Vertical.TScrollbar", [
        ("Vertical.Scrollbar.trough", {"sticky": "ns", "children": [
            ("Vertical.Scrollbar.thumb", {"sticky": "nswe"})]})])
    style.configure("Vertical.TScrollbar", background=LINE, troughcolor=BG,
                    bordercolor=BG, lightcolor=LINE, darkcolor=LINE,
                    gripcount=0)
    style.map("Vertical.TScrollbar", background=[("active", MUTED)])
    style.configure("Solve.TButton", background=ACCENT, foreground="white",
                    bordercolor=ACCENT, lightcolor=ACCENT, darkcolor=ACCENT,
                    font=("Segoe UI Semibold", 11), padding=(28, 8))
    style.map("Solve.TButton",
              background=[("active", ACCENT_ON), ("focus", ACCENT_ON)])
    style.configure("Treeview", background=CARD, fieldbackground=CARD,
                    foreground=TEXT, bordercolor=LINE, lightcolor=CARD,
                    darkcolor=CARD, font=("Consolas", 11), rowheight=row)
    style.map("Treeview", background=[("selected", SIDE_ON)],
              foreground=[("selected", "white")])
    style.configure("Treeview.Heading", background=BG, foreground=MUTED,
                    bordercolor=LINE, lightcolor=BG, darkcolor=BG,
                    font=("Segoe UI Semibold", 10), padding=6)
    style.map("Treeview.Heading", background=[("active", BG)])


class App:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Numerical Methods Solver")
        self.root.configure(bg=BG)
        set_styles(self.root)
        self.n_var = tk.StringVar(value="50")
        self.tol_var = tk.StringVar(value="0.001")
        self.best_var = tk.BooleanVar(value=True)
        # room for the longest number, like -0.00062217563
        table_font = tkfont.Font(self.root, ("Consolas", 11))
        self.wide_col = table_font.measure("0" * 16)
        self.index = 0
        self.buttons = []
        self.forms = []
        self.fields = []
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(0, weight=1)
        self.build_sidebar()
        self.build_main()
        self.root.bind("<Return>", lambda event: self.solve())
        self.show(0)
        self.root.update_idletasks()
        width = self.root.winfo_reqwidth()
        height = self.root.winfo_reqheight()
        self.root.geometry(f"{width}x{height}")  # same size for all methods
        self.root.minsize(width, height * 3 // 4)

    def build_sidebar(self):
        side = tk.Frame(self.root, bg=SIDE)
        side.grid(row=0, column=0, sticky="ns")
        tk.Label(side, text="Numerical\nMethods", bg=SIDE, fg="white",
                 justify="left", font=("Segoe UI Semibold", 16)
                 ).pack(anchor="w", padx=20, pady=(24, 20))
        for i, method in enumerate(METHODS):
            button = tk.Button(side, text=method[0], anchor="w", bd=0,
                               relief="flat", bg=SIDE, fg=SIDE_TEXT,
                               activebackground=SIDE_ON,
                               activeforeground="white", cursor="hand2",
                               font=("Segoe UI", 11), padx=20, pady=9,
                               command=lambda i=i: self.show(i))
            button.pack(fill="x")
            self.buttons.append(button)

    def build_main(self):
        main = ttk.Frame(self.root, padding=(28, 22))
        main.grid(row=0, column=1, sticky="nsew")
        main.columnconfigure(0, weight=1)
        main.rowconfigure(4, weight=1)
        self.title = ttk.Label(main, style="Title.TLabel")
        self.title.grid(row=0, column=0, sticky="w")
        self.formula = ttk.Label(main, style="Formula.TLabel")
        self.formula.grid(row=1, column=0, sticky="w", pady=(2, 16))

        border = tk.Frame(main, bg=CARD, highlightthickness=1,
                          highlightbackground=LINE)
        border.grid(row=2, column=0, sticky="ew")
        card = ttk.Frame(border, style="Card.TFrame", padding=18)
        card.pack(fill="x")
        card.columnconfigure(0, weight=1)
        for method in METHODS:
            self.build_form(card, method)
        self.options = ttk.Frame(card, style="Card.TFrame")
        self.options.grid(row=1, column=0, sticky="w", pady=(14, 0))
        self.add_field(self.options, 0, "Iterations", self.n_var, 10)
        self.add_field(self.options, 1, "Tolerance %", self.tol_var, 10)
        tk.Checkbutton(self.options, text="Stop at best root",
                       variable=self.best_var, bg=CARD, fg=TEXT,
                       activebackground=CARD, selectcolor=CARD,
                       font=("Segoe UI", 10)
                       ).grid(row=1, column=2, padx=(6, 0))
        ttk.Button(card, text="Solve", style="Solve.TButton",
                   cursor="hand2", command=self.solve
                   ).grid(row=1, column=0, sticky="se", pady=(14, 0))

        self.result = ttk.Label(main, style="Result.TLabel")
        self.result.grid(row=3, column=0, sticky="w", pady=(18, 10))
        box = ttk.Frame(main)
        box.grid(row=4, column=0, sticky="nsew")
        box.columnconfigure(0, weight=1)
        box.rowconfigure(0, weight=1)
        self.table = ttk.Treeview(box, show="headings", height=11)
        self.table.grid(row=0, column=0, sticky="nsew")
        self.table.tag_configure("stripe", background=STRIPE)
        self.scroll = ttk.Scrollbar(box, command=self.table.yview)
        self.scroll.grid(row=0, column=1, sticky="ns")
        self.table.configure(yscrollcommand=self.update_scroll)

    def update_scroll(self, first, last):
        # hide the scrollbar when all rows fit
        if float(first) <= 0 and float(last) >= 1:
            self.scroll.grid_remove()
        else:
            self.scroll.grid()
        self.scroll.set(first, last)

    def build_form(self, card, method):
        form = ttk.Frame(card, style="Card.TFrame")
        form.grid(row=0, column=0, sticky="ew")
        form_vars = []
        for col, (label, default) in enumerate(method[3]):
            var = tk.StringVar(value=default)
            wide = label == "f(x)" or "values" in label
            gap = 0 if col == len(method[3]) - 1 else 12
            self.add_field(form, col, label, var, 26 if wide else 10, gap)
            form.columnconfigure(col, weight=1 if wide else 0)
            form_vars.append(var)
        self.forms.append(form)
        self.fields.append(form_vars)

    def add_field(self, parent, col, label, var, width, gap=12):
        ttk.Label(parent, text=label, style="Field.TLabel"
                  ).grid(row=0, column=col, sticky="w", pady=(0, 4))
        ttk.Entry(parent, textvariable=var, width=width,
                  font=("Consolas", 12)
                  ).grid(row=1, column=col, sticky="ew", padx=(0, gap))

    def show(self, index):
        self.index = index
        name, func, formula, _ = METHODS[index]
        self.title.configure(text=name)
        self.formula.configure(text=formula)
        for i, button in enumerate(self.buttons):
            if i == index:
                button.configure(bg=SIDE_ON, fg="white")
                self.forms[i].grid()
            else:
                button.configure(bg=SIDE, fg=SIDE_TEXT)
                self.forms[i].grid_remove()
        if func in NO_ITERATIONS:
            self.options.grid_remove()
        else:
            self.options.grid()
        self.solve()

    def calculate(self):
        _, func, _, specs = METHODS[self.index]
        values = [var.get() for var in self.fields[self.index]]
        if func == methods.regression:
            return func(to_list(values[0]), to_list(values[1]))
        if func == methods.trapezoidal:
            a = methods.to_num(values[1])
            b = methods.to_num(values[2])
            return func(values[0], a, b, read_number(values[3], "n", int))
        nums = []
        for (label, _), text in zip(specs[1:], values[1:]):
            nums.append(read_number(text, label))
        n = read_number(self.n_var.get(), "Iterations", int)
        tol = read_number(self.tol_var.get(), "Tolerance")
        return func(values[0], *nums, n, tol, self.best_var.get())

    def solve(self):
        self.table.delete(*self.table.get_children())
        try:
            head, rows, info = self.calculate()
        except ValueError as err:
            self.table.configure(columns=())
            self.result.configure(text=f"Error: {err}", foreground=ACCENT)
            return
        self.result.configure(text=info, foreground=TEXT)
        self.table.configure(columns=head)
        for name in head:
            self.table.heading(name, text=name, anchor="e")
            width = self.wide_col
            if name in ("Iter", "i"):
                width = self.wide_col // 2
            self.table.column(name, anchor="e", width=width, minwidth=width)
        for i, row in enumerate(rows):
            cells = [f"{value:.8g}" for value in row]
            tag = "stripe" if i % 2 else ""
            self.table.insert("", "end", values=cells, tags=(tag,))


def main():
    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)  # sharp text
    except (AttributeError, OSError):
        pass
    App().root.mainloop()


if __name__ == "__main__":
    main()
