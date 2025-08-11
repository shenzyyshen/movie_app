# omdb_api.py
import requests
from config import OMDB_API_KEY

def fetch_movie_from_omdb(title):
    try:
        url = f"http://www.omdbapi.com/?apikey={OMDB_API_KEY}&t={title}"
        response = requests.get(url)
        data = response.json()

        if data.get("Response") == "False":
            return None  # Movie not found

        return {
            "title": data["Title"],
            "year": int(data["Year"]),
            "rating": float(data["imdbRating"]),
            "poster_url": data["Poster"]
        }

    except requests.exceptions.RequestException as e:
        print("Error connecting to OMDb API:", e)
        return None
