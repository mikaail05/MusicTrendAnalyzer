"""
Main entry point for the Music Trend Analyzer application.

This module provides the command-line interface for analyzing music artist trends
across multiple platforms including Spotify, Reddit, Billboard, Last.fm, and MusicBrainz.
"""

import sys
from typing import Dict, Any, Optional
from datetime import datetime
import pandas as pd
from dotenv import load_dotenv

from DataIntegrator import DataIntegrator
from TrendPredictor import TrendPredictor
from utils.logger import setup_logger, get_logger
from utils.exceptions import (
    MusicTrendAnalyzerError,
    APIError,
    AuthenticationError,
    ConfigurationError
)

# Load environment variables
load_dotenv()

# Set up logging
logger = setup_logger()


def format_metric(value: Any, default: str = "N/A") -> str:
    """
    Format a metric value for display, handling None and empty values.
    
    Args:
        value: The value to format.
        default: Default string to return if value is None or empty.
        
    Returns:
        str: Formatted value or default string.
    """
    if value is None or value == "":
        return default
    
    if isinstance(value, (int, float)) and value > 1000:
        return f"{value:,}"
    
    return str(value)


def extract_metrics(combined_data: Dict[str, pd.DataFrame]) -> Dict[str, Any]:
    """
    Extract key metrics from combined data for the trend snapshot.
    
    Args:
        combined_data: Dictionary containing DataFrames from all data sources.
        
    Returns:
        Dict[str, Any]: Dictionary containing extracted metrics.
    """
    logger.debug("Extracting metrics from combined data")
    metrics = {}
    
    try:
        # Billboard metrics
        billboard_df = combined_data.get('billboard')
        if billboard_df is not None and not billboard_df.empty:
            best_index = billboard_df['rank'].idxmin()
            best_song = billboard_df.iloc[best_index]
            metrics['track_name'] = best_song.get('title', "N/A")
            metrics['best_billboard_rank'] = best_song.get('rank', "N/A")
        else:
            metrics['track_name'] = "N/A"
            metrics['best_billboard_rank'] = "N/A"
        
        # Reddit metrics
        reddit_df = combined_data.get('reddit')
        if reddit_df is not None and not reddit_df.empty:
            metrics['reddit_mentions'] = reddit_df.iloc[0].get('reddit_mentions', "N/A")
        else:
            metrics['reddit_mentions'] = "N/A"
        
        # Spotify metrics
        spotify_df = combined_data.get('spotify')
        if spotify_df is not None and not spotify_df.empty:
            metrics['spotify_popularity'] = spotify_df.iloc[0].get('popularity', "N/A")
        else:
            metrics['spotify_popularity'] = "N/A"
        
        # Last.fm metrics
        lastfm_df = combined_data.get('lastfm')
        if lastfm_df is not None and not lastfm_df.empty:
            metrics['lastfm_scrobbles'] = lastfm_df.iloc[0].get('scrobbles', "N/A")
        else:
            metrics['lastfm_scrobbles'] = "N/A"
        
        # MusicBrainz metrics
        musicbrainz_df = combined_data.get('musicbrainz')
        if musicbrainz_df is not None and not musicbrainz_df.empty:
            metrics['release_count'] = musicbrainz_df.iloc[0].get('release_count', "N/A")
        else:
            metrics['release_count'] = "N/A"
        
        logger.debug(f"Extracted metrics: {metrics}")
        return metrics
        
    except Exception as e:
        logger.error(f"Error extracting metrics: {e}")
        # Return default metrics on error
        return {
            'track_name': "N/A",
            'best_billboard_rank': "N/A",
            'reddit_mentions': "N/A",
            'spotify_popularity': "N/A",
            'lastfm_scrobbles': "N/A",
            'release_count': "N/A"
        }


