"""
Abstract base class for music data sources.

This module defines the interface that all music data source implementations
must follow to ensure consistency across different API integrations.
"""

from abc import ABC, abstractmethod
from typing import Optional, Dict, Any
import pandas as pd


class MusicDataSource(ABC):
    """
    Abstract base class for music data sources.
    
    All music data source implementations (Spotify, Reddit, etc.) must inherit
    from this class and implement the required abstract methods.
    """

    @abstractmethod
    def fetch_data(self, artist: str) -> Optional[Dict[str, Any]]:
        """
        Fetch raw data for the given artist from the data source.
        
        Args:
            artist (str): The name of the artist to fetch data for.
            
        Returns:
            Optional[Dict[str, Any]]: Raw data dictionary if found, None otherwise.
        """
        pass

    @abstractmethod
    def track_trends(self, artist: str) -> pd.DataFrame:
        """
        Process data, save to CSV, and return processed trend data.
        
        This method should:
        1. Fetch data using fetch_data()
        2. Process and normalize the data
        3. Save to CSV file for historical tracking
        4. Return processed data as DataFrame
        
        Args:
            artist (str): The name of the artist to track trends for.
            
        Returns:
            pd.DataFrame: Processed trend data for the artist.
        """
        pass

    def get_csv_filename(self) -> str:
        """
        Get the CSV filename for this data source.
        
        Returns:
            str: The filename to use for CSV storage.
        """
        class_name = self.__class__.__name__.lower().replace('data', '')
        return f"artist_trends_{class_name}.csv"
