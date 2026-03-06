import numpy as np
import pytest
from graph_plotter import ALLOWED_FUNCS

def safe_eval(expr, x_values):
    """Simplified version of the eval logic for testing."""
    allowed = dict(ALLOWED_FUNCS)
    allowed["x"] = x_values
    expr = expr.replace("^", "**")
    return eval(expr, {"__builtins__": {}}, allowed)

def test_basic_arithmetic():
    x = np.array([1, 2, 3])
    result = safe_eval("x + 2", x)
    assert np.array_equal(result, np.array([3, 4, 5]))

def test_trigonometry():
    x = np.array([0, np.pi/2, np.pi])
    result = safe_eval("sin(x)", x)
    # Use approx for float comparison
    assert result[0] == pytest.approx(0)
    assert result[1] == pytest.approx(1)
    assert result[2] == pytest.approx(0)

def test_power_operator():
    x = np.array([1, 2, 3])
    result = safe_eval("x^2", x)
    assert np.array_equal(result, np.array([1, 4, 9]))

def test_invalid_expression():
    x = np.array([1, 2, 3])
    with pytest.raises(Exception):
        safe_eval("import os", x)

def test_unauthorized_function():
    x = np.array([1, 2, 3])
    with pytest.raises(NameError):
        safe_eval("non_existent_func(x)", x)
