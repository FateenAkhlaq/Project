# Hangman Game (Python GUI)

**Made by:** _your name here_

A simple Hangman game with a window. You pick a theme and guess a hidden word one letter at a time. You are allowed 6 wrong guesses. The game saves your total wins and best score.

## What it is made with

| Part | What it is for |
|---|---|
| Python 3 | The programming language |
| `tkinter` | The window, buttons and typing box. It comes with Python. It is not part of our course notes. |
| `random` | Picks a random word |
| `hangman_data.py` | Our own module that holds the words and drawings |

The game logic is based on topics from the course notes: https://github.com/MunimUsmani/CIT

## File structure

```
hangman_game\
├── hangman.py            main program (run this one)
├── hangman_data.py       words and hangman drawings
├── README.md             this file
├── hangman_scores.txt    created after the first finished round
└── __pycache__\          created automatically by Python
```

## How to run

1. Open the `hangman_game` folder in VS Code (File → Open Folder).
2. Open a terminal (Terminal → New Terminal).
3. Type:

```
python hangman.py
```

If that does not work, try `py hangman.py` (Windows) or `python3 hangman.py` (Mac or Linux). You do not normally need to install anything with `pip`.

## How to play

1. Choose a theme: Animals, Countries, Fruits or Sports.
2. Click **New game**.
3. Type one small letter and press Enter (or click **Guess**).
4. You win if you find every letter. You lose after 6 wrong guesses.

- A repeated letter, number, symbol or capital letter does not cost a life.
- A new theme choice is used when you click **New game**.
- Clicking **New game** in the middle of a round drops that round without saving it.

## How the program works

1. The saved scores are loaded from the file.
2. The window is created.
3. `window.mainloop()` waits for a click or a key press.
4. **New game** picks a random word and resets the round.
5. Each guess is checked and the screen is updated.
6. When you win or lose, the scores are saved.

## The data file: `hangman_data.py`

- `WORDS` is a dictionary. Each theme name has a list of 5 words.
- `STAGES` is a tuple of 7 drawings, for 0 to 6 wrong guesses.

## The main file: `hangman.py`

### Settings

- Colours: `NAVY`, `WHITE`, `YELLOW`, `GREEN`, `RED`, `BLUE`
- `SCORE_FILE`: the name of the score file
- `MAX_WRONG`: the number of wrong guesses allowed (6)

### Functions

| Function | What it does |
|---|---|
| `load_scores` | Reads total wins and best score from the file |
| `save_scores` | Writes total wins and best score to the file |
| `choose_word` | Picks a random word from a theme |
| `letter_in_word` | Checks the word letter by letter |
| `display_word` | Builds the text with blanks, such as `_ a _` |
| `is_word_complete` | Checks if every letter has been guessed |
| `show_message` | Shows a coloured message |
| `show_scores` | Updates the score line |
| `update_screen` | Updates the drawing, word and guessed letters |
| `new_game` | Starts a new round |
| `finish_round` | Ends the round and saves the scores |
| `make_guess` | Checks a guess and decides win or loss |
| `press_enter` | Lets the Enter key make a guess |

### Window parts

| Part | What it is |
|---|---|
| `Label` | Shows text |
| `Button` | New game and Guess |
| `Radiobutton` | Theme choice |
| `Entry` | Typing box |
| `Frame` | Keeps the theme choices in one row |
| `StringVar` | Remembers the chosen theme |

## Course topics used

| Topic | Where it is used |
|---|---|
| Variables | Colours and settings |
| Conditions | Checking guesses, win and loss |
| `for` loops | Checking letters, making theme buttons |
| Functions and `return` | The whole program |
| Lists | Words in each theme, lines read from the file |
| Tuples | The drawings, returning two scores |
| Sets | Guessed letters |
| Dictionaries | `WORDS` and `game` |
| File handling | Saving and loading scores |
| Error handling | Missing score file |
| Modules | `random` and `hangman_data` |
| Linear search | `letter_in_word` |

## Why it was built this way

- **Tuple for the drawings:** they never change while the game runs.
- **Set for guessed letters:** a set does not keep duplicates.
- **Dictionary called `game`:** it keeps the round details in one place. Functions change the values inside it, so `global` is not needed.
- **Best score starts at 7:** this means "no record yet". A lower score is better, so any win beats it.
- **`try/except`:** the score file does not exist the first time you play.
- **No recursion:** the earlier text version used it in `play_again`. The **New game** button replaced that function.

## The score file

`hangman_scores.txt` has two lines: total wins, then best score (the fewest wrong guesses in a win). To reset the scores, delete the file.

## How to change things

- **Add a word or theme:** edit `WORDS`. Use small letters with no spaces.
- **Change colours:** edit the colour codes at the top of `hangman.py`.
- **Change the number of tries:** edit `MAX_WRONG`. Going above 6 needs more drawings in `STAGES`.

## Problems and fixes

| Problem | Fix |
|---|---|
| `No module named 'hangman_data'` | Put both `.py` files in the same folder and check their names |
| `No module named 'tkinter'` | Windows: run the Python installer, choose Modify, tick "tcl/tk". Linux: `sudo apt install python3-tk` |
| Crash while loading scores | The score file is empty or damaged. Delete it. |
| Button colours missing on a Mac | This can happen with `tkinter` on Mac. The game still works. |
