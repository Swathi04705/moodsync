import requests
import random

ITUNES_SEARCH_URL = "https://itunes.apple.com/search"

def get_song_by_mood(mood):

    mood_keywords = {
        "happy": random.choice([
            "happy pop",
            "feel good hits",
            "dance party",
            "summer vibes",
            "upbeat indie",
            "celebration songs"
        ]),

        "calm": random.choice([
            "chill acoustic",
            "lofi chill",
            "instrumental calm",
            "ambient relax",
            "peaceful piano",
            "soft jazz"
        ]),

        "energetic": random.choice([
            "workout edm",
            "gym motivation",
            "hype rap",
            "power pop",
            "high energy dance",
            "pump up songs"
        ]),

        "sad": random.choice([
            "sad pop",
            "acoustic heartbreak",
            "melancholy indie",
            "slow rnb",
            "emotional ballad",
            "sad lofi",
            "breakup songs"
        ])
    }

    query = mood_keywords.get(mood, "pop")

    response = requests.get(
        ITUNES_SEARCH_URL,
        params={
            "term": query,
            "entity": "song",
            "limit": 10
        }
    )

    data = response.json()

    if data.get("resultCount", 0) == 0:
        return {
            "results": []
        }

    return {
        "results": [
            {
                "song": track.get("trackName"),
                "artist": track.get("artistName"),
                "preview": track.get("previewUrl"),
            }
            for track in data["results"]
        ]
    }
