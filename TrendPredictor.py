import pandas as pd
import math

class TrendPredictor:
    def predict_trend(self, combined_data):
        print("\n--- Predicting Trends ---")
        trend_scores = {}

        # Helper: return a DataFrame if key exists; otherwise, return an empty DataFrame.
        def get_df(key):
            df = combined_data.get(key)
            if df is None or not isinstance(df, pd.DataFrame):
                return pd.DataFrame()
            return df

        billboard_df   = get_df('billboard')
        reddit_df      = get_df('reddit')
        spotify_df     = get_df('spotify')
        lastfm_df      = get_df('lastfm')
        musicbrainz_df = get_df('musicbrainz')

        if not billboard_df.empty and 'rank' in billboard_df.columns:
            trend_scores['billboard_score'] = billboard_df['rank'].mean()
        else:
            trend_scores['billboard_score'] = 0

        if not reddit_df.empty and 'reddit_mentions' in reddit_df.columns:
            trend_scores['reddit_score'] = reddit_df.iloc[-1]['reddit_mentions']
        else:
            trend_scores['reddit_score'] = 0

        if not spotify_df.empty:
            trend_scores['spotify_score'] = spotify_df.iloc[-1].get('popularity', 0)
        else:
            trend_scores['spotify_score'] = 0

        if not lastfm_df.empty:
            lastfm_row = lastfm_df.iloc[-1]
            raw_lastfm = lastfm_row.get('scrobbles', 0)
            try:
                raw_lastfm = int(raw_lastfm)
            except Exception:
                raw_lastfm = 0
            # Normalize Last.fm score by dividing by 10 million.
            normalized_lastfm = raw_lastfm / 1e7  
            trend_scores['lastfm_score'] = normalized_lastfm
        else:
            trend_scores['lastfm_score'] = 0

        if not musicbrainz_df.empty and 'release_count' in musicbrainz_df.columns:
            trend_scores['musicbrainz_score'] = musicbrainz_df.iloc[-1].get('release_count', 0)
        else:
            trend_scores['musicbrainz_score'] = 0

        print("Trend scores:", trend_scores)
        overall_score = sum(trend_scores.values())
        prediction = "Increasing" if overall_score < 50 else "Decreasing"
        return {
            "trend_scores": trend_scores,
            "overall_score": overall_score,
            "prediction": prediction
        }

if __name__ == "__main__":
    # Dummy combined_data for testing purposes
    import pandas as pd
    dummy_data = {
        'billboard': pd.DataFrame({'rank': [11, 12]}),
        'reddit': pd.DataFrame({'reddit_mentions': [245]}),
        'spotify': pd.DataFrame({'popularity': [98]}),
        'lastfm': pd.DataFrame({'scrobbles': [850409736]}),
        'musicbrainz': pd.DataFrame({'release_count': [100]})
    }
    tp = TrendPredictor()
    pred = tp.predict_trend(dummy_data)
    print("Overall:", pred)
