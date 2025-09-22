"""
Unit tests for Spotify API integration.
"""

import pytest
import pandas as pd
from unittest.mock import Mock, patch, MagicMock
from spotipy.exceptions import SpotifyException

from SpotifyAPI import SpotifyData
from utils.exceptions import APIError, AuthenticationError, ArtistNotFoundError


class TestSpotifyData:
    """Test cases for SpotifyData class."""

    @patch.dict('os.environ', {
        'SPOTIFY_CLIENT_ID': 'test_client_id',
        'SPOTIFY_CLIENT_SECRET': 'test_client_secret'
    })
    @patch('SpotifyAPI.spotipy.Spotify')
    def test_init_success(self, mock_spotify):
        """Test successful initialization."""
        spotify_data = SpotifyData()
        assert spotify_data.sp is not None
        mock_spotify.assert_called_once()

    @patch.dict('os.environ', {}, clear=True)
    def test_init_missing_credentials(self):
        """Test initialization with missing credentials."""
        with pytest.raises(AuthenticationError) as exc_info:
            SpotifyData()
        assert "Spotify credentials not found" in str(exc_info.value)

    @patch.dict('os.environ', {
        'SPOTIFY_CLIENT_ID': 'test_client_id',
        'SPOTIFY_CLIENT_SECRET': 'test_client_secret'
    })
    @patch('SpotifyAPI.spotipy.Spotify')
    def test_init_spotify_exception(self, mock_spotify):
        """Test initialization with Spotify exception."""
        mock_spotify.side_effect = SpotifyException(400, -1, "Invalid credentials")
        
        with pytest.raises(AuthenticationError):
            SpotifyData()

    @patch.dict('os.environ', {
        'SPOTIFY_CLIENT_ID': 'test_client_id',
        'SPOTIFY_CLIENT_SECRET': 'test_client_secret'
    })
    @patch('SpotifyAPI.spotipy.Spotify')
    def test_fetch_data_success(self, mock_spotify):
        """Test successful data fetching."""
        # Mock Spotify client
        mock_sp = Mock()
        mock_spotify.return_value = mock_sp
        
        # Mock search result
        mock_result = {
            'artists': {
                'items': [{
                    'id': 'test_id',
                    'name': 'Test Artist',
                    'popularity': 85,
                    'followers': {'total': 1000000}
                }]
            }
        }
        mock_sp.search.return_value = mock_result
        
        spotify_data = SpotifyData()
        result = spotify_data.fetch_data("Test Artist")
        
        assert result is not None
        assert result['name'] == 'Test Artist'
        assert result['popularity'] == 85
        assert 'date' in result
        assert 'timestamp' in result

    @patch.dict('os.environ', {
        'SPOTIFY_CLIENT_ID': 'test_client_id',
        'SPOTIFY_CLIENT_SECRET': 'test_client_secret'
    })
    @patch('SpotifyAPI.spotipy.Spotify')
    def test_fetch_data_artist_not_found(self, mock_spotify):
        """Test fetching data for non-existent artist."""
        # Mock Spotify client
        mock_sp = Mock()
        mock_spotify.return_value = mock_sp
        
        # Mock empty search result
        mock_result = {'artists': {'items': []}}
        mock_sp.search.return_value = mock_result
        
        spotify_data = SpotifyData()
        
        with pytest.raises(ArtistNotFoundError):
            spotify_data.fetch_data("Nonexistent Artist")

    @patch.dict('os.environ', {
        'SPOTIFY_CLIENT_ID': 'test_client_id',
        'SPOTIFY_CLIENT_SECRET': 'test_client_secret'
    })
    @patch('SpotifyAPI.spotipy.Spotify')
    def test_fetch_data_api_error(self, mock_spotify):
        """Test API error during data fetching."""
        # Mock Spotify client
        mock_sp = Mock()
        mock_spotify.return_value = mock_sp
        
        # Mock API exception
        mock_sp.search.side_effect = SpotifyException(500, -1, "Server error")
        
        spotify_data = SpotifyData()
        
        with pytest.raises(APIError):
            spotify_data.fetch_data("Test Artist")

    @patch.dict('os.environ', {
        'SPOTIFY_CLIENT_ID': 'test_client_id',
        'SPOTIFY_CLIENT_SECRET': 'test_client_secret'
    })
    @patch('SpotifyAPI.spotipy.Spotify')
    @patch('SpotifyAPI.pd.read_csv')
    @patch('SpotifyAPI.time.sleep')
    def test_track_trends_success(self, mock_sleep, mock_read_csv, mock_spotify):
        """Test successful trend tracking."""
        # Mock Spotify client and data
        mock_sp = Mock()
        mock_spotify.return_value = mock_sp
        
        mock_result = {
            'artists': {
                'items': [{
                    'id': 'test_id',
                    'name': 'Test Artist',
                    'popularity': 85
                }]
            }
        }
        mock_sp.search.return_value = mock_result
        
        # Mock existing CSV data
        existing_data = pd.DataFrame([{'name': 'Test Artist', 'popularity': 80}])
        mock_read_csv.return_value = existing_data
        
        spotify_data = SpotifyData()
        
        with patch.object(spotify_data, 'get_csv_filename', return_value='test.csv'):
            with patch('SpotifyAPI.pd.DataFrame.to_csv') as mock_to_csv:
                result = spotify_data.track_trends("Test Artist")
                
                assert isinstance(result, pd.DataFrame)
                assert len(result) == 2  # existing + new data
                mock_to_csv.assert_called_once()

    @patch.dict('os.environ', {
        'SPOTIFY_CLIENT_ID': 'test_client_id',
        'SPOTIFY_CLIENT_SECRET': 'test_client_secret'
    })
    @patch('SpotifyAPI.spotipy.Spotify')
    def test_get_artist_popularity_success(self, mock_spotify):
        """Test getting artist popularity."""
        # Mock Spotify client
        mock_sp = Mock()
        mock_spotify.return_value = mock_sp
        
        mock_result = {
            'artists': {
                'items': [{
                    'id': 'test_id',
                    'name': 'Test Artist',
                    'popularity': 85
                }]
            }
        }
        mock_sp.search.return_value = mock_result
        
        spotify_data = SpotifyData()
        popularity = spotify_data.get_artist_popularity("Test Artist")
        
        assert popularity == 85

    @patch.dict('os.environ', {
        'SPOTIFY_CLIENT_ID': 'test_client_id',
        'SPOTIFY_CLIENT_SECRET': 'test_client_secret'
    })
    @patch('SpotifyAPI.spotipy.Spotify')
    def test_get_artist_popularity_not_found(self, mock_spotify):
        """Test getting popularity for non-existent artist."""
        # Mock Spotify client
        mock_sp = Mock()
        mock_spotify.return_value = mock_sp
        
        mock_result = {'artists': {'items': []}}
        mock_sp.search.return_value = mock_result
        
        spotify_data = SpotifyData()
        popularity = spotify_data.get_artist_popularity("Nonexistent Artist")
        
        assert popularity is None
