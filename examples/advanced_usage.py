"""
Advanced usage example for Music Trend Analyzer.

This example demonstrates advanced features like batch processing,
data visualization, and custom analysis.
"""

import sys
import os
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# Add the parent directory to the path so we can import our modules
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from DataIntegrator import DataIntegrator
from TrendPredictor import TrendPredictor
from SpotifyAPI import SpotifyData
from utils.logger import setup_logger


def batch_analyze_artists(artist_list: list):
    """
    Analyze trends for multiple artists in batch.
    
    Args:
        artist_list (list): List of artist names to analyze.
    """
    logger = setup_logger("batch_analysis")
    results = {}
    
    for artist in artist_list:
        try:
            logger.info(f"Analyzing {artist}")
            
            integrator = DataIntegrator(artist)
            combined_data = integrator.integrate_data()
            
            predictor = TrendPredictor()
            prediction = predictor.predict_trend(combined_data)
            
            results[artist] = {
                'overall_score': prediction['overall_score'],
                'trend_scores': prediction['trend_scores'],
                'data_summary': integrator.get_summary_stats(combined_data)
            }
            
            print(f"✓ Completed analysis for {artist}")
            
        except Exception as e:
            logger.error(f"Error analyzing {artist}: {e}")
            print(f"✗ Failed to analyze {artist}: {e}")
    
    return results


def visualize_popularity_trends(artist_name: str):
    """
    Create a visualization of artist popularity trends over time.
    
    Args:
        artist_name (str): Name of the artist to visualize.
    """
    try:
        spotify_data = SpotifyData()
        
        # For demonstration, we'll create sample historical data
        # In a real scenario, this would come from your CSV files
        dates = [datetime.now() - timedelta(days=x) for x in range(30, 0, -1)]
        popularity_scores = [spotify_data.get_artist_popularity(artist_name) or 50 + (x % 20) for x in range(30)]
        
        plt.figure(figsize=(12, 6))
        plt.plot(dates, popularity_scores, marker='o', linewidth=2, markersize=4)
        plt.title(f'Popularity Trend for {artist_name}', fontsize=16, fontweight='bold')
        plt.xlabel('Date', fontsize=12)
        plt.ylabel('Popularity Score', fontsize=12)
        plt.grid(True, alpha=0.3)
        plt.xticks(rotation=45)
        plt.tight_layout()
        
        # Save the plot
        filename = f"{artist_name.replace(' ', '_')}_popularity_trend.png"
        plt.savefig(filename, dpi=300, bbox_inches='tight')
        print(f"Popularity trend chart saved as: {filename}")
        
        plt.show()
        
    except Exception as e:
        print(f"Error creating visualization: {e}")


def compare_artists(artist_list: list):
    """
    Compare multiple artists across different metrics.
    
    Args:
        artist_list (list): List of artist names to compare.
    """
    print(f"\nComparing Artists: {', '.join(artist_list)}")
    print("=" * 60)
    
    comparison_data = []
    
    for artist in artist_list:
        try:
            integrator = DataIntegrator(artist)
            combined_data = integrator.integrate_data()
            
            predictor = TrendPredictor()
            prediction = predictor.predict_trend(combined_data)
            
            # Extract key metrics
            spotify_df = combined_data.get('spotify')
            spotify_popularity = spotify_df.iloc[0].get('popularity', 0) if spotify_df is not None and not spotify_df.empty else 0
            
            reddit_df = combined_data.get('reddit')
            reddit_mentions = reddit_df.iloc[0].get('reddit_mentions', 0) if reddit_df is not None and not reddit_df.empty else 0
            
            comparison_data.append({
                'Artist': artist,
                'Overall Score': prediction['overall_score'],
                'Spotify Popularity': spotify_popularity,
                'Reddit Mentions': reddit_mentions
            })
            
        except Exception as e:
            print(f"Error analyzing {artist}: {e}")
            comparison_data.append({
                'Artist': artist,
                'Overall Score': 0,
                'Spotify Popularity': 0,
                'Reddit Mentions': 0
            })
    
    # Create comparison DataFrame
    df = pd.DataFrame(comparison_data)
    print(df.to_string(index=False))
    
    # Save comparison to CSV
    filename = f"artist_comparison_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    df.to_csv(filename, index=False)
    print(f"\nComparison data saved to: {filename}")
    
    return df


def main():
    """Main function for advanced usage examples."""
    print("Music Trend Analyzer - Advanced Usage Examples")
    print("=" * 60)
    
    # Example 1: Batch Analysis
    print("\n1. Batch Analysis Example")
    print("-" * 30)
    
    pop_artists = ["Taylor Swift", "Ariana Grande", "Ed Sheeran"]
    batch_results = batch_analyze_artists(pop_artists)
    
    print("\nBatch Analysis Results:")
    for artist, data in batch_results.items():
        print(f"{artist}: Overall Score = {data['overall_score']}")
    
    # Example 2: Artist Comparison
    print("\n2. Artist Comparison Example")
    print("-" * 30)
    
    rock_artists = ["Queen", "The Beatles", "Led Zeppelin"]
    comparison_df = compare_artists(rock_artists)
    
    # Example 3: Visualization (if matplotlib is available)
    print("\n3. Visualization Example")
    print("-" * 30)
    
    try:
        visualize_popularity_trends("Taylor Swift")
    except ImportError:
        print("Matplotlib not available. Skipping visualization example.")
    except Exception as e:
        print(f"Visualization error: {e}")
    
    print("\nAdvanced usage examples completed!")


if __name__ == "__main__":
    main()
