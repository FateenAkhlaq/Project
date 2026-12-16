# hangman_data.py
# This is our own MODULE (a .py file full of reusable data).
# The main hangman.py file will import this file.

# A dictionary: each key is a theme name, each value is a list of words.
WORDS = {
    "Animals": ["elephant", "giraffe", "dolphin", "penguin", "kangaroo"],
    "Countries": ["pakistan", "germany", "canada", "brazil", "japan"],
    "Fruits": ["mango", "banana", "pineapple", "watermelon", "orange"],
    "Sports": ["cricket", "football", "hockey", "tennis", "badminton"],
}

# A tuple of hangman drawings, one for each number of wrong guesses (0 to 6).
# A tuple is used because this list of drawings never changes while the game runs.
STAGES = (
    "  +---+\n  |   |\n      |\n      |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n      |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n  |   |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|   |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n      |\n=========",
)