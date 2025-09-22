import pandas as pd
import time
import os
from datetime import datetime
import praw
from MusicDataSource import MusicDataSource

class RedditData(MusicDataSource):
    def __init__(self):
        # Reddit API credentials
        self.CLIENT_ID = 'RrTtUOe-KfrN_CQ_VGpo1w'
        self.CLIENT_SECRET = '8PyYCTmvPCnMJXi8xP8NAFhpi1TF5Q'
        self.USER_AGENT = 'script:artist_trend_tracker:v1.0 (by /u/TurnoverMiddle3409)'
        try:
            self.reddit = praw.Reddit(
                client_id=self.CLIENT_ID,
                client_secret=self.CLIENT_SECRET,
                user_agent=self.USER_AGENT
            )
            #print("✓ Connected to Reddit API")
        except Exception as e:
            print(f"✗ Error connecting to Reddit API: {e}")
            raise

    def fetch_data(self, artist: str, time_filter='month', limit=1000):
        print(f"\nFetching Reddit data for {artist}...")
        try:
            search_results = self.reddit.subreddit('all').search(
                query=f'"{artist}"', 
                sort='relevance', 
                time_filter=time_filter, 
                limit=limit
            )
            self.raw_data = list(search_results)
            print(f"✓ Found {len(self.raw_data)} posts")
            return self.raw_data
        except Exception as e:
            print(f"✗ Error fetching data: {e}")
            self.raw_data = []
            return []

    def parse_data(self, artist: str):
        if not hasattr(self, 'raw_data') or not self.raw_data:
            print("⚠ No data to parse. Run fetch_data() first.")
            return None
        post_count = len(self.raw_data)
        if post_count == 0:
            print(f"⚠ No posts found for {artist}")
            return None
        total_score = 0
        comments_count = 0
        subreddits = {}
        for post in self.raw_data:
            total_score += post.score
            comments_count += post.num_comments
            subreddits[post.subreddit.display_name] = subreddits.get(post.subreddit.display_name, 0) + 1
        top_subreddits = sorted(subreddits.items(), key=lambda x: x[1], reverse=True)[:3]
        top_subreddits_str = ', '.join([f"r/{sub}" for sub, _ in top_subreddits]) if top_subreddits else "None"
        self.subreddits = list(subreddits.keys())
        avg_score = total_score / post_count
        avg_comments = comments_count / post_count
        parsed_data = {
            'artist': artist,
            'reddit_mentions': post_count,
            'avg_post_score': round(avg_score, 2),
            'avg_comments': round(avg_comments, 2),
            'top_subreddits': top_subreddits_str,
            'date': datetime.today().strftime('%Y-%m-%d')
        }
        print("✓ Data parsed successfully")
        return parsed_data

    def track_trends(self, artist: str, time_filter='month'):
        self.fetch_data(artist, time_filter=time_filter)
        parsed_data = self.parse_data(artist)
        if parsed_data:
            filename = "artist_trends_reddit.csv"
            try:
                if os.path.exists(filename):
                    existing_df = pd.read_csv(filename)
                    updated_df = pd.concat([existing_df, pd.DataFrame([parsed_data])], ignore_index=True)
                else:
                    updated_df = pd.DataFrame([parsed_data])
                updated_df.to_csv(filename, index=False)
                print(f"✓ Data saved to {filename}")
                return updated_df
            except Exception as e:
                print(f"✗ Error saving data: {e}")
                return pd.DataFrame()
        return pd.DataFrame()
