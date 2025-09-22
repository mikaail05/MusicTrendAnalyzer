import billboard
import pandas as pd
import time
from datetime import datetime
from MusicDataSource import MusicDataSource

# Set global user agent for Billboard
billboard.USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/90.0.4430.93 Safari/537.36"
)

class BillboardData(MusicDataSource):
    def fetch_data(self, artist: str, chart: str = 'hot-100', date: str = None):
        try:
            print(f"Fetching Billboard chart '{chart}'" + (f" for {date}" if date else " for the current week") + "...")
            chart_data = billboard.ChartData(chart, date=date)
        except Exception as e:
            print(f"Error fetching Billboard chart data: {e}")
            return []
        matching_entries = []
        for entry in chart_data:
            if artist.lower() in entry.artist.lower():
                matching_entries.append({
                    'artist': entry.artist,
                    'title': entry.title,
                    'rank': entry.rank,
                    'peak_pos': entry.peakPos,
                    'last_pos': entry.lastPos,
                    'weeks': entry.weeks,
                    'date': datetime.today().strftime('%Y-%m-%d')
                })
        return matching_entries

    def track_trends(self, artist: str, chart: str = 'hot-100', date: str = None):
        print(f"\nTracking Billboard trends for {artist}...")
        time.sleep(1)  # Respect rate limits
        entries = self.fetch_data(artist, chart, date)
        if not entries:
            print(f"Artist '{artist}' not found on Billboard {chart} chart.")
            return pd.DataFrame()
        filename = "artist_trends_billboard.csv"
        try:
            existing_df = pd.read_csv(filename)
            updated_df = pd.concat([existing_df, pd.DataFrame(entries)], ignore_index=True)
        except FileNotFoundError:
            updated_df = pd.DataFrame(entries)
        updated_df.to_csv(filename, index=False)
        print(f"Successfully updated Billboard data for {artist}")
        return updated_df
