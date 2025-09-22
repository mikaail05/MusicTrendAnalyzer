# Music Trend Analyzer

A comprehensive Python application that tracks and analyzes music artist trends across multiple platforms including Spotify, Reddit, Billboard, Last.fm, and MusicBrainz.

## 🎵 Overview

The Music Trend Analyzer provides real-time insights into artist popularity by aggregating data from various music platforms and social media sources. It generates detailed trend reports and predictions to help understand an artist's current market position and trajectory.

## ✨ Features

- **Multi-Platform Data Integration**: Collects data from 5 major music platforms
- **Real-Time Trend Analysis**: Generates comprehensive artist trend snapshots
- **Predictive Analytics**: Uses machine learning techniques to predict future trends
- **Data Persistence**: Saves historical data to CSV files for trend tracking
- **Modular Architecture**: Easy to extend with additional data sources

## 🏗️ Architecture

The project follows a modular, object-oriented design:

\`\`\`
Music Trend Analyzer/
├── Main.py                 # Entry point and user interface
├── DataIntegrator.py       # Coordinates data collection from all APIs
├── TrendPredictor.py       # Analyzes data and generates predictions
├── MusicDataSource.py      # Abstract base class for data sources
├── SpotifyAPI.py          # Spotify Web API integration
├── RedditAPI.py           # Reddit API integration using PRAW
├── BillboardAPI.py        # Billboard chart data collection
├── LastfmAPI.py           # Last.fm scrobble data integration
└── MusicBrainzAPI.py      # MusicBrainz metadata integration
\`\`\`

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- API credentials for:
  - Spotify Web API
  - Reddit API (PRAW)
  - Last.fm API
  - MusicBrainz API (optional)

### Installation

1. Clone the repository:
\`\`\`bash
git clone https://github.com/yourusername/music-trend-analyzer.git
cd music-trend-analyzer
\`\`\`

2. Install dependencies:
\`\`\`bash
pip install -r requirements.txt
\`\`\`

3. Set up environment variables:
\`\`\`bash
cp .env.example .env
# Edit .env with your API credentials
\`\`\`

### Usage

Run the main application:
\`\`\`bash
python Main.py
\`\`\`

Enter an artist name when prompted, and the application will:
1. Collect data from all integrated platforms
2. Generate a comprehensive trend snapshot
3. Provide predictive analysis and insights
4. Save data for historical tracking

## 📊 Sample Output

\`\`\`
Artist Trend Snapshot
============================================================
Artist Name:          Taylor Swift
Track Name:           Anti-Hero
Timestamp:            2024-01-15 14:30:22
============================================================
Best Billboard Rank:  1
Reddit Mentions:      1,247
Spotify Popularity:   95
Last.fm Scrobbles:    2,341,567
MusicBrainz Releases: 12
============================================================

============================================================
            Detailed Trend Report
============================================================
Billboard: Best rank is 1 for 'Anti-Hero'.
Reddit: 1,247 mentions indicate active engagement.
Spotify: Popularity score is 95.
Last.fm: Normalized score is 0.89.
MusicBrainz: Total release count is 12.
------------------------------------------------------------
Overall Score        : 387
Interpretation       : High engagement metrics suggest established popularity.
============================================================
\`\`\`

## 🔧 Configuration

### Environment Variables

Create a `.env` file with the following variables:

\`\`\`env
# Spotify API
SPOTIFY_CLIENT_ID=your_spotify_client_id
SPOTIFY_CLIENT_SECRET=your_spotify_client_secret

# Reddit API
REDDIT_CLIENT_ID=your_reddit_client_id
REDDIT_CLIENT_SECRET=your_reddit_client_secret
REDDIT_USER_AGENT=your_app_name

# Last.fm API
LASTFM_API_KEY=your_lastfm_api_key

# MusicBrainz (optional)
MUSICBRAINZ_USER_AGENT=your_app_name/version
\`\`\`

## 🧪 Testing

Run the test suite:
\`\`\`bash
python -m pytest tests/
\`\`\`

## 📈 Data Sources

| Platform | Data Collected | Update Frequency |
|----------|----------------|------------------|
| Spotify | Artist popularity, track data | Real-time |
| Reddit | Mentions, engagement metrics | Real-time |
| Billboard | Chart positions, rankings | Weekly |
| Last.fm | Scrobble counts, listener data | Real-time |
| MusicBrainz | Release information, metadata | Real-time |

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Spotify Web API](https://developer.spotify.com/documentation/web-api/)
- [PRAW - Python Reddit API Wrapper](https://praw.readthedocs.io/)
- [Last.fm API](https://www.last.fm/api)
- [MusicBrainz API](https://musicbrainz.org/doc/MusicBrainz_API)

## 📧 Contact

Your Name - your.email@example.com

Project Link: [https://github.com/yourusername/music-trend-analyzer](https://github.com/yourusername/music-trend-analyzer)
