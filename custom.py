from functions import *

def print_wishlist(movie_collection):
    """
    Prints all movies that are currently on the wishlist, which means
    they do not have a rating or a date seen, so they are unwatched.
    Parameter: movie_collection (dict) - movie database mapping IDs
    to movie dictionaries  
    Returns nothing
    """

    if not movie_collection:
        print("WARNING: No movies in the database.")
        return

    found = False

    for movie_id in movie_collection:
        movie = movie_collection[movie_id]

        if movie["date_seen"] == "" and movie["rating"] == "":
            print_movie(movie)
            found = True

    if not found:
        print("No movies currently on the wishlist.")


