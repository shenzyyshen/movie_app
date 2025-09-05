# Movie App

A web application for adding, rating, and managing movies.

## Overview

This app allows users to add movies, rate them, delete entries, search for movies, and view a dynamically generated website showcasing the current movie collection. The app uses an API to fetch movie posters and ratings, which are displayed on the website.

## Features

- Add, delete, and rate movies
- Search and find movies by title or rating
- API integration for fetching movie posters and ratings
- Dynamic website displaying the current list of movies
- 9 different options to manage and interact with movies

## Tech Stack

- Python (core logic and API handling)
- HTML/CSS/JavaScript for the website interface
- SQLite (or your chosen database) for storing movie data
- *(Future plans to integrate Flask for backend routing and API management)*

## Key Learnings

- Separating concerns: data layer, business logic, API, and presentation
- Fetching and displaying third-party API data (OMDb)
- Generating static HTML from a Python template
- Multi-user data isolation with SQLite

## Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/shenzyyshen/movie_app.git
   cd movie_app

2. Add your OMDb API key to `config.py` (get one free at omdbapi.com)
3. Run: `python main.py`

## Project Structure

```
movie_app/
├── main.py                 # Entry point
├── movie_actions.py        # Business logic (add, delete, stats, search)
├── movie_storage_sql.py    # SQLite data layer
├── omdb_api.py             # OMDb API integration
├── website_generator.py    # Static HTML page generator
├── active_user.py          # User session management
├── config.py               # App configuration
└── _static/                # Generated HTML output
```


