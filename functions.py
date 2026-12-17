def print_options(menu_dict):
    """
    Prints all menu options in a formatted way.
    Parameter: menu_dict (dict) - dictionary containing menu options
    Returns nothing
    """
    for key, item in menu_dict.items():
        print(f" {key} - {item}")

#____________________________________________________________

def print_movie(movie_dict, title_only = False):
    """
    Prints the information for a single movie in a formatted way.
    Parameter: movie_dict (dict) - dictionary containing the movie data  
    Parameter: title_only (bool) - if True, only the movie title is printed  
    Returns nothing
    """
    expected_keys = ("title", "genre", "date_seen", "rating")
    for key in expected_keys:
        if key not in movie_dict:
            print("WARNING: movie keys do not match what's expected.")
            print("Expected:", expected_keys)
            print("Received:", movie_dict.keys())
            return
    
    # Print the movie title in the correct format
    # Example: | Movie Title
    print("|", movie_dict["title"])

    if title_only:
        return 

    # | Genre
    if movie_dict["genre"] != "":
        print("|", movie_dict["genre"])

    # | Watched on YYYY/MM/DD
    if movie_dict["date_seen"] != "":
        print("| Watched on", movie_dict["date_seen"])

    # | Rated N
    if movie_dict["rating"] != "":
        print("| Rated", movie_dict["rating"])

    print(".............................................")
    
#____________________________________________________________

def print_movies_dict(movie_collection, title_only = False, show_ID = False):
    """
    Prints all movies stored in the movie collection.
    Parameter: movie_collection (dict) - dictionary containing all movies  
    Parameter: title_only (bool) - if True, only movie titles are printed  
    Parameter: show_ID (bool) - if True, movie IDs are printed  
    Returns the number of movies printed
    """
    movie_count = 0
    for movie_id, movie in movie_collection.items(): 
        if show_ID:
            print(f"{movie_id:2d}", end=" ")

        print_movie(movie, title_only)
        movie_count += 1
    print(f"Showing {movie_count} results.")
    return movie_count


#______________________________________________________________

def delete_helper(movie_collection):
    """
    Handles user interaction for deleting movies.
    Parameter: movie_collection (dict) - dictionary containing all movies  
    Returns nothing
    """
    if not movie_collection:
        print("WARNING: there is nothing to delete.")
        return

    print("Which movie would you like to delete?")
    print_movies_dict(movie_collection, title_only = True, show_ID = True)
    print("::: Enter the number corresponding to the movie ID")
    print("::: or enter A to delete all movies in the collection.")

    user_choice = input("> ")

    if user_choice == "A": ### only accept upper-case
        movie_collection.clear()
        print("Success! Deleted all movies!")
        return

    result = delete_movie(movie_collection, user_choice)

    if type(result) == dict:
        print("Success! Deleted an entry:")
        print_movie(result)
    elif result is None:
        print(f"WARNING: '{user_choice}' is not found!")
    elif result == -1:
        print(f"WARNING: '{user_choice}' is an invalid option!")


#____________________________________________________________


def delete_movie(movie_collection, movie_id_str):
    """
    Deletes a single movie from the collection using its ID.
    Parameter: movie_collection (dict) - dictionary containing all movies  
    Parameter: movie_id_str (str) - string representing the movie ID  
    Returns the deleted movie dictionary, None if not found, or -1 if
        invalid input
    """
    if not movie_collection:
        return 0

    if type(movie_id_str) != str:
        return -1
    
    if len(movie_id_str) == 0:
        return -1

    if not movie_id_str.isdigit():
        return -1
    
    movie_id = int(movie_id_str)

    if movie_id not in movie_collection:
        return None

    removed_movie = movie_collection.pop(movie_id)
    return removed_movie

#____________________________________________________________

def is_valid_year(date_list):
    """
    Checks whether the year in the date list is valid.
    Parameter: date_list (list) - [MM, DD, YYYY]
    Returns True or False
    """
    if type(date_list) != list:
        return False

    if len(date_list) != 3:
        return False

    year_str = date_list[2]

    if type(year_str) != str:
        return False

    if not year_str.isdigit():
        return False

    year = int(year_str)

    if year < 1000:
        return False

    return True
#____________________________________________________________

def is_valid_month(date_list):
    """
    Checks whether the month in the date list is valid.
    Parameter: date_list (list) - [MM, DD, YYYY]
    Returns True or False
    """
    if type(date_list) != list:
        return False

    if len(date_list) != 3:
        return False

    month_str = date_list[0]

    if type(month_str) != str:
        return False

    if not month_str.isdigit():
        return False

    month = int(month_str)

    if month < 1:
        return False
    if month > 12:
        return False

    return True
