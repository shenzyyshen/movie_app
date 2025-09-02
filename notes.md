# Dev Notes

## Architecture
- `movie_storage_sql.py` — data layer: reads/writes movie data via SQLite
- `movie_actions.py` — business logic: add, delete, update, stats, search
- `omdb_api.py` — external API layer: fetches movie data from OMDb
- `website_generator.py` — generates a static HTML page from movie data
- `active_user.py` — tracks the current user session

## OMDb API
- Fetches movie title, year, rating, and poster URL from omdbapi.com
- API key stored in config.py
- Returns None if movie is not found, caller handles the None case

## SQLite Storage
- `movie_storage_sql.py` uses SQLAlchemy or sqlite3 to persist movies
- Each user has their own movie list stored by username
- Operations: list_movies, add_movie, delete_movie, update_movie

## Website Generator
- Reads the movie list and fills in an HTML template
- Generates a personal HTML page per user (e.g. shenny.html)
- Template uses placeholder tokens replaced with actual movie data
