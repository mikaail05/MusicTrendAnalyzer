"""
Spotify API integration for music trend analysis.

This module provides functionality to fetch artist data from Spotify's Web API
and track trends over time.
"""

import os
import pandas as pd
import time
from datetime import datetime
from typing import Optional, Dict, Any
import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from spotipy.exceptions import SpotifyException
from dotenv import load_dotenv

from MusicDataSource import MusicDataSource
from utils.logger import get_logger
from utils.exceptions import APIError, AuthenticationError, ArtistNotFoundError

# Load environment variables
load_dotenv()

# Set up logging
logger = get_logger(__name__)


class SpotifyData(MusicDataSource):
    """
    Spotify API data source for artist trend tracking.
    
    This class handles authentication with Spotify's Web API and provides
    methods to fetch artist data and track popularity trends over time.
    """

    def __init__(self):
        """
        Initialize Spotify API client with credentials from environment variables.
        
        Raises:
            AuthenticationError: If required environment variables are not set
                                or authentication fails.
        """
        client_id = os.getenv('SPOTIFY_CLIENT_ID')
        client_secret = os.getenv('SPOTIFY_CLIENT_SECRET')
        
        if not client_id or not client_secret:
            error_msg = (
                "Spotify credentials not found. Please set SPOTIFY_CLIENT_ID "
                "and SPOTIFY_CLIENT_SECRET environment variables."
            )
            logger.error(error_msg)
            raise AuthenticationError("Spotify", error_msg)
        
        try:
            self.sp = spotipy.Spotify(
                auth_manager=SpotifyClientCredentials(
                    client_id=client_id,
                    client_secret=client_secret
                )
            )
            logger.info("Spotify API client initialized successfully")
            
        except SpotifyException as e:
            logger.error(f"Spotify authentication failed: {e}")
            raise AuthenticationError("Spotify", str(e))
        except Exception as e:
            logger.error(f"Failed to initialize Spotify client: {e}")
            raise APIError("Spotify", f"Client initialization failed: {e}")

    def fetch_data(self, artist: str) -> Optional[Dict[str, Any]]:
        """
        Fetch artist data from Spotify API.
        
        Args:
            artist (str): The name of the artist to search for.
            
        Returns:
            Optional[Dict[str, Any]]: Artist data if found, None otherwise.
            
        Raises:
            APIError: If the API request fails.
            ArtistNotFoundError: If the artist is not found.
        """
        try:
            logger.debug(f"Searching for artist: {artist}")
            result = self.sp.search(q=artist, type='artist', limit=1)
            
            if not result['artists']['items']:
                logger.warning(f"Artist '{artist}' not found on Spotify")
                raise ArtistNotFoundError(artist, "Spotify")
                
            artist_data = result['artists']['items'][0]
            
            # Add timestamp for trend tracking
            artist_data['date'] = datetime.today().strftime('%Y-%m-%d')
            artist_data['timestamp'] = datetime.now().isoformat()
            
            logger.info(f"Successfully fetched Spotify data for '{artist}'")
            return artist_data
            
        except ArtistNotFoundError:
            # Re-raise artist not found errors
            raise
        except SpotifyException as e:
            logger.error(f"Spotify API error for '{artist}': {e}")
            raise APIError("Spotify", str(e))
        except Exception as e:
            logger.error(f"Unexpected error fetching Spotify data for '{artist}': {e}")
            raise APIError("Spotify", f"Unexpected error: {e}")

    def track_trends(self, artist: str) -> pd.DataFrame:
        """
        Track artist trends on Spotify and save to CSV.
        
        Args:
            artist (str): The name of the artist to track.
            
        Returns:
            pd.DataFrame: DataFrame containing trend data.
        """
        logger.info(f"Starting Spotify trend tracking for: {artist}")
        
        try:
            # Add small delay to be respectful to API
            time.sleep(0.5)
            
            data = self.fetch_data(artist)
            
            if not data:
                logger.warning(f"No data available for '{artist}' on Spotify")
                return pd.DataFrame()
            
            filename = self.get_csv_filename()
            logger.debug(f"Using CSV file: {filename}")
            
            try:
                # Try to load existing data
                existing_df = pd.read_csv(filename)
                updated_df = pd.concat([existing_df, pd.DataFrame([data])], ignore_index=True)
                logger.debug(f"Appended data to existing CSV with {len(existing_df)} records")
                
            except FileNotFoundError:
                # Create new DataFrame if file doesn't exist
                updated_df = pd.DataFrame([data])
                logger.info(f"Created new CSV file: {filename}")
                
            except Exception as e:
                logger.error(f"Error reading existing CSV file: {e}")
                updated_df = pd.DataFrame([data])
            
            try:
                # Save updated data
                updated_df.to_csv(filename, index=False)
                logger.info(f"Successfully saved Spotify data for '{artist}' to {filename}")
                
            except Exception as e:
                logger.error(f"Error saving Spotify data to CSV: {e}")
                raise APIError("Spotify", f"Failed to save data: {e}")
            
            return updated_df
            
        except (APIError, ArtistNotFoundError):
            # Re-raise known exceptions
            raise
        except Exception as e:
            logger.error(f"Unexpected error in track_trends for '{artist}': {e}")
            raise APIError("Spotify", f"Trend tracking failed: {e}")

    def get_artist_popularity(self, artist: str) -> Optional[int]:
        """
        Get the current popularity score for an artist.
        
        Args:
            artist (str): The name of the artist.
            
        Returns:
            Optional[int]: Popularity score (0-100) if found, None otherwise.
        """
        try:
            data = self.fetch_data(artist)
            popularity = data.get('popularity') if data else None
            logger.debug(f"Artist '{artist}' popularity: {popularity}")
            return popularity
            
        except (APIError, ArtistNotFoundError) as e:
            logger.warning(f"Could not get popularity for '{artist}': {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error getting popularity for '{artist}': {e}")
            return None