#____________________________________________________________

def is_valid_day(date_list):
    """
    Checks whether the day in the date list is valid.
    Parameter: date_list (list) - [MM, DD, YYYY]
    Returns True or False
    """
    if type(date_list) != list:
        return False

    if len(date_list) != 3:
        return False

    if not is_valid_month(date_list):
        return False

    if not is_valid_year(date_list):
        return False

    day_str = date_list[1]

    if type(day_str) != str:
        return False

    if not day_str.isdigit():
        return False

    day = int(day_str)
    month = int(date_list[0])
    year = int(date_list[2])

    if month == 2:
        max_day = days_in_feb(year)
    else:
        num_days = {
            1:31, 2:28, 3:31, 4:30, 5:31, 6:30,
            7:31, 8:31, 9:30, 10:31, 11:30, 12:31
        }
        max_day = num_days[month]


    if day < 1:
        return False
    if day > max_day:
        return False

    return True
#____________________________________________________________

def days_in_feb(year):
    """
    Returns number of days in February for a given year.
    Parameter: year (int)
    Returns 28 or 29
    """
    if year % 400 == 0:
        return 29
    if year % 100 == 0:
        return 28
    if year % 4 == 0:
        return 29
    return 28
#____________________________________________________________

def is_valid_date(date_str):
    """
    Checks whether the date string is valid.
    Parameter: date_str (str)
    Returns True or False
    """
    if date_str == "":
        return True

    if type(date_str) != str:
        return False

    parts = date_str.split("/")

    if len(parts) != 3:
        return False

    year = parts[0]
    month = parts[1]
    day = parts[2]

    if year == "" or month == "" or day == "":
        return False
    if not (year.isdigit() and month.isdigit() and day.isdigit()):
        return False

    date_list = [month, day, year]

    if not is_valid_year(date_list):
        return False
    if not is_valid_month(date_list):
        return False
    if not is_valid_day(date_list):
        return False

    return True
#____________________________________________________________

def is_valid_genre(genre_str, movie_genres):
    """
    Checks whether the given genre is valid.
    Parameter: genre_str (str)
    Parameter: movie_genres (tuple)
    Returns True or False
    """
    if type(genre_str) != str:
        return False

    stripped = genre_str.strip()

    if stripped in movie_genres:
        return True

    return False

#____________________________________________________________

def check_valid_field(field, value, movie_genres):
    """
    Checks whether a field/value pair is valid.
    Returns "valid" or the field name if invalid.
    """
    expected_fields = ("title", "genre", "date_seen", "rating")

    if field not in expected_fields:
        return field

    if field == "title":
        if type(value) != str:
            return field
        if len(value) < 2:
            return field
        return "valid"

    if field == "genre":
        if is_valid_genre(value, movie_genres):
            return "valid"
        return field

    if field == "date_seen":
        if is_valid_date(value):
            return "valid"
        return field

    if field == "rating":
        if value == "":
            return "valid"
        if not value.isdigit():
            return field
        rating = int(value)
        if rating < 1:
            return field
        if rating > 5:
            return field
        return "valid"

    return field
#____________________________________________________________

def get_new_movie(values_dict, movie_genres=("", "Action", "Comedy", "Drama")):
    """
    Validates a dictionary of string values and returns a new movie dict
    Parameter: values_dict (dict)
    Parameter: movie_genres (tuple)
    Returns the new validated dictionary OR name of first invalid field (str)
    """

    new_movie = {}

    for key in values_dict:
        value = values_dict[key]

        result = check_valid_field(key, value, movie_genres)

        if result != "valid":
            return result

        new_movie[key] = value

    return new_movie

#____________________________________________________________

def add_helper(movie_collection, movie_genres):
    """
    Collects user input for a new movie, validates it, and adds a new movie if valid.
    Parameter: movie_collection (dict) - dictionary of current movies
    Parameter: movie_genres (tuple) - allowed genres
    Returns nothing
    """

    user_values = {}

    movie_fields = {
        "title": "* Enter at least 2 letters for the movie title:",
        "genre": f"* Enter only one category shown below (exactly as shown):\n* {movie_genres}",
        "date_seen": f"* Enter the date when the movie was seen;\n"
                     f"* Use the YYYY/MM/DD format; Leave empty if on the wishlist:",
        "rating": f"* Enter an integer rating of the movie [1-5]; "
                  f"Leave empty if on the wishlist or not yet rated:"
    }

    print("::: Enter the movie information:")

    for key in movie_fields:
        print(movie_fields[key])
        value = input("> ")
        user_values[key] = value

    result = get_new_movie(user_values, movie_genres)

    if type(result) == dict:
        print("Success! Adding a new movie:")

        new_id = generate_ID(movie_collection, 1)
        movie_collection[new_id] = result

        print_movie(result)

    else:
        print(f"WARNING: trying to set '{result}' to an invalid option '{user_values[result]}'!")

