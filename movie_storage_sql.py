from sqlalchemy import create_engine, text
import os

#abbsolute path of db file for clarity and consistent access
DB_PATH = os.path.abspath("movies.db")
#print(f"Using database file at: {DB_PATH}")
DB_URL = f"sqlite:///{DB_PATH}"

# db connection url using sqlite local file
DB_URL = "sqlite:///movies.db"

# Create sqlalchemt engine for db connection
engine = create_engine(DB_URL, echo=False)

# Create the movies table
with engine.begin() as connection:  # uses transaction
    connection.execute(text("""
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT UNIQUE NOT NULL,
            year INTEGER NOT NULL,
            rating REAL NOT NULL,
            poster_url TEXT
        )
    """))

def list_movies():
    """
    retrieve all moves from the db
    returns: a dict by movie title with details (year, rating, poster_url
    """
    with engine.connect() as connection:
        result = connection.execute(text("SELECT title, year, rating, poster_url FROM movies"))
        movies = result.fetchall()

    #convert sql rows into dict format for easy use
    return {
        row[0]: {
            "year": row[1],
            "rating": row[2],
            "poster_url": row[3]
        } for row in movies
    }

def add_movie(title, year, rating, poster_url=""):
    """
    add a new movie to the db
    """
    try:
        #use transaction to insert the movie
        with engine.begin() as connection:
            connection.execute(
                text("""
                    INSERT INTO movies (title, year, rating, poster_url)
                    VALUES (:title, :year, :rating, :poster_url)
                """),
                {"title": title, "year": year, "rating": rating, "poster_url": poster_url}
            )
        print(f"Movie '{title}' added to the database.")
    except Exception as e:
        #catch errors (duplicates) and print message
        print(f"Could not add movie: {e}")

def delete_movie(title):
    """
    delete movie from db
    """
    with engine.begin() as connection:
        result = connection.execute(
            text("DELETE FROM movies WHERE title = :title"),
            {"title": title}
        )
        if result.rowcount:
            print(f"Movie '{title}' deleted successfully.")
        else:
            print(f"Movie '{title}' not found.")

def update_movie(title, rating):
    """
    update the rating of an existing movie
    """
    with engine.begin() as connection:
        result = connection.execute(
            text("UPDATE movies SET rating = :rating WHERE title = :title"),
            {"title": title, "rating": rating}
        )
        if result.rowcount:
            print(f"Movie '{title}' updated successfully.")
        else:
            print(f"Movie '{title}' not found or update failed.")


