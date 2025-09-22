"""
Data integration module for coordinating multiple music data sources.

This module provides the DataIntegrator class that orchestrates data collection
from all available music platforms and APIs.
"""

from typing import Dict, Optional
import pandas as pd

from BillboardAPI import BillboardData
from RedditAPI import RedditData
from SpotifyAPI import SpotifyData
from LastfmAPI import LastFmData
from MusicBrainzAPI import MusicBrainzData


class DataIntegrator:
    """
    Coordinates data collection from multiple music data sources.
    
    This class manages the integration of data from various music platforms
    including Spotify, Reddit, Billboard, Last.fm, and MusicBrainz.
    """

    def __init__(self, artist: str):
        """
        Initialize the data integrator for a specific artist.
        
        Args:
            artist (str): The name of the artist to analyze.
        """
        self.artist = artist
        
        # Initialize all data sources
        try:
            self.billboard = BillboardData()
            self.reddit = RedditData()
            self.spotify = SpotifyData()
            self.lastfm = LastFmData()
            self.musicbrainz = MusicBrainzData()
        except Exception as e:
            print(f"Warning: Error initializing data sources: {e}")
            raise

    def integrate_data(self) -> Dict[str, Optional[pd.DataFrame]]:
        """
        Integrate data from all available sources.
        
        Returns:
            Dict[str, Optional[pd.DataFrame]]: Dictionary containing DataFrames
            from each data source, with source names as keys.
        """
        print(f"\n--- Integrating Data for {self.artist} ---")
        
        combined = {}
        
        # Define data sources and their methods
        sources = [
            ('billboard', self.billboard),
            ('reddit', self.reddit),
            ('spotify', self.spotify),
            ('lastfm', self.lastfm),
            ('musicbrainz', self.musicbrainz)
        ]
        
        # Collect data from each source
        for source_name, source_instance in sources:
            try:
                print(f"Collecting {source_name} data...")
                data = source_instance.track_trends(self.artist)
                combined[source_name] = data
                
                if data is not None and not data.empty:
                    print(f"✓ {source_name}: {len(data)} records collected")
                else:
                    print(f"⚠ {source_name}: No data found")
                    
            except Exception as e:
                print(f"✗ {source_name}: Error collecting data - {e}")
                combined[source_name] = pd.DataFrame()
        
        print(f"--- Data Integration Complete for {self.artist} ---\n")
        return combined

    def get_summary_stats(self, combined_data: Dict[str, Optional[pd.DataFrame]]) -> Dict[str, int]:
        """
        Get summary statistics for the integrated data.
        
        Args:
            combined_data: Dictionary containing DataFrames from all sources.
            
        Returns:
            Dict[str, int]: Dictionary containing record counts for each source.
        """
        stats = {}
        
        for source_name, data in combined_data.items():
            if data is not None and not data.empty:
                stats[source_name] = len(data)
            else:
                stats[source_name] = 0
        
        return stats
