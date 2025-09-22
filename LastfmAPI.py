import pandas as pd
import requests
from datetime import datetime
from MusicDataSource import MusicDataSource

class LastFmData(MusicDataSource):
    def __init__(self):
        self.API_KEY = "f5e271a263d97a4eb7a16ecf430e8bc8"
    
    def fetch_data(self, artist: str):
        url = "http://ws.audioscrobbler.com/2.0/"
        params = {
            "method": "artist.getInfo",
            "artist": artist,
            "api_key": self.API_KEY,
            "format": "json"
        }
        try:
            response = requests.get(url, params=params)
            data = response.json().get("artist", {})
            # Get the playcount as a string, then convert to an integer.
            playcount_str = data.get("stats", {}).get("playcount", "0")
            try:
                playcount = int(playcount_str)
            except Exception:
                playcount = 0
        except Exception as e:
            print(f"Error fetching Last.fm data for {artist}: {e}")
            playcount = 0
        
        return {
            'artist': artist,
            'scrobbles': playcount,  # We use "scrobbles" as the key.
            'date': datetime.today().strftime('%Y-%m-%d')
        }
    
    def track_trends(self, artist: str):
        print(f"Fetching data for {artist} on Last.fm...")
        data = self.fetch_data(artist)
        filename = "artist_trends_lastfm.csv"
        try:
            existing_df = pd.read_csv(filename)
        except (FileNotFoundError, pd.errors.EmptyDataError):
            existing_df = pd.DataFrame()
        updated_df = pd.concat([existing_df, pd.DataFrame([data])], ignore_index=True)
        updated_df.to_csv(filename, index=False)
        print(f"Successfully updated Last.fm data for {artist}")
        return updated_df
