"""
Basic usage example for Music Trend Analyzer.

This example demonstrates how to use the Music Trend Analyzer
to analyze trends for a specific artist.
"""

import sys
import os

# Add the parent directory to the path so we can import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from DataIntegrator import DataIntegrator
from TrendPredictor import TrendPredictor
from utils.logger import setup_logger


def analyze_artist_trends(artist_name: str):
    """
    Analyze trends for a specific artist.
    
    Args:
        artist_name (str): Name of the artist to analyze.
    """
    # Set up logging
    logger = setup_logger("example", console_output=True)
    
    try:
        logger.info(f"Starting trend analysis for: {artist_name}")
        
        # Initialize data integrator
        integrator = DataIntegrator(artist_name)
        
        # Collect data from all sources
        combined_data = integrator.integrate_data()
        
        # Get summary statistics
        stats = integrator.get_summary_stats(combined_data)
        print(f"\nData Collection Summary for {artist_name}:")
        print("-" * 50)
        for source, count in stats.items():
            print(f"{source.capitalize()}: {count} records")
        
        # Generate trend predictions
        predictor = TrendPredictor()
        prediction = predictor.predict_trend(combined_data)
        
        print(f"\nTrend Analysis Results:")
        print("-" * 50)
        print(f"Overall Score: {prediction['overall_score']}")
        print(f"Trend Scores: {prediction['trend_scores']}")
        
        logger.info("Analysis completed successfully")
        
    except Exception as e:
        logger.error(f"Error during analysis: {e}")
        print(f"Error: {e}")


def main():
    """Main function for the example."""
    # Example artists to analyze
    example_artists = [
        "Taylor Swift",
        "The Beatles",
        "Drake",
        "Billie Eilish"
    ]
    
    print("Music Trend Analyzer - Basic Usage Example")
    print("=" * 50)
    
    # Let user choose an artist or enter their own
    print("\nExample artists:")
    for i, artist in enumerate(example_artists, 1):
        print(f"{i}. {artist}")
    
    choice = input("\nEnter a number (1-4) or type an artist name: ").strip()
    
    if choice.isdigit() and 1 <= int(choice) <= len(example_artists):
        artist_name = example_artists[int(choice) - 1]
    else:
        artist_name = choice
    
    if not artist_name:
        print("No artist specified. Exiting.")
        return
    
    # Analyze the selected artist
    analyze_artist_trends(artist_name)


if __name__ == "__main__":
    main()
