import os
import movie_storage_sql as storage
"""
Generate _static website HTML based on movies stored in db
reads a template Html file, insert movie data as html,
and writes the final page to movies_web.html
"""
def generate_website(user_id, username):
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    template_path = os.path.join(BASE_DIR, '_static', 'index_template.html')
    try:
        with open(template_path, 'r', encoding='utf-8') as file:
            template = file.read()

    except FileNotFoundError:
        print(f"Template file not found at {template_path}\n")
        return
    except Exception as e:
        print(f"Error reading template file: {e}\n")
        return

    template = template.replace('__TEMPLATE_TITLE__', 'My Movie App')
    movies = storage.list_movies(user_id)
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

    output_path = os.path.join(BASE_DIR, '_static',f"{username}.html")

    with open(output_path, 'w', encoding='utf-8') as file:
        file.write(template)

        print(f" Website for {username} was generated successfully: file://{output_path} \n")