#____________________________________________________________

def generate_ID(collection, offset=1):
    """
    Generates the next id available in the given collection.
    Parameter: collection (dict) - a dictionary whose keys are IDs
    Parameter: offset (int) - starting ID if the collection is empty
    Returns the computed ID or "Error, non-integer IDs"
    """

    if collection == {}:
        return offset

    max_id = None

    for key in collection:
        if type(key) != int:
            return "Error, non-integer IDs"

        if max_id == None:
            max_id = key
        elif key > max_id:
            max_id = key

    return max_id + 1
#____________________________________________________________

def update_helper(movie_collection, movie_genres):
    """
    Interactive helper to update a movie's field.
    Parameter: movie_collection (dict) - dictionary of all movies
    Parameter: movie_genres (tuple) - allowed genres
    Returns nothing
    """
    # If nothing to update
    if not movie_collection:
        print("WARNING: there is nothing to update.")
        return

    print("Which movie would you like to update?")
    # Show titles with IDs so user can pick
    print_movies_dict(movie_collection, title_only=True, show_ID=True)
    print("::: Enter the number corresponding to the movie ID:")
    user_input = input("> ")

    # Retrieve the movie
    movie = get_movie(movie_collection, user_input)

    if type(movie) == dict:
        print("Success! Found:")
        print_movie(movie)
    elif movie == -1:
        print(f"WARNING: '{user_input}' is an invalid option!")
        return
    else:
        # movie is None (not found)
        print(f"WARNING: '{user_input}' is not found!")
        return

    # Show fields and values (print_options prints menu-like; reuse it to display keys)
    print("Which field would you like to update?")
    # Prepare a small dictionary of current keys -> values for display with print_options style
    # Use print_options to show the keys in a menu-like format, but first we want to show keys and current values
    print_options(movie)
    print("::: Enter the field name:")
    field_choice = input("> ")

    # Validate that field_choice is a valid key
    valid_keys = ("title", "genre", "date_seen", "rating")
    if field_choice not in valid_keys:
        print(f"WARNING: '{field_choice}' is an invalid option!")
        return

    # Prompt for new value, showing current value
    old_value = movie.get(field_choice, "")
    print(f"::: Enter the {field_choice} information instead of '{old_value}':")
    if field_choice == "genre":
        print(f"::: Valid categories are:\n{movie_genres}")
    new_value = input("> ")

    # Attempt update
    update_result = update_movie(movie, field_choice, new_value, movie_genres)

    if type(update_result) == dict:
        print("Success!")
        print_movie(update_result)
    else:
        # update_result holds the invalid key name (or key itself); show the required warning format
        print(f"WARNING: trying to set '{update_result}' to an invalid option '{new_value}'!")

#____________________________________________________________

def get_movie(movie_collection, movie_id_str):
    """
    Retrieves a movie by ID from the collection.
    Parameter: movie_collection (dict) - dictionary containing all movies
    Parameter: movie_id_str (str) - string representing the movie ID
    Returns: dict (movie) or None (not found) or -1 (invalid input)
    """
    # Empty collection invalid
    if not movie_collection:
        return 0
    
    # Validate input type
    if type(movie_id_str) != str:
        return -1

    # Empty string or nondigit characters invalid 
    if not movie_id_str.isdigit():
        return -1

    movie_id = int(movie_id_str)

    # If not found, return None
    if movie_id not in movie_collection:
        return None

    # Return the movie dict (do not remove it)
    return movie_collection[movie_id]
#____________________________________________________________

def update_movie(movie_dict, key, value, movie_genres):
    """
    Updates a single field in a movie dictionary if valid.
    Parameter: movie_dict (dict) - the movie to update
    Parameter: key (str) - the field name to update
    Parameter: value (str) - the new value to set
    Parameter: movie_genres (tuple) - allowed genres (for validation)
    Returns: dict (updated movie) or str (the invalid key name)
    """
    # Check the field validity using check_valid_field
    result = check_valid_field(key, value, movie_genres)

    if result != "valid":
        # result will be the field name when invalid
        return key

    # Valid -> perform the update
    movie_dict[key] = value
    return movie_dict




