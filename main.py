from functions import *
from custom import *

menu_dict = {
    'L' : 'List movies',
    'T' : 'List movie titles',
    'D' : 'Delete a movie',
    'A' : 'Add a movie',
    'U' : 'Update a movie',
    'Q' : 'Quit this program',
    'C' : 'Custom option'
}
opt = None

movies_dict = {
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

genre_tuple = ("", "Action", "Adventure", "Cartoon",
       "Comedy", "Drama", "Fantasy", "Sci-Fi",
       "Romance", "Thriller")

while True:
    print("What would you like to do?")
    print_options(menu_dict)
    opt = input("::: Enter a menu option\n> ")
    opt = opt.upper() # to allow users to input lower- or upper-case letters

    if opt not in menu_dict: 
        print(f"WARNING: {opt} is an invalid menu option.\n")
        continue

    print(f"You selected {opt} to {menu_dict[opt]}.")

    if opt == 'Q':
        print("Goodbye!\n")
        break
    elif opt == 'L':
        print_movies_dict(movies_dict)
    elif opt == 'T':
        print_movies_dict(movies_dict, True)
    elif opt == 'D':
        delete_helper(movies_dict)
    elif opt == 'A':
        add_helper(movies_dict, genre_tuple)
    elif opt == 'U':
        update_helper(movies_dict, genre_tuple)
    elif opt == 'C':
        print_wishlist(movies_dict)

    # ----------------------------------------------------------------
    # Pause before going back to the main menu
    input("::: Press Enter to continue")



print("Have a nice day!")
