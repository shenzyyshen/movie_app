
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "movies.db")
DB_URL = f"sqlite:///{DB_PATH}"
OMDB_API_KEY = "92e754ed"
