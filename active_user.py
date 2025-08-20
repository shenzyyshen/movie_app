
"""user profile
🔹 When starting the app, the user will select a profile (or create a new one).
🔹 Each user’s movies are separate from other users’ movies.
🔹 When listing movies, only the movies from the selected user are displayed.
🔹 When generating the website we can save it as e.g. “John.html”"""

from config import DB_URL
from sqlalchemy import create_engine, text
from sqlalchemy.exc import IntegrityError
import validators

#sqlalchemy engine for db connection
engine = create_engine(DB_URL, echo=False)

def init_user_table():
    """Ensure the users table exists in the database."""
    with engine.begin() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL
            )
        """))

def get_all_users():
    """Fetch all user profiles."""
    with engine.connect() as conn:
        result = conn.execute(text("SELECT id, name FROM users")).fetchall()
        return result

def create_user(name):
    """Add a new user to the database."""
    if not name or not name.strip():
        print("Error: User name cannot be empty.")
        return None
    try:
        with engine.begin() as conn:
            conn.execute(text("INSERT INTO users (name) VALUES (:name)"), {"name": name})
        return get_user_id_by_name(name)
    except IntegrityError:
        print(f"Error: User '{name}' already exists.")
        return get_user_id_by_name(name)

def select_active_user():
    """Allow the user to select or create a profile."""
    init_user_table()
    users = get_all_users()

    if not users:
        print("No users found. Let's create your first profile!")
        name = input("Enter your name: ").strip()
        user_id = create_user(name)
        if user_id:
            print(f"Profile '{name}' created and selected.")
            return user_id
        return None

    print("\nSelect a user:")
    for idx, (uid, uname) in enumerate(users, start=1):
        print(f"{idx}. {uname}")
    print(f"{len(users) + 1}. Create new user")
    print(f"{len(users) + 2}. Delete a user")

    choice = input("Enter choice: ").strip()

    try:
        choice = int(choice)
        if choice == len(users) + 1:
            name = input("Enter new user name: ").strip()
            user_id = create_user(name)
            if user_id:
                print(f"Profile '{name}' created.")
                confirm = input(f"Do you want to continue as '{name}'? (y/n): ").strip().lower()
                if confirm == "y":
                    print(f"Profile '{name}' selected.")
                    return user_id
                else:
                    # Show selection menu again if they don’t want this profile
                    return select_active_user()
            return None

        elif choice == len(users) + 2:  # delete user
            del_choice = input("Enter the username to delete: ").strip()
            user_id = get_user_id_by_name(del_choice)
            if user_id:
                confirm = input(f"Are you sure you want to delete '{del_choice}' and all their movies? (y/n): ").strip().lower()
                if confirm == "y":
                    delete_user(user_id)
                else:
                    print("Deletion canceled.")
            else:
                print(f"User '{del_choice}' not found.")
            return select_active_user()  # ✅ loop back to selection

        elif 1 <= choice <= len(users):  # pick user
            user_id = users[choice - 1][0]
            print(f"Welcome back, {users[choice - 1][1]}!")
            return user_id

        else:
            print("Invalid choice. Defaulting to first user.")
            return users[0][0] if users else None
    except ValueError:
        print("Invalid input. Defaulting to first user.")
        return users[0][0] if users else None

def get_user_id_by_name(name):
    """Get user ID from the name."""
    with engine.connect() as conn:
        result = conn.execute(text("SELECT id FROM users WHERE name = :name"), {"name": name}).fetchone()
        return result[0] if result else None

def get_username_by_id(user_id):
    """Get username from user_id."""
    with engine.connect() as conn:
        result = conn.execute(text("SELECT name FROM users WHERE id = :user_id"), {"user_id": user_id}).fetchone()
        return result[0] if result else "Unknown"

def delete_user(user_id):
    """Delete a user and all their movies."""
    with engine.begin() as conn:
        # First delete movies belonging to the user
        conn.execute(text("DELETE FROM movies WHERE user_id = :user_id"), {"user_id": user_id})
        # Then delete the user
        result = conn.execute(text("DELETE FROM users WHERE id = :user_id"), {"user_id": user_id})

        if result.rowcount:
            print(f"User (ID {user_id}) and their movies were deleted successfully.")
            return True
        else:
            print(f"User ID {user_id} not found.")
            return False


