# Graph Plotter

A professional, interactive GUI application built with Python, Tkinter, and Matplotlib for plotting mathematical functions.

## Features
- **Interactive Plotting:** Visualize mathematical functions like `sin(x)`, `cos(x)`, `exp(x)`, and more.
- **Customizable Ranges:** Set explicit bounds for both X and Y axes.
- **Precision Control:** Adjust the number of points for smoother or faster rendering.
- **Error Handling:** Robust validation for mathematical expressions and input ranges.
- **Modern UI:** Clean interface with a centered window and responsive layout.

## Tech Stack
- **Language:** Python 3.10+
- **GUI Framework:** Tkinter
- **Mathematical Engine:** NumPy
- **Visualization:** Matplotlib

## Installation

### Prerequisites
- Python 3.10 or higher.
- `pip` package manager.

### Setup
1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd graph_plotter
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage
Run the application using:
```bash
python graph_plotter.py
```

### Expression Syntax
The plotter supports standard mathematical operations and constants:
- **Operators:** `+`, `-`, `*`, `/`, `^` (or `**`)
- **Functions:** `sin`, `cos`, `tan`, `exp`, `log`, `sqrt`, `abs`, etc.
- **Constants:** `pi`, `e`
- **Variable:** `x`

## Development
### Formatting and Linting
This project uses `black` and `isort` for consistent code style.
```bash
pip install black isort
black .
isort .
```

### Testing
Run tests using `pytest`:
```bash
pip install pytest
pytest
```

## Docker
To run the application in a container (requires an X11 server on the host):
```bash
docker build -t graph-plotter .
docker run -it --rm -e DISPLAY=$DISPLAY -v /tmp/.X11-unix:/tmp/.X11-unix graph-plotter
```

## License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
