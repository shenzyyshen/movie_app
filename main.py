
import os
from active_user import select_active_user
import movie_storage_sql as storage
import movie_storage_sql as storage
import movie_actions as actions
from website_generator import generate_website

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

def main():
    """Main loop to interact with the user."""
    user_id = select_active_user()
    if not user_id:
        print("No user selected. Exiting.")
        return
    username = storage.get_username_by_id(user_id)  # Assumes added to movie_storage_sql.py

    while True:
        try:
            display_menu()
            choice = input("Enter choice (0-9): ").strip()
            if choice == "0":
                break
            elif choice == "1":
                actions.list_movies(user_id)
            elif choice == "2":
                actions.add_movie(user_id)
            elif choice == "3":
                actions.delete_movie(user_id)
            elif choice == "4":
                actions.update_movie(user_id)
            elif choice == "5":
                actions.show_stats(user_id)
            elif choice == "6":
                actions.random_movie(user_id)
            elif choice == "7":
                actions.search_movies(user_id)
            elif choice == "8":
                actions.movies_sorted_by_rating(user_id)
            elif choice == "9":
                generate_website(user_id, username)
            else:
                print("Invalid choice. Please enter a number from 0 to 9.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
    print("Goodbye!")

if __name__ == "__main__":
    main()
