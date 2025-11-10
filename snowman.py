"""
Snowman Meltdown Game

A word guessing game where players try to guess a secret word letter by letter
before the snowman completely melts. Each wrong guess causes the snowman to
melt further.
"""

import random
from ascii_snowman import STAGES
from curses.ascii import isdigit


# List of secret words for the game
WORDS = ["python", "git", "github", "snowman", "meltdown"]


def get_random_word():
    """Select a random word from the WORDS list."""
    return random.choice(WORDS)


def print_snowman_stage(stages, mistakes, remaining_lives):
    """Print the current snowman ASCII art based on mistakes made."""
    stage_index = 2

    if remaining_lives < stage_index:
        print(stages[mistakes])
    else:
        print(stages[0])


def mask_secret_word(secret_word):
    """Create a masked version of the secret word with underscores."""
    return '_' * len(secret_word)


def check_guess(secret_word, guess, current_guessed_word, remaining_lives):
    """
    Check if the guessed letter is correct and update the word display.

    Returns tuple of (updated_word, is_wrong_guess).
    """
    new_guessed_word = ''

    if guess in secret_word:
        is_wrong = False
        for i, char in enumerate(secret_word):
            if guess == char:
                new_guessed_word += char.upper()
            elif current_guessed_word[i] != '_':
                new_guessed_word += current_guessed_word[i]
            else:
                new_guessed_word += '_'
        return new_guessed_word, is_wrong, remaining_lives
    else:
        remaining_lives -= 1
        is_wrong = True
        return current_guessed_word, is_wrong, remaining_lives


def play_game():
    """
    Main game loop for Snowman Meltdown.

    Handles word selection, player input, guess validation,
    win/lose conditions, and game restart functionality.
    """
    is_restarted = True

    while is_restarted:
        # Initialize game variables
        secret_word = get_random_word()
        masked_word = mask_secret_word(secret_word)
        guessed_word = masked_word
        already_guessed = []
        mistakes = 0
        remaining_lives = 2

        # Game introduction
        print("Welcome to Snowman Meltdown!")
        print_snowman_stage(STAGES, mistakes, remaining_lives)
        print(f'Word: {" ".join(char for char in masked_word)}')
        print()

        # Main game loop
        while '_' in guessed_word:
            try:
                if remaining_lives >= 0:
                    guess = input("Guess a letter: ").lower()

                    # Validate input
                    if guess in already_guessed:
                        print('\nYou already guessed this letter.\n')
                        continue
                    elif isdigit(guess):
                        print('\nOnly alphabetic characters are allowed!\n')
                        continue

                    # Process valid guess
                    already_guessed.append(guess)
                    guessed_word, is_wrong, remaining_lives = check_guess(
                        secret_word, guess, guessed_word, remaining_lives
                    )

                    if is_wrong:
                        mistakes += 1

                    print_snowman_stage(STAGES, mistakes, remaining_lives)
                    print(f'Word: {" ".join(char for char in guessed_word)}\n')

                    # Check for win condition
                    if '_' not in guessed_word:
                        print('Congratulations, you saved the snowman!\n')

                else:
                    # Lose condition
                    print(f'\nGame Over! The word was: {secret_word.upper()}')
                    break

            except TypeError:
                print('\nOnly single characters allowed!\n')

        # Restart prompt
        is_invalid_input = True
        while is_invalid_input:
            restart_request = input('\nYou want to play another round? (y/n): ')

            if restart_request == 'y':
                is_invalid_input = False
                print("\n" * 100)
            elif restart_request == 'n':
                is_invalid_input = False
                is_restarted = False
                print("\n" * 100)
                print("\nThanks for playing!")
            else:
                is_invalid_input = True
                print('\nOnly "y" (yes) or "n" (no) are accepted.\n')



if __name__ == "__main__":
    play_game()