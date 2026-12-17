from functions import *
from custom import *

test_dict = {
1: {
        "title": "Eternal Sunshine of the Spotless Mind",
        "genre": "Sci-Fi",
        "date_seen": "",
        "rating": ""
    },
2: {
        "title": "About Time",
        "genre": "Drama",
        "date_seen": "2016/2/14",
        "rating": "5"
    },
3: {
        "title": "The Matrix",
        "genre": "Action",
        "date_seen": "1999/12/01",
        "rating": "5"
    }
}

empty_dict = {}

all_rated = {
1: {
        "title": "Eternal Sunshine of the Spotless Mind",
        "genre": "Sci-Fi",
        "date_seen": "",
        "rating": "3"
    },
2: {
        "title": "About Time",
        "genre": "Drama",
        "date_seen": "",
        "rating": "5"
    }
}

all_dated = {
1: {
        "title": "Eternal Sunshine of the Spotless Mind",
        "genre": "Sci-Fi",
        "date_seen": "2013/4/30",
        "rating": ""
    },
2: {
        "title": "About Time",
        "genre": "Drama",
        "date_seen": "2016/2/14",
        "rating": ""
    }
}


print_wishlist(test_dict) #should print eternal sunshine in format
print_wishlist(empty_dict) #should print WARNING message about empty dict
print_wishlist(all_rated) #should print no movies in wishlist message
print_wishlist(all_dated) #should print no movies in wishlist message





"""
print_movies_dict(test_dict)
print_movies_dict(test_dict, True)
print_movies_dict(test_dict, True, True)
print_movies_dict({})
"""

"""
print("Testing print_movies_dict(..., title_only = True, show_ID = True)")
print_movies_dict(test_dict, title_only = True, show_ID = True)

print("^"*55)
print("\nTesting print_movies_dict(..., title_only = True, show_ID = False)")
print_movies_dict(test_dict, title_only = True, show_ID = False)

print("^"*55)
print("\nTesting print_movies_dict(..., title_only = True)")
print_movies_dict(test_dict, title_only = True)

print("^"*55)
print("Testing print_movies_dict(..., title_only = False, show_ID = True)")
print_movies_dict(test_dict, title_only = False, show_ID = True)
"""
"""
# Title is not at least two characters
assert get_new_movie({
    'title': 'K',
    'genre': 'Action',
    'date_seen': '2023/10/20',
    'rating': '5'
}) == 'title'

# Works as intended
assert get_new_movie({
    'title': 'Inception',
    'genre': 'Action',
    'date_seen': '2010/07/16',
    'rating': '5'
}, movie_genres=("", "Action", "Comedy", "Drama")) == {
    'title': 'Inception',
    'genre': 'Action',
    'date_seen': '2010/07/16',
    'rating': '5'
}
"""


"""
# --- delete_movie tests ---
test_movies = {1: {"title":"A", "genre":"Action", "date_seen":"", "rating":""}}

assert delete_movie(test_movies.copy(), "1") == {"title":"A", "genre":"Action", "date_seen":"", "rating":""}
assert delete_movie(test_movies.copy(), "99") is None      # not found
assert delete_movie(test_movies.copy(), "x") == -1         # invalid
"""
"""
# --- is_valid_year tests ---
assert is_valid_year(["01", "15", "2020"]) == True
assert is_valid_year(["01", "15", "090"]) == False
assert is_valid_year("not a list") == False
"""
"""
# --- is_valid_month tests ---
assert is_valid_month(["12", "01", "2020"]) == True
assert is_valid_month(["00", "01", "2020"]) == False
assert is_valid_month(["ab", "01", "2020"]) == False
"""
"""
# --- is_valid_day tests ---
assert is_valid_day(["02", "29", "2020"]) == True   # leap year
assert is_valid_day(["02", "29", "2021"]) == False  # NOT leap year
assert is_valid_day(["13", "01", "2020"]) == False  # invalid month
"""
"""
# --- days_in_feb tests ---
assert days_in_feb(2020) == 29
assert days_in_feb(1900) == 28
assert days_in_feb(2000) == 29
"""
"""
# --- is_valid_date tests ---
assert is_valid_date("2020/02/29") == True
assert is_valid_date("2021/02/29") == False
assert is_valid_date("bad/date") == False

# --- is_valid_genre tests ---
genres = ("Action", "Comedy")
assert is_valid_genre("Action", genres) == True
assert is_valid_genre("   Comedy   ", genres) == True
assert is_valid_genre("Drama", genres) == False

# --- check_valid_field tests ---
genres = ("Action", "Comedy")

assert check_valid_field("title", "Up", genres) == "valid"
assert check_valid_field("genre", "Action", genres) == "valid"
assert check_valid_field("genre", "Drama", genres) == "genre"   # invalid

# --- get_new_movie tests ---
genres = ("Action", "Comedy")

valid = {"title":"Up", "genre":"Action", "date_seen":"2020/01/01", "rating":"5"}
assert get_new_movie(valid, genres) == valid

bad_genre = {"title":"Up", "genre":"Drama", "date_seen":"2020/01/01", "rating":"5"}
assert get_new_movie(bad_genre, genres) == "genre"

bad_title = {"title":"A", "genre":"Action", "date_seen":"2020/01/01", "rating":"5"}
assert get_new_movie(bad_title, genres) == "title"

# --- generate_ID tests ---
assert generate_ID({}, 1) == 1
assert generate_ID({3: {}, 1: {}}, 1) == 4
assert generate_ID({1: {}, "x": {}}, 1) == "Error, non-integer IDs"

# --- get_movie tests ---
movies = {1: {"title":"Up"}}

assert get_movie(movies, "1") == {"title":"Up"}
assert get_movie(movies, "99") is None      # not found
assert get_movie(movies, "bad") == -1       # invalid input

# --- update_movie tests ---
genres = ("Action", "Comedy")
movie = {"title":"Up", "genre":"Action", "date_seen":"", "rating":""}

assert update_movie(movie.copy(), "title", "New", genres)["title"] == "New"
assert update_movie(movie.copy(), "genre", "Comedy", genres)["genre"] == "Comedy"
assert update_movie(movie.copy(), "genre", "Drama", genres) == "genre"   # invalid

"""
