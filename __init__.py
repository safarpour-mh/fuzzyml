# fuzzyml/__init__.py

"""
fuzzyml: A modern Python library for fuzzy inference and interpretable prediction.
"""

__version__ = "0.1.0"

from .membership import triangular, trapezoidal, gaussian

# Optional: allow direct access like fuzzyml.triangular(...)
__all__ = [
    "__version__",
    "triangular",
    "trapezoidal",
    "gaussian",
]