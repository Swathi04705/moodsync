from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# VERY IMPORTANT: CORS must be added immediately after app creation
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "MoodSync backend is alive 🎧"}

from spotify_service import get_song_by_mood

@app.get("/recommend/{mood}")
def recommend(mood: str):
    return get_song_by_mood(mood)


