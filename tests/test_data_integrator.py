"""
Unit tests for DataIntegrator class.
"""

import pytest
import pandas as pd
from unittest.mock import Mock, patch

from DataIntegrator import DataIntegrator


class TestDataIntegrator:
    """Test cases for DataIntegrator class."""

    @patch('DataIntegrator.BillboardData')
    @patch('DataIntegrator.RedditData')
    @patch('DataIntegrator.SpotifyData')
    @patch('DataIntegrator.LastFmData')
    @patch('DataIntegrator.MusicBrainzData')
    def test_init_success(self, mock_mb, mock_lf, mock_sp, mock_rd, mock_bb):
        """Test successful initialization."""
        integrator = DataIntegrator("Test Artist")
        
        assert integrator.artist == "Test Artist"
        assert integrator.billboard is not None
        assert integrator.reddit is not None
        assert integrator.spotify is not None
        assert integrator.lastfm is not None
        assert integrator.musicbrainz is not None

    @patch('DataIntegrator.BillboardData')
    @patch('DataIntegrator.RedditData')
    @patch('DataIntegrator.SpotifyData')
    @patch('DataIntegrator.LastFmData')
    @patch('DataIntegrator.MusicBrainzData')
    def test_integrate_data_success(self, mock_mb, mock_lf, mock_sp, mock_rd, mock_bb):
        """Test successful data integration."""
        # Mock data sources
        mock_bb_instance = Mock()
        mock_rd_instance = Mock()
        mock_sp_instance = Mock()
        mock_lf_instance = Mock()
        mock_mb_instance = Mock()
        
        mock_bb.return_value = mock_bb_instance
        mock_rd.return_value = mock_rd_instance
        mock_sp.return_value = mock_sp_instance
        mock_lf.return_value = mock_lf_instance
        mock_mb.return_value = mock_mb_instance
        
        # Mock return data
        test_df = pd.DataFrame([{'test': 'data'}])
        mock_bb_instance.track_trends.return_value = test_df
        mock_rd_instance.track_trends.return_value = test_df
        mock_sp_instance.track_trends.return_value = test_df
        mock_lf_instance.track_trends.return_value = test_df
        mock_mb_instance.track_trends.return_value = test_df
        
        integrator = DataIntegrator("Test Artist")
        result = integrator.integrate_data()
        
        assert isinstance(result, dict)
        assert len(result) == 5
        assert 'billboard' in result
        assert 'reddit' in result
        assert 'spotify' in result
        assert 'lastfm' in result
        assert 'musicbrainz' in result

    @patch('DataIntegrator.BillboardData')
    @patch('DataIntegrator.RedditData')
    @patch('DataIntegrator.SpotifyData')
    @patch('DataIntegrator.LastFmData')
    @patch('DataIntegrator.MusicBrainzData')
    def test_integrate_data_with_errors(self, mock_mb, mock_lf, mock_sp, mock_rd, mock_bb):
        """Test data integration with some sources failing."""
        # Mock data sources
        mock_bb_instance = Mock()
        mock_rd_instance = Mock()
        mock_sp_instance = Mock()
        mock_lf_instance = Mock()
        mock_mb_instance = Mock()
        
        mock_bb.return_value = mock_bb_instance
        mock_rd.return_value = mock_rd_instance
        mock_sp.return_value = mock_sp_instance
        mock_lf.return_value = mock_lf_instance
        mock_mb.return_value = mock_mb_instance
        
        # Mock some successful and some failing sources
        test_df = pd.DataFrame([{'test': 'data'}])
        mock_bb_instance.track_trends.return_value = test_df
        mock_rd_instance.track_trends.side_effect = Exception("API Error")
        mock_sp_instance.track_trends.return_value = test_df
        mock_lf_instance.track_trends.return_value = pd.DataFrame()  # Empty
        mock_mb_instance.track_trends.side_effect = Exception("Connection Error")
        
        integrator = DataIntegrator("Test Artist")
        result = integrator.integrate_data()
        
        assert isinstance(result, dict)
        assert len(result) == 5
        # Should have empty DataFrames for failed sources
        assert isinstance(result['reddit'], pd.DataFrame)
        assert isinstance(result['musicbrainz'], pd.DataFrame)

    @patch('DataIntegrator.BillboardData')
    @patch('DataIntegrator.RedditData')
    @patch('DataIntegrator.SpotifyData')
    @patch('DataIntegrator.LastFmData')
    @patch('DataIntegrator.MusicBrainzData')
    def test_get_summary_stats(self, mock_mb, mock_lf, mock_sp, mock_rd, mock_bb):
        """Test getting summary statistics."""
        integrator = DataIntegrator("Test Artist")
        
        # Create test data
        combined_data = {
            'billboard': pd.DataFrame([{'test': 'data1'}, {'test': 'data2'}]),
            'reddit': pd.DataFrame([{'test': 'data1'}]),
            'spotify': pd.DataFrame(),  # Empty
            'lastfm': None,  # None
            'musicbrainz': pd.DataFrame([{'test': 'data1'}, {'test': 'data2'}, {'test': 'data3'}])
        }
        
        stats = integrator.get_summary_stats(combined_data)
        
        assert stats['billboard'] == 2
        assert stats['reddit'] == 1
        assert stats['spotify'] == 0
        assert stats['lastfm'] == 0
        assert stats['musicbrainz'] == 3
