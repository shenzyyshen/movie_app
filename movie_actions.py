import random
import requests

from config import OMDB_API_KEY
import movie_storage_sql as storage

""" movie_actions holds all actions from the movie app display menue 0 through 9 """

def list_movies(user_id):
    """
    Retrieve and print all movies in db.
    display title, year, rating and poster url.
    """
    try:
        movies = storage.list_movies(user_id)
        if not movies:
            print("You currently have no movies. please choose option 2 to add a movie ")
            return

        print(f"{len(movies)} movies in total.")
        for title, data in movies.items():
            print(f"{title} ({data['year']}): {data['rating']}")
            print(f"Poster: {data['poster_url']}")

    except Exception as e:
        print(f"Could not retrieve movies: {e}")
        return


def add_movie(user_id):
    """
    Prompt the user for a movie title, fetch data from OMDb API,
    add it to the database if valid.
    Handles API errors and basic data validation.
    """
    if not OMDB_API_KEY:
        print("OMDB API key is missing. Please check config.py.\n")
        return
    title = input("Enter movie title: ").strip()
    if not title:
        print("Movie title cannot be empty.\n")
        return
    url = f"http://www.omdbapi.com/?apikey={OMDB_API_KEY}&t={title}"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        data = response.json()
        if data["Response"] == "False":
            print(f"Error: {data['Error']}\n")
            return
        title = data.get("Title", "").strip()
        if not title:
            print("Error: Invalid title from OMDb.\n")
            return
        try:
            year = int(data.get("Year", 0))
            if year < 1888:  # First film ~1888
                print("Error: Invalid year from OMDb.\n")
                return
        except (ValueError, TypeError):
            print("Error: Invalid year format from OMDb.\n")
            return
        try:
            rating = float(data.get("imdbRating", 0.0))
            if not 0 <= rating <= 10:
                print("Error: Invalid rating from OMDb.\n")
                return
        except (ValueError, TypeError):
            print("Error: Invalid rating format from OMDb.\n")
            return
        poster_url = data.get("Poster", "") or None
        if storage.add_movie(title, year, rating, poster_url, user_id):
            print(f"'{title}' added successfully.\n")
    except requests.exceptions.RequestException as e:
        print(f"Failed to connect to OMDb API: {e}\n")
    except Exception as e:
        print(f"Unexpected error: {e}\n")

def delete_movie(user_id):
    """
    prompt user for a movie title to delete
    and remove it from db """

    title = input("Enter the name of the movie to delete: ").strip()
    movies = storage.list_movies(user_id)
    if title not in movies:
        print(f"Movie '{title}' not found in the database.\n")
        return
    try:
        storage.delete_movie(title, user_id)
        print(f"Movie '{title}' deleted successfully.\n")
    except Exception as e:
        print(f"Error deleting movie: {e}\n")

def update_movie(user_id):
    """
    prompt user for a movie title and new rating,
    then update the rating in the db
    """
    title = input("Enter the name of the movie to update: ").strip()
    movies = storage.list_movies(user_id)
    if title not in movies:
        print(f"Movie '{title}' not found in the database.\n")
        return
    try:
        rating = float(input("Enter new rating (1-10): "))
        if not 1 <= rating <= 10:
            print("Rating must be between 1 and 10.\n")
            return
        storage.update_movie(title, rating, user_id)
        print(f"Movie '{title}' updated successfully.\n")
    except ValueError:
        print("Invalid rating format. Please enter a number between 1 and 10.\n")
    except Exception as e:
        print(f"Error updating movie: {e}\n")

def show_stats(user_id):
    """
    calculate and display stats about movie in the db
    (average rating, median rating, best and worst movies)
    """
    movies = storage.list_movies(user_id)
    if not movies:
        print("No movies in the database.\n")
        return

    ratings = [data["rating"] for data in movies.values()]
    total = len(ratings)
    average = sum(ratings) / total

    sorted_ratings = sorted(ratings)
    median = (
        sorted_ratings[total // 2]
        if total % 2 == 1
        else (sorted_ratings[total // 2 - 1] + sorted_ratings[total // 2]) / 2
    )

    max_rating = max(ratings)
    min_rating = min(ratings)

    best = [title for title, data in movies.items() if data["rating"] == max_rating]
    worst = [title for title, data in movies.items() if data["rating"] == min_rating]

    print(f"Average rating: {average:.2f}")
    print(f"Median rating: {median:.2f}")
    print(f"Best movie(s): {', '.join(best)} ({max_rating})")
    print(f"Worst movie(s): {', '.join(worst)} ({min_rating})\n")

def random_movie(user_id):
    """
    select and display a random movie from the database.
    """
    movies = storage.list_movies(user_id)
    if not movies:
        print("No movies in the database.\n")
        return

    title = random.choice(list(movies.keys()))
    data = movies[title]
    print(f"Random movie: {title} ({data['year']}) - Rating: {data['rating']}\n")

def search_movies(user_id):
    """
    prompt the user for a partial movie name,
    search movies containing the query, and display results.
    """
    query = input("Enter part of the movie name: ").lower()
    movies = storage.list_movies(user_id)
    found = False
    for title, data in movies.items():
        if query in title.lower():
            print(f"{title} ({data['year']}): {data['rating']}")
            found = True
    if not found:
        print("No matching movies found.\n")
    print()

def get_rating(item, user_id):
    """
    helper function to retrieve movie rating for sorting.
    """
    return item[1]["rating"]

def movies_sorted_by_rating(user_id):
    """
    display all movies sorted by rating in descending order
    """
    movies = storage.list_movies(user_id)
    if not movies:
        print("No movies in the database.")
        return

    sorted_movies = sorted(movies.items(), key=lambda x: x[1] ["rating"], reverse=True)
    print("Movies sorted by rating:")
    for title, data in sorted_movies:
        print(f"{title} ({data['year']}): {data['rating']}")
    print()
