"""
Unit tests for main module functions.
"""

import pytest
import pandas as pd
from unittest.mock import Mock, patch
from io import StringIO
import sys

from Main import format_metric, extract_metrics, integrated_main


class TestMainFunctions:
    """Test cases for main module functions."""

    def test_format_metric_normal_values(self):
        """Test formatting normal metric values."""
        assert format_metric(100) == "100"
        assert format_metric(1500) == "1,500"
        assert format_metric(1000000) == "1,000,000"
        assert format_metric("test") == "test"

    def test_format_metric_none_and_empty(self):
        """Test formatting None and empty values."""
        assert format_metric(None) == "N/A"
        assert format_metric("") == "N/A"
        assert format_metric(None, "Unknown") == "Unknown"

    def test_extract_metrics_complete_data(self):
        """Test extracting metrics from complete data."""
        combined_data = {
            'billboard': pd.DataFrame([
                {'title': 'Test Song', 'rank': 5},
                {'title': 'Another Song', 'rank': 10}
            ]),
            'reddit': pd.DataFrame([{'reddit_mentions': 150}]),
            'spotify': pd.DataFrame([{'popularity': 85}]),
            'lastfm': pd.DataFrame([{'scrobbles': 50000}]),
            'musicbrainz': pd.DataFrame([{'release_count': 12}])
        }
        
        metrics = extract_metrics(combined_data)
        
        assert metrics['track_name'] == 'Test Song'
        assert metrics['best_billboard_rank'] == 5
        assert metrics['reddit_mentions'] == 150
        assert metrics['spotify_popularity'] == 85
        assert metrics['lastfm_scrobbles'] == 50000
        assert metrics['release_count'] == 12

    def test_extract_metrics_empty_data(self):
        """Test extracting metrics from empty data."""
        combined_data = {
            'billboard': pd.DataFrame(),
            'reddit': pd.DataFrame(),
            'spotify': pd.DataFrame(),
            'lastfm': pd.DataFrame(),
            'musicbrainz': pd.DataFrame()
        }
        
        metrics = extract_metrics(combined_data)
        
        assert metrics['track_name'] == "N/A"
        assert metrics['best_billboard_rank'] == "N/A"
        assert metrics['reddit_mentions'] == "N/A"
        assert metrics['spotify_popularity'] == "N/A"
        assert metrics['lastfm_scrobbles'] == "N/A"
        assert metrics['release_count'] == "N/A"

    @patch('builtins.input', return_value='Test Artist')
    @patch('Main.DataIntegrator')
    @patch('Main.TrendPredictor')
    def test_integrated_main_success(self, mock_predictor_class, mock_integrator_class, mock_input):
        """Test successful main function execution."""
        # Mock DataIntegrator
        mock_integrator = Mock()
        mock_integrator_class.return_value = mock_integrator
        mock_integrator.integrate_data.return_value = {
            'billboard': pd.DataFrame([{'title': 'Test Song', 'rank': 1}]),
            'reddit': pd.DataFrame([{'reddit_mentions': 100}]),
            'spotify': pd.DataFrame([{'popularity': 90}]),
            'lastfm': pd.DataFrame([{'scrobbles': 10000}]),
            'musicbrainz': pd.DataFrame([{'release_count': 5}])
        }
        
        # Mock TrendPredictor
        mock_predictor = Mock()
        mock_predictor_class.return_value = mock_predictor
        mock_predictor.predict_trend.return_value = {
            'overall_score': 250,
            'trend_scores': {'lastfm_score': 0.75}
        }
        
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output
        
        try:
            integrated_main()
            output = captured_output.getvalue()
            
            assert "Test Artist" in output
            assert "Artist Trend Snapshot" in output
            assert "Detailed Trend Report" in output
            assert "Analysis complete!" in output
            
        finally:
            sys.stdout = sys.__stdout__

    @patch('builtins.input', return_value='')
    def test_integrated_main_empty_artist(self, mock_input):
        """Test main function with empty artist name."""
        # Capture stdout
        captured_output = StringIO()
        sys.stdout = captured_output
        
        try:
            integrated_main()
            output = captured_output.getvalue()
            
            assert "Error: Artist name cannot be empty" in output
            
        finally:
            sys.stdout = sys.__stdout__
