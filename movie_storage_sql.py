

from config import DB_URL
from sqlalchemy import create_engine, text
from sqlalchemy.exc import IntegrityError
import validators
import os

#abbsolute path of db file for clarity and consistent access
DB_PATH = os.path.abspath("movies.db")

#print(f"Using database file at: {DB_PATH}")
DB_URL = f"sqlite:///{DB_PATH}"

# sqlalchemy engine for db connection
engine = create_engine(DB_URL, echo=False)


#users table for profiles
with engine.begin() as connection:
    connection.execute(text("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL
        )
    """))

def get_username_by_id(user_id):
    """Get username from user_id."""
    with engine.connect() as conn:
        result = conn.execute(text("SELECT name FROM users WHERE id = :user_id"), {"user_id": user_id}).fetchone()
        return result[0] if result else "Unknown"

#movie table
with engine.begin() as connection:
    connection.execute(text("""
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            year INTEGER NOT NULL,
            rating REAL NOT NULL,
            poster_url TEXT,
            user_id INTEGER NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users (id),
            UNIQUE (title, user_id)
        )
    """))

#__________Movie function ________________
def list_movies(user_id):
    """
    Retrieve all movies from the db for a specific user.
    Returns: a dict by movie title with details (year, rating, poster_url).
    """
    with engine.connect() as connection:
        rows = connection.execute(
            text("""
                SELECT title, year, rating, poster_url
                FROM movies
                WHERE user_id = :user_id
            """),
            {"user_id": user_id}
        ).fetchall()

        if not rows:
            print("📢 You currently have no movies. Please select option 2 to add some!")
            return {}

        return {
            row[0]: {
                "year": row[1],
                "rating": row[2],
                "poster_url": row[3]
            }
            for row in rows
        }

def add_movie(title, year, rating, poster_url, user_id):
    """
    Add a new movie to the database.
    """
    if not title or not isinstance(title, str) or not title.strip():
        print("Error: Title must be a non-empty string.\n")
        return False
    if not isinstance(year, int) or year < 1888:
        print("Error: Year must be an integer >= 1888.\n")
        return False
    if not isinstance(rating, (int, float)) or not 0 <= rating <= 10:
        print("Error: Rating must be a number between 0 and 10.\n")
        return False
    if poster_url and not validators.url(poster_url):
        print("Error: Invalid poster URL.\n")
        return False
    try:
        with engine.begin() as connection:
            connection.execute(
                text("""
                    INSERT INTO movies (title, year, rating, poster_url, user_id)
                    VALUES (:title, :year, :rating, :poster_url, :user_id)
                """),
                {
                    "title": title,
                    "year": year,
                    "rating": rating,
                    "poster_url": poster_url,
                    "user_id": user_id
                }
            )
        print(f"Movie '{title}' added to the database.\n")
        return True
    except IntegrityError:
        print(f"Could not add movie: Movie '{title}' already exists for this user or invalid user_id.\n")
        return False
    except Exception as e:
        print(f"Could not add movie: {e}\n")
        return False

def delete_movie(title, user_id):
    """
    delete movie from active user
    """
    with engine.begin() as connection:
        result = connection.execute(
            text("""
                DELETE FROM movies
                WHERE title = :title AND user_id = :user_id
            """),
            {"title": title, "user_id": user_id}
        )
        if result.rowcount:
            print(f"Movie '{title}' deleted successfully.")
            return True
        else:
            print(f"Movie '{title}' not found.")
            return False

def update_movie(title, rating, user_id):
    """
    update the rating of an existing movie for the active user
    """
    if not isinstance(rating, (int, float)) or not 0 <= rating <= 10:
        print("Error: Rating must be a number between 0 and 10.")
        return False
    with engine.begin() as connection:
        result = connection.execute(
            text("""
                UPDATE movies
                SET rating = :rating
                WHERE title = :title AND user_id = :user_id
            """),
            {"title": title, "rating": rating, "user_id": user_id}
        )
        if result.rowcount:
            print(f"Movie '{title}' updated successfully.")
            return True
        else:
            print(f"Movie'{title}' not found or update failed")
            return False

def search_movies(user_id, query):
    """
    Search movies by title for a specific user.
    returns: a dict by movie title with details (year, rating, poster_url).
    """
    with engine.connect() as connection:
        rows = connection.execute(
            text("""
                SELECT title, year, rating, poster_url
                FROM movies
                WHERE user_id =:user_id AND title like :query
            """),
            {"user_id": user_id, "query":f"%{query}%"}
        ).fetchall()
    if not rows:
        print("No matching movies found.")
        return {}

    return{
        row[0]: {
            "year": row[1],
            "rating": row[2],
            "poster_url": row[3]
        }
        for row in rows
    }


