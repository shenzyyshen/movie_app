import random
import movie_storage_sql as storage
from config import OMDB_API_KEY
import requests
import os


"""
Generate _static website HTML based on movies stored in db
reads a template HTLM file, insert movie data as html, 
and writes the final page to movies_web.html
"""
def generate_website():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    template_path = os.path.join(BASE_DIR, '_static', 'index_template.html')

    with open(template_path, 'r', encoding='utf-8') as file:
        template = file.read()
    template = template.replace('__TEMPLATE_TITLE__', 'My Movie App')


    movies = storage.list_movies()
    grid_html = ""

    for title, data in movies.items():
        poster_url = data.get("poster_url", "")
        year = data.get("year", "N/A")
        rating = data.get("rating", "N/A")

        movie_block = f"""
        <div class="movie">
            <img class="movie-poster" src="{poster_url}" alt="{title}">
            <div class="movie-title">{title}</div>
            <div class="movie-year">{year}</div>
            <div class="movie-rating">⭐ {rating}</div>
         </div>
        """
        grid_html += movie_block

    template = template.replace('__TEMPLATE_MOVIE_GRID__', grid_html)

    output_path = os.path.join(BASE_DIR, '_static', 'movies_web.html')
    with open(output_path, 'w', encoding='utf-8') as file:
        file.write(template)

    print("Website was generated successfully.\n")


url = f"http://www.omdbapi.com/?apikey={OMDB_API_KEY}&t=titanic"


def display_menu():
    """
    menu display functions for user interaction
    """
    print("********** My Movies Database **********\n")
    print("Menu:")
    print("0. Exit")
    print("1. List movies")
    print("2. Add movies")
    print("3. Delete movie")
    print("4. Update movie")
    print("5. Stats")
    print("6. Random movie")
    print("7. Search movie")
    print("8. Movies sorted by rating")
    print("9. Generate website\n")

def list_movies():
    """
    Retrieve and print all movies in db.
    display title, year, rating and poster url.
    """
    movies = storage.list_movies()
    if not movies:
        print("No movies in the database.\n")
    else:
        print(f"{len(movies)} movies in total\n")
        for title, data in movies.items():
            print(f"{title} ({data['year']}): {data['rating']} ⭐")
            print(f"Poster: {data.get('poster_url', 'No image')}\n")

def add_movie():
    """
    prompt the user for a movie title,
    fetch data from omdb api,
    add it to the db if valid.
    handles api error and data conversion
    """
    title = input("Enter movie title: ").strip()
    url = f"http://www.omdbapi.com/?apikey={OMDB_API_KEY}&t={title}"

    try:
        #request API error response
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        #handle API error responses
        if data["Response"] == "False":
            print(f"Error: {data['Error']}\n")
            return

        #extract relevant movie info
        title = data.get("Title", "N/A")
        year = int(data.get("Year", 0))
        rating = float(data.get("imdbRating", 0.0))
        poster_url = data.get("Poster", "")

        #store movie in local db
        storage.add_movie(title, year, rating, poster_url)
        print(f"'{title}' added successfully.\n")

    except requests.exceptions.RequestException:
        print("Failed to connect to OMDb API. Please check your internet connection.\n")
    except (ValueError, KeyError):
        print("Unexpected data format from OMDb. Could not add movie.\n")

def delete_movie():
    """
    prompt user for a movie title to delete
    and remove it from db
    """
    title = input("Enter the name of the movie to delete: ")
    storage.delete_movie(title)

def update_movie():
    """
    prompt user for a movie title and new rating,
    then update the rating in the db
    """
    title = input("Enter the name of the movie to update: ")
    try:
        rating = float(input("Enter new rating (1-10): "))
        storage.update_movie(title, rating)
    except ValueError:
        print("Invalid rating format.\n")

def show_stats():
    """
    calculate and display stats about movie in the db
    (average rating, median rating, best and worst movies)
    """
    movies = storage.list_movies()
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

def random_movie():
    """
    select and display a random movie from the database.
    """
    movies = storage.list_movies()
    if not movies:
        print("No movies in the database.\n")
        return

    title = random.choice(list(movies.keys()))
    data = movies[title]
    print(f"Random movie: {title} ({data['year']}) - Rating: {data['rating']}\n")

def search_movies():
    """
    prompt the user for a partial movie name,
    search movies containing the query, and display results.
    """
    query = input("Enter part of the movie name: ").lower()
    movies = storage.list_movies()
    found = False
    for title, data in movies.items():
        if query in title.lower():
            print(f"{title} ({data['year']}): {data['rating']}")
            found = True
    if not found:
        print("No matching movies found.\n")
    print()

def get_rating(item):
    """
    helper function to retrieve movie rating for sorting.
    """
    return item[1]["rating"]

def movies_sorted_by_rating():
    """
    display all movies sorted by rating in descending order
    """
    movies = storage.list_movies()
    if not movies:
        print("No movies in the database.")
        return

    sorted_movies = sorted(movies.items(), key=get_rating, reverse=True)
    print("Movies sorted by rating:")
    for title, data in sorted_movies:
        print(f"{title} ({data['year']}): {data['rating']}")
    print()

def main():
    """
    main loop to interact with the user.
    display menu and routes commands until user exits
    """
    while True:
        display_menu()
        choice = input("Enter choice (0-9): ")

        if choice == "0":
            break
        elif choice == "1":
            list_movies()
        elif choice == "2":
            add_movie()
        elif choice == "3":
            delete_movie()
        elif choice == "4":
            update_movie()
        elif choice == "5":
            show_stats()
        elif choice == "6":
            random_movie()
        elif choice == "7":
            search_movies()
        elif choice == "8":
            movies_sorted_by_rating()
        elif choice == "9":
            generate_website()
        else:
            print("\nInvalid choice. Please enter a number from 0 to 9.\n")

if __name__ == "__main__":
    main()
