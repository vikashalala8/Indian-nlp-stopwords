"""
Indian Stopwords Library
------------------------
A Python library for Indian regional language stopwords.
"""

from .stopwords import get_stopwords
from .utils import (
    remove_stopwords,
    count_stopwords,
    highlight_stopwords
)

__version__ = "1.0.0"

__all__ = [
    "get_stopwords",
    "remove_stopwords",
    "count_stopwords",
    "highlight_stopwords",
]