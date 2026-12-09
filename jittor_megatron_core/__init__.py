"""Optional integration. Importing this package activates no runtime or patch."""
from .adapter import register

__all__ = ["register"]
