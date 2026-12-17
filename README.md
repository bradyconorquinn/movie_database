# Movie Database Tool

A command-line program in Python for keeping track of movies you have watched and movies you want to watch.

## Features

- List movies with full details, or titles only
- Add, update and delete movies (or delete all at once)
- View a wishlist of movies with no watch date and no rating
- Validate input before saving:
  - Titles need at least 2 characters
  - Genres must come from a fixed list, or be left empty
  - Dates use YYYY/MM/DD and are checked against month lengths and leap years
  - Ratings are whole numbers from 1 to 5

## How to run

Requires Python 3. No extra libraries are needed.

```
python main.py
```

Then choose a menu option:

| Key | Action |
|---|---|
| L | List movies |
| T | List movie titles |
| D | Delete a movie |
| A | Add a movie |
| U | Update a movie |
| C | Show the wishlist |
| Q | Quit |

## Files

| File | Contents |
|---|---|
| `main.py` | Menu loop and starting data |
| `functions.py` | Listing, adding, updating, deleting and validation |
| `custom.py` | Wishlist feature |
| `tests.py` | Test data and checks |

## Testing

```
python tests.py
```

This prints the wishlist feature's output for four cases, to be checked by eye. The file also holds `assert` tests for the other functions, currently commented out inside triple-quoted strings.

## Data model

Movies are stored in a dictionary keyed by an integer ID:

```python
{1: {"title": "About Time", "genre": "Drama",
     "date_seen": "2016/2/14", "rating": "5"}}
```

## Limitations

- Changes are not saved to disk, so the database resets each time the program starts.
