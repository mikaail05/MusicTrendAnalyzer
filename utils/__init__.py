"""
Utilities package for Music Trend Analyzer.
"""

from .logger import setup_logger, get_logger
from .exceptions import (
    MusicTrendAnalyzerError,
    APIError,
    AuthenticationError,
    DataProcessingError,
    ConfigurationError,
    ArtistNotFoundError
)

__all__ = [
    'setup_logger',
    'get_logger',
    'MusicTrendAnalyzerError',
    'APIError',
    'AuthenticationError',
    'DataProcessingError',
    'ConfigurationError',
    'ArtistNotFoundError'
]