def print_trend_snapshot(artist: str, metrics: Dict[str, Any]) -> None:
    """
    Print a formatted trend snapshot for the artist.
    
    Args:
        artist: The artist name.
        metrics: Dictionary containing extracted metrics.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    print("\nArtist Trend Snapshot")
    print("=" * 60)
    print(f"Artist Name:          {artist}")
    print(f"Track Name:           {metrics['track_name']}")
    print(f"Timestamp:            {timestamp}")
    print("=" * 60)
    print(f"Best Billboard Rank:  {format_metric(metrics['best_billboard_rank'])}")
    print(f"Reddit Mentions:      {format_metric(metrics['reddit_mentions'])}")
    print(f"Spotify Popularity:   {format_metric(metrics['spotify_popularity'])}")
    print(f"Last.fm Scrobbles:    {format_metric(metrics['lastfm_scrobbles'])}")
    print(f"MusicBrainz Releases: {format_metric(metrics['release_count'])}")
    print("=" * 60 + "\n")


def print_detailed_report(metrics: Dict[str, Any], prediction: Dict[str, Any]) -> None:
    """
    Print a detailed trend analysis report.
    
    Args:
        metrics: Dictionary containing extracted metrics.
        prediction: Dictionary containing trend predictions.
    """
    print("\n" + "=" * 60)
    print("            Detailed Trend Report")
    print("=" * 60)
    
    # Individual platform analysis
    print(f"Billboard: Best rank is {metrics['best_billboard_rank']} for '{metrics['track_name']}'.")
    print(f"Reddit: {format_metric(metrics['reddit_mentions'])} mentions indicate active engagement.")
    print(f"Spotify: Popularity score is {format_metric(metrics['spotify_popularity'])}.")
    
    lastfm_score = prediction['trend_scores'].get('lastfm_score', 0)
    print(f"Last.fm: Normalized score is {lastfm_score:.2f}.")
    print(f"MusicBrainz: Total release count is {format_metric(metrics['release_count'])}.")
    
    print("-" * 60)
    
    # Overall analysis
    overall_score = prediction["overall_score"]
    
    if overall_score < 100:
        interpretation = "Emerging positive trends are noted."
    elif overall_score < 300:
        interpretation = "Trends are stable with moderate engagement."
    else:
        interpretation = "High engagement metrics suggest established popularity."
    
    print(f"Overall Score        : {overall_score}")
    print(f"Interpretation       : {interpretation}")
    print("=" * 60 + "\n")


def integrated_main() -> None:
    """
    Main function that orchestrates the music trend analysis workflow.
    
    This function:
    1. Prompts user for artist name
    2. Integrates data from all platforms
    3. Generates trend snapshot and detailed report
    4. Provides predictive analysis
    """
    try:
        logger.info("Starting Music Trend Analyzer")
        
        # Get artist name from user
        artist = input("Enter artist name to track across platforms: ").strip()
        
        if not artist:
            error_msg = "Artist name cannot be empty."
            logger.error(error_msg)
            print(f"Error: {error_msg}")
            return
        
        logger.info(f"Starting analysis for artist: {artist}")
        print(f"\nStarting analysis for: {artist}")
        print("This may take a few moments as we gather data from multiple sources...")
        
        # Initialize data integrator and collect data
        integrator = DataIntegrator(artist)
        combined_data = integrator.integrate_data()
        
        # Extract metrics for reporting
        metrics = extract_metrics(combined_data)
        
        # Generate and display trend snapshot
        print_trend_snapshot(artist, metrics)
        
        # Generate trend predictions
        predictor = TrendPredictor()
        prediction = predictor.predict_trend(combined_data)
        
        # Display detailed report
        print_detailed_report(metrics, prediction)
        
        print("Analysis complete! Data has been saved to CSV files for future reference.")
        logger.info(f"Analysis completed successfully for artist: {artist}")
        
    except KeyboardInterrupt:
        logger.info("Analysis interrupted by user")
        print("\n\nAnalysis interrupted by user.")
        sys.exit(0)
        
    except AuthenticationError as e:
        logger.error(f"Authentication error: {e}")
        print(f"\nAuthentication Error: {e}")
        print("Please check your API credentials in the .env file.")
        sys.exit(1)
        
    except APIError as e:
        logger.error(f"API error: {e}")
        print(f"\nAPI Error: {e}")
        print("Please check your internet connection and try again.")
        sys.exit(1)
        
    except ConfigurationError as e:
        logger.error(f"Configuration error: {e}")
        print(f"\nConfiguration Error: {e}")
        print("Please check your configuration settings.")
        sys.exit(1)
        
    except MusicTrendAnalyzerError as e:
        logger.error(f"Application error: {e}")
        print(f"\nError: {e}")
        sys.exit(1)
        
    except Exception as e:
        logger.error(f"Unexpected error during analysis: {e}", exc_info=True)
        print(f"\nUnexpected error: {e}")
        print("Please check the log files for more details.")
        sys.exit(1)


if __name__ == "__main__":
    integrated_main()
