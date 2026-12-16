# hangman.py
# Main Hangman game file (GUI version).

import random
import tkinter as tk   # library for making windows (comes with Python)
from hangman_data import WORDS, STAGES

# ---------- Colours ----------
NAVY = "#1b1f3b"
WHITE = "#ffffff"
YELLOW = "#ffd166"
GREEN = "#06d6a0"
RED = "#ef476f"
BLUE = "#4cc9f0"

SCORE_FILE = "hangman_scores.txt"
MAX_WRONG = 6


# ---------- Game functions ----------

def load_scores():
    # Tries to read the saved total wins and best score from the file.
    # If the file does not exist yet (first time playing), it uses defaults.
    try:
        with open(SCORE_FILE) as f:
            lines = f.readlines()
        total_wins = int(lines[0].strip())
        best_score = int(lines[1].strip())
    except FileNotFoundError:
        total_wins = 0
        best_score = MAX_WRONG + 1   # means "no record yet"
    return total_wins, best_score


def save_scores(total_wins, best_score):
    with open(SCORE_FILE, "w") as f:
        f.write(f"{total_wins}\n")
        f.write(f"{best_score}\n")


def choose_word(theme):
    word_list = WORDS[theme]
    index = random.randint(0, len(word_list) - 1)
    return word_list[index]


def letter_in_word(letter, word):
    # A simple linear search: check every letter one by one.
    for i in range(len(word)):
        if word[i] == letter:
            return True
    return False


def display_word(word, guessed_letters):
    display = ""
    for i in range(len(word)):
        letter = word[i]
        if letter in guessed_letters:
            display = display + letter + " "
        else:
            display = display + "_ "
    return display


def is_word_complete(word, guessed_letters):
    for i in range(len(word)):
        letter = word[i]
        if letter not in guessed_letters:
            return False
    return True


# ---------- Screen functions ----------

def show_message(text, colour):
    message_label.config(text=text, fg=colour)


def show_scores():
    if game["best_score"] <= MAX_WRONG:
        best = game["best_score"]
    else:
        best = "none yet"
    score_label.config(text=f"Total wins: {game['total_wins']}  |  Best score (fewest wrong): {best}")


def update_screen():
    drawing_label.config(text=STAGES[game["wrong"]])
    word_label.config(text=display_word(game["word"], game["guessed"]))
    wrong_text = f"Wrong guesses: {game['wrong']} / {MAX_WRONG}"
    guessed_text = f"Guessed so far: {sorted(game['guessed'])}"
    info_label.config(text=wrong_text + "\n" + guessed_text)


def new_game():
    theme = theme_choice.get()
    game["word"] = choose_word(theme)
    game["guessed"] = set()
    game["wrong"] = 0
    game["playing"] = True
    guess_box.delete(0, tk.END)   # empty the typing box
    update_screen()
    show_message(f"Theme: {theme}  |  Word length: {len(game['word'])} letters", BLUE)


def finish_round():
    game["playing"] = False
    save_scores(game["total_wins"], game["best_score"])
    show_scores()


def make_guess():
    if not game["playing"]:
        show_message("Press New game to play.", YELLOW)
        return

    guess = guess_box.get().strip()
    guess_box.delete(0, tk.END)

    if len(guess) != 1 or guess not in "abcdefghijklmnopqrstuvwxyz":
        show_message("Please type one small letter (a-z).", RED)
        return
    if guess in game["guessed"]:
        show_message("You already guessed that letter.", YELLOW)
        return

    game["guessed"].add(guess)

    if letter_in_word(guess, game["word"]):
        show_message(f"Good guess! '{guess}' is in the word.", GREEN)
    else:
        game["wrong"] = game["wrong"] + 1
        show_message(f"Sorry, '{guess}' is not in the word.", RED)

    update_screen()

    if is_word_complete(game["word"], game["guessed"]):
        game["total_wins"] = game["total_wins"] + 1
        message = f"You won! The word was '{game['word']}'."
        if game["wrong"] < game["best_score"]:
            game["best_score"] = game["wrong"]
            message = message + "\nNew high score!"
        show_message(message, GREEN)
        finish_round()
    elif game["wrong"] == MAX_WRONG:
        show_message(f"You lost! The word was '{game['word']}'.", RED)
        finish_round()


def press_enter(event):
    make_guess()


# ---------- Window ----------

window = tk.Tk()
window.title("Hangman Game")
window.config(bg=NAVY, padx=30, pady=15)

# A dictionary that remembers everything about the game.
total_wins, best_score = load_scores()
game = {"word": "", "guessed": set(), "wrong": 0, "playing": False,
        "total_wins": total_wins, "best_score": best_score}

tk.Label(window, text="H A N G M A N", font=("Arial", 24, "bold"), bg=NAVY, fg=BLUE).pack()

score_label = tk.Label(window, font=("Arial", 11), bg=NAVY, fg=WHITE)
score_label.pack()

# Theme buttons (one for each theme in the dictionary)
theme_choice = tk.StringVar(value="Animals")
theme_frame = tk.Frame(window, bg=NAVY)
theme_frame.pack(pady=10)
for theme in WORDS:
    tk.Radiobutton(theme_frame, text=theme, value=theme, variable=theme_choice,
                   font=("Arial", 11), bg=NAVY, fg=YELLOW, selectcolor=NAVY,
                   activebackground=NAVY, activeforeground=WHITE).pack(side="left")

tk.Button(window, text="New game", command=new_game,
          font=("Arial", 12, "bold"), bg=BLUE, fg=NAVY).pack()

drawing_label = tk.Label(window, font=("Courier", 16, "bold"), justify="left", bg=NAVY, fg=YELLOW)
drawing_label.pack(pady=10)

word_label = tk.Label(window, font=("Courier", 26, "bold"), bg=NAVY, fg=WHITE)
word_label.pack()

info_label = tk.Label(window, font=("Arial", 11), bg=NAVY, fg=WHITE, wraplength=420)
info_label.pack(pady=5)

guess_box = tk.Entry(window, width=4, font=("Arial", 18), justify="center")
guess_box.pack()
guess_box.bind("<Return>", press_enter)   # Enter key also guesses
guess_box.focus()

tk.Button(window, text="Guess", command=make_guess,
          font=("Arial", 12, "bold"), bg=GREEN, fg=NAVY).pack(pady=8)

message_label = tk.Label(window, font=("Arial", 12, "bold"), bg=NAVY)
message_label.pack()

show_scores()
update_screen()
show_message("Choose a theme, then press New game.", BLUE)

if __name__ == "__main__":
    window.mainloop()   # keeps the window open
