import requests
import pandas as pd
from datetime import datetime
from MusicDataSource import MusicDataSource

class MusicBrainzData(MusicDataSource):
    def __init__(self):
        self.BASE_URL = "https://musicbrainz.org/ws/2/"
        # Use your actual contact info in the User-Agent.
        self.HEADERS = {
            "User-Agent": "GroupProjectMusicData/1.0 (your-email@example.com)"
        }
    
    def fetch_data(self, artist: str):
        # First, search for the artist to get their MusicBrainz ID.
        search_url = self.BASE_URL + "artist/"
        params = {
            "query": f'artist:"{artist}"',
            "fmt": "json",
            "limit": 1
        }
        try:
            response = requests.get(search_url, params=params, headers=self.HEADERS)
            response.raise_for_status()
            search_data = response.json()
            if search_data.get("artists"):
                best_match = search_data["artists"][0]
                artist_id = best_match.get("id", "")
                # Query release groups for the artist.
                release_url = self.BASE_URL + "release-group"
                params_release = {
                    "artist": artist_id,
                    "fmt": "json",
                    "limit": 100  # This limits the number returned, but...
                }
                release_response = requests.get(release_url, params=params_release, headers=self.HEADERS)
                release_response.raise_for_status()
                release_data = release_response.json()
                # Use the 'release-group-count' if available; otherwise, use the length of the returned list.
                release_count = release_data.get("release-group-count", len(release_data.get("release-groups", [])))
            else:
                release_count = 0
        except Exception as e:
            print(f"Error fetching MusicBrainz data for {artist}: {e}")
            release_count = 0
        
        return {
            "artist": artist,
            "release_count": release_count,
            "date": datetime.today().strftime("%Y-%m-%d")
        }
    
    def track_trends(self, artist: str):
        print(f"\nFetching MusicBrainz data for {artist}...")
        data = self.fetch_data(artist)
        filename = "artist_trends_musicbrainz.csv"
        try:
            existing_df = pd.read_csv(filename)
            updated_df = pd.concat([existing_df, pd.DataFrame([data])], ignore_index=True)
        except (FileNotFoundError, pd.errors.EmptyDataError):
            updated_df = pd.DataFrame([data])
        updated_df.to_csv(filename, index=False)
        print(f"Successfully updated MusicBrainz data for {artist}")
        return updated_df
