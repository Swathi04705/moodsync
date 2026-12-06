
import requests
import random

ITUNES_SEARCH_URL = "https://itunes.apple.com/search"

MOOD_KEYWORDS = {
    "happy": [
        "happy pop",
        "feel good hits",
        "dance party",
        "summer vibes",
        "upbeat indie",
        "celebration songs"
    ],
    "calm": [
        "chill acoustic",
        "lofi chill",
        "instrumental calm",
        "ambient relax",
        "peaceful piano",
        "soft jazz"
    ],
    "energetic": [
        "workout edm",
        "gym motivation",
        "hype rap",
        "power pop",
        "high energy dance",
        "pump up songs"
    ],
    "sad": [
        "sad pop",
        "acoustic heartbreak",
        "melancholy indie",
        "slow rnb",
        "emotional ballad",
        "sad lofi",
        "breakup songs"
    ]
}


def get_song_by_mood(mood):
    mood = mood.lower().strip()

    keywords = MOOD_KEYWORDS.get(mood)

    if not keywords:
        return {"results": [], "message": "Invalid mood"}

    query = random.choice(keywords)

    try:
        response = requests.get(
            ITUNES_SEARCH_URL,
            params={
                "term": query,
                "entity": "song",
                "limit": 25,
                "country": "IN"
            },
            timeout=10
        )

        response.raise_for_status()
        data = response.json()

        # Keep only tracks with playable previews
        playable_tracks = [
            track for track in data.get("results", [])
            if track.get("previewUrl")
        ]

        return {
            "results": [
                {
                    "song": track.get("trackName"),
                    "artist": track.get("artistName"),
                    "preview": track.get("previewUrl"),
                    "artwork": track.get("artworkUrl100")
                }
                for track in playable_tracks[:10]
            ]
        }

    except requests.RequestException as error:
        print("iTunes API error:", error)
        return {"results": [], "message": "Music service unavailable"}
    except ValueError as error:
        print("Invalid API response:", error)
        return {"results": [], "message": "Invalid music service response"}
