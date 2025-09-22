"""
Custom exceptions for the Music Trend Analyzer.

This module defines custom exception classes for better error handling
and more specific error reporting throughout the application.
"""


class MusicTrendAnalyzerError(Exception):
    """Base exception class for Music Trend Analyzer."""
    pass


class APIError(MusicTrendAnalyzerError):
    """Raised when an API call fails."""
    
    def __init__(self, api_name: str, message: str, status_code: int = None):
        self.api_name = api_name
        self.status_code = status_code
        super().__init__(f"{api_name} API Error: {message}")


class AuthenticationError(MusicTrendAnalyzerError):
    """Raised when API authentication fails."""
    
    def __init__(self, api_name: str, message: str = "Authentication failed"):
        self.api_name = api_name
        super().__init__(f"{api_name} Authentication Error: {message}")


class DataProcessingError(MusicTrendAnalyzerError):
    """Raised when data processing fails."""
    
    def __init__(self, operation: str, message: str):
        self.operation = operation
        super().__init__(f"Data Processing Error in {operation}: {message}")


class ConfigurationError(MusicTrendAnalyzerError):
    """Raised when configuration is invalid or missing."""
    
    def __init__(self, setting: str, message: str):
        self.setting = setting
        super().__init__(f"Configuration Error for {setting}: {message}")


class ArtistNotFoundError(MusicTrendAnalyzerError):
    """Raised when an artist is not found in a data source."""
    
    def __init__(self, artist: str, source: str):
        self.artist = artist
        self.source = source
        super().__init__(f"Artist '{artist}' not found in {source}")
