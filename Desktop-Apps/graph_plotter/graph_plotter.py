import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import os
import sys
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

ALLOWED_FUNCS = {
    "sin": np.sin,
    "cos": np.cos,
    "tan": np.tan,
    "arcsin": np.arcsin,
    "arccos": np.arccos,
    "arctan": np.arctan,
    "sinh": np.sinh,
    "cosh": np.cosh,
    "tanh": np.tanh,
    "exp": np.exp,
    "log": np.log,
    "log10": np.log10,
    "sqrt": np.sqrt,
    "abs": np.abs,
    "pi": np.pi,
    "e": np.e,
    "square": np.square
}

class SplashScreen(tk.Toplevel):
    """A frameless splash screen that appears during application startup."""
    def __init__(self, parent):
        super().__init__(parent)
        self.overrideredirect(True)
        self.attributes("-topmost", True)

        # Dimensions and centering
        width, height = 450, 280
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")

        # UI Styling
        self.configure(bg="#1976d2") # Blue border color
        
        self.main_frame = tk.Frame(self, bg="#ffffff")
        # Place an inner white frame with a 2px margin
        self.main_frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER, relwidth=0.99, relheight=0.985)

        # Content
        tk.Label(
            self.main_frame, 
            text="Graph Plotter", 
            font=("Helvetica", 28, "bold"), 
            bg="#ffffff", 
            fg="#1976d2"
        ).pack(pady=(40, 5))
        
        tk.Label(
            self.main_frame, 
            text="Scientific Visualization Suite", 
            font=("Helvetica", 10), 
            bg="#ffffff", 
            fg="#666666"
        ).pack()

        self.progress = ttk.Progressbar(
            self.main_frame, 
            orient=tk.HORIZONTAL, 
            length=320, 
            mode='determinate'
        )
        self.progress.pack(pady=(40, 10))
        
        self.status_var = tk.StringVar(value="Initializing modules...")
        tk.Label(
            self.main_frame, 
            textvariable=self.status_var, 
            font=("Helvetica", 9), 
            bg="#ffffff", 
            fg="#999999"
        ).pack()

    def update_status(self, value, status):
        """Updates the progress bar and status text."""
        self.progress['value'] = value
        self.status_var.set(status)
        self.update()

class GraphPlotterApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.withdraw()  # Hide main window during splash
        
        self.splash = SplashScreen(self)
        self._loading_sequence()

    def _loading_sequence(self):
        """Simulates a professional loading sequence."""
        steps = [
            (20, "Loading NumPy and Matplotlib..."),
            (40, "Registering mathematical functions..."),
            (60, "Configuring GUI theme..."),
            (80, "Preparing canvas environment..."),
            (100, "Starting application...")
        ]
        
        def process_step(idx):
            if idx < len(steps):
                val, status = steps[idx]
                self.splash.update_status(val, status)
                self.after(600, lambda: process_step(idx + 1))
            else:
                self.after(200, self._initialize_main_app)

        process_step(0)

    def _initialize_main_app(self):
        """Destroys splash and sets up the main application window."""
        self.splash.destroy()
        
        self.title("Graph Plotter")
        try:
            self.iconbitmap(resource_path("app_icon.ico"))
        except tk.TclError:
            pass
        
        width, height = 980, 640
        self.minsize(900, 600)
        
        # Center the main window
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")

        self._build_ui()
        self.deiconify() # Reveal the main window

    def _build_ui(self):
        main = ttk.Frame(self, padding=12)
        main.pack(fill=tk.BOTH, expand=True)

        controls = ttk.Frame(main)
        controls.pack(fill=tk.X)

        ttk.Label(controls, text="y =").grid(row=0, column=0, sticky=tk.W, padx=(0, 6))
        self.expr_var = tk.StringVar(value="sin(x)")
        expr_entry = ttk.Entry(controls, textvariable=self.expr_var, width=40)
        expr_entry.grid(row=0, column=1, sticky=tk.W, padx=(0, 12))

        ttk.Label(controls, text="x min").grid(row=0, column=2, sticky=tk.W, padx=(0, 6))
        self.xmin_var = tk.StringVar(value="-5")
        ttk.Entry(controls, textvariable=self.xmin_var, width=10).grid(row=0, column=3, sticky=tk.W, padx=(0, 12))

        ttk.Label(controls, text="x max").grid(row=0, column=4, sticky=tk.W, padx=(0, 6))
        self.xmax_var = tk.StringVar(value="5")
        ttk.Entry(controls, textvariable=self.xmax_var, width=10).grid(row=0, column=5, sticky=tk.W, padx=(0, 12))

        ttk.Label(controls, text="y min").grid(row=0, column=6, sticky=tk.W, padx=(0, 6))
        self.ymin_var = tk.StringVar(value="null")
        ttk.Entry(controls, textvariable=self.ymin_var, width=10).grid(row=0, column=7, sticky=tk.W, padx=(0, 12))

        ttk.Label(controls, text="y max").grid(row=0, column=8, sticky=tk.W, padx=(0, 6))
        self.ymax_var = tk.StringVar(value="null")
        ttk.Entry(controls, textvariable=self.ymax_var, width=10).grid(row=0, column=9, sticky=tk.W, padx=(0, 12))

        ttk.Label(controls, text="points").grid(row=0, column=10, sticky=tk.W, padx=(0, 6))
        self.points_var = tk.StringVar(value="600")
        ttk.Entry(controls, textvariable=self.points_var, width=8).grid(row=0, column=11, sticky=tk.W, padx=(0, 12))

        plot_btn = ttk.Button(controls, text="Plot", command=self._plot)
        plot_btn.grid(row=0, column=12, sticky=tk.W)

        clear_btn = ttk.Button(controls, text="Clear", command=self._clear)
        clear_btn.grid(row=0, column=13, sticky=tk.W, padx=(8, 0))

        hint_text = ", ".join(ALLOWED_FUNCS.keys())
        hint = ttk.Label(
            controls,
            text=f"Functions: {hint_text}",
            foreground="#555555",
        )
        hint.grid(row=1, column=0, columnspan=14, sticky=tk.W, pady=(6, 0))

        controls.columnconfigure(1, weight=1)

        plot_frame = ttk.Frame(main)
        plot_frame.pack(fill=tk.BOTH, expand=True, pady=(10, 0))

        self.figure = Figure(figsize=(5, 4), dpi=100)
        self.ax = self.figure.add_subplot(111)
        self.ax.set_title("y = f(x)")
        self.ax.set_xlabel("x")
        self.ax.set_ylabel("y")
        self.ax.grid(True, alpha=0.3)

        self.canvas = FigureCanvasTkAgg(self.figure, master=plot_frame)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        self._setup_axes()

    def _setup_axes(self, title="y = f(x)"):
        self.ax.set_title(title)
        self.ax.set_xlabel("x")
        self.ax.set_ylabel("y")
        self.ax.grid(True, alpha=0.3)
        self.ax.axhline(0, color="black", linewidth=1.5, alpha=0.5)
        self.ax.axvline(0, color="black", linewidth=1.5, alpha=0.5)

    def _parse_float(self, value, label):
        try:
            return float(value)
        except ValueError as exc:
            raise ValueError(f"Invalid {label} value: {value}") from exc

    def _parse_int(self, value, label):
        try:
            return int(value)
        except ValueError as exc:
            raise ValueError(f"Invalid {label} value: {value}") from exc

    def _parse_optional_float(self, value, label):
        cleaned = value.strip()
        if not cleaned or cleaned.lower() == "null":
            return None
        return self._parse_float(cleaned, label)

    def _safe_eval(self, expr, x_values):
        allowed = dict(ALLOWED_FUNCS)
        allowed["x"] = x_values
        expr = expr.replace("^", "**")
        return eval(expr, {"__builtins__": {}}, allowed)

    def _plot(self):
        expr = self.expr_var.get().strip()
        if not expr:
            messagebox.showwarning("Missing expression", "Enter a function for y.")
            return

        try:
            x_min = self._parse_float(self.xmin_var.get().strip(), "x min")
            x_max = self._parse_float(self.xmax_var.get().strip(), "x max")
            ymin = self._parse_optional_float(self.ymin_var.get(), "y min")
            ymax = self._parse_optional_float(self.ymax_var.get(), "y max")
            points = self._parse_int(self.points_var.get().strip(), "points")
            if points < 2:
                raise ValueError("Points must be at least 2.")
            if x_min >= x_max:
                raise ValueError("x min must be less than x max.")
            if ymin is not None and ymax is not None and ymin >= ymax:
                raise ValueError("y min must be less than y max.")
        except ValueError as err:
            messagebox.showerror("Invalid input", str(err))
            return

        try:
            x = np.linspace(x_min, x_max, points)
            y = self._safe_eval(expr, x)
            if np.isscalar(y):
                y = np.full_like(x, y)
        except Exception as err:
            messagebox.showerror("Plot error", f"Could not evaluate expression:\n{err}")
            return

        self.ax.clear()
        self.ax.plot(x, y, color="#1976d2", linewidth=2)
        self._setup_axes(f"y = {expr}")
        if ymin is not None or ymax is not None:
            self.ax.set_ylim(bottom=ymin, top=ymax)
        self.canvas.draw()

    def _clear(self):
        self.ax.clear()
        self._setup_axes()
        self.ymin_var.set("null")
        self.ymax_var.set("null")
        self.canvas.draw()

if __name__ == "__main__":
    app = GraphPlotterApp()
    app.mainloop()
