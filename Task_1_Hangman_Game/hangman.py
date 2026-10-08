"""
CodeAlpha Python Programming Internship
Task 1: Hangman Game

Author: Prince Raj
Description:
    A classic text-based Hangman game where the player tries to guess a secret
    word one letter at a time within a limited number of incorrect attempts (6).

Key Concepts Used:
    - random (random word selection)
    - while loop (main game execution cycle)
    - if-elif-else (validation and condition checks)
    - strings (manipulation, display formatting, casing)
    - lists (storing word bank, guessed letters, stages)
"""

import random
import sys

# 5 Predefined words as specified in the simplified scope
WORD_BANK = [
    "PYTHON",
    "DEVELOPER",
    "HANGMAN",
    "ALGORITHM",
    "INTERNSHIP"
]

# Maximum allowed incorrect guesses
MAX_INCORRECT_GUESSES = 6

# ASCII Visual Stages representing the gallows and hangman progression
HANGMAN_STAGES = [
    """
       +---+
       |   |
           |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
           |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
       |   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|   |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
           |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      /    |
           |
    =========
    """,
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
           |
    =========
    """
]


def display_banner() -> None:
    """Prints the game banner and introductory instructions."""
    print("=" * 60)
    print("              WELCOME TO CODEALPHA HANGMAN              ")
    print("=" * 60)
    print("Rules:")
    print(" 1. Guess the secret word one letter at a time.")
    print(" 2. You have a maximum of 6 incorrect guesses.")
    print(" 3. Input is case-insensitive.")
    print("=" * 60)


def get_random_word(word_list: list) -> str:
    """Selects and returns a random word from the provided word list."""
    return random.choice(word_list).upper()


def get_masked_word(secret_word: str, guessed_letters: set) -> str:
    """
    Returns the secret word masked with underscores for unrevealed letters,
    separated by spaces for clarity (e.g. 'P _ T H _ N').
    """
    display = [letter if letter in guessed_letters else "_" for letter in secret_word]
    return " ".join(display)


def prompt_valid_guess(guessed_letters: set) -> str:
    """
    Prompts the player for a guess and validates the input.
    Ensures input is a single alphabetic character that has not been guessed yet.
    """
    while True:
        try:
            raw_input = input("\nEnter a letter to guess: ").strip().upper()
        except (KeyboardInterrupt, EOFError):
            print("\n\nGame interrupted by user. Goodbye!")
            sys.exit(0)

        if len(raw_input) != 1:
            print("[!] Invalid input: Please enter exactly one letter.")
            continue

        if not raw_input.isalpha():
            print("[!] Invalid input: Only alphabetic characters (A-Z) are allowed.")
            continue

        if raw_input in guessed_letters:
            print(f"[!] You have already guessed '{raw_input}'. Try another letter.")
            continue

        return raw_input


def play_hangman() -> bool:
    """
    Executes a single round of the Hangman game.
    Returns True if the player won, False otherwise.
    """
    secret_word = get_random_word(WORD_BANK)
    guessed_letters = set()
    incorrect_guesses = 0

    print("\nA new secret word has been chosen! Good luck!")

    while incorrect_guesses < MAX_INCORRECT_GUESSES:
        # Display current hangman visual
        print(HANGMAN_STAGES[incorrect_guesses])

        # Display word progress
        current_display = get_masked_word(secret_word, guessed_letters)
        print(f"Word: {current_display}")

        # Display guessed letters and remaining lives
        sorted_guessed = sorted(list(guessed_letters))
        guessed_str = ", ".join(sorted_guessed) if sorted_guessed else "None"
        remaining_lives = MAX_INCORRECT_GUESSES - incorrect_guesses
        print(f"Guessed Letters : {guessed_str}")
        print(f"Remaining Lives : {remaining_lives}/{MAX_INCORRECT_GUESSES}")

        # Check win condition before prompting
        if "_" not in current_display:
            print("\n" + "*" * 60)
            print(f" CONGRATULATIONS! You guessed the word: {secret_word} ")
            print("*" * 60)
            return True

        # Prompt player for next guess
        guess = prompt_valid_guess(guessed_letters)
        guessed_letters.add(guess)

        # Check guess outcome
        if guess in secret_word:
            print(f"[+] Great job! '{guess}' is in the word.")
        else:
            incorrect_guesses += 1
            print(f"[-] Sorry! '{guess}' is not in the word.")

    # If loop terminates without a win, display final stage and reveal word
    print(HANGMAN_STAGES[MAX_INCORRECT_GUESSES])
    print("=" * 60)
    print(f" GAME OVER! You ran out of guesses.")
    print(f" The secret word was: {secret_word}")
    print("=" * 60)
    return False


def main() -> None:
    """Main program entry point with replay option."""
    display_banner()
    games_played = 0
    games_won = 0

    while True:
        games_played += 1
        won = play_hangman()
        if won:
            games_won += 1

        print(f"\nScoreboard: Won {games_won} of {games_played} game(s).")

        try:
            replay = input("\nWould you like to play again? (y/n): ").strip().lower()
        except (KeyboardInterrupt, EOFError):
            print("\n\nGoodbye!")
            break

        if replay not in ("y", "yes"):
            print("\nThank you for playing CodeAlpha Hangman! Have a great day!\n")
            break


if __name__ == "__main__":
    main()
