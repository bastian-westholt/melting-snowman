"""
Snowman Meltdown Game

A word guessing game where players try to guess a secret word letter by letter
before the snowman completely melts. Each wrong guess causes the snowman to
melt further.
"""

import random
from curses.ascii import isdigit

# Game constants
REMAINING_LIVES = 2

# Snowman ASCII Art stages (from full snowman to completely melted)
STAGES = [
    # Stage 0: Full snowman
    """
     ___  
    /___\\ 
    (o o) 
    ( : ) 
    ( : ) 
    """,
    # Stage 1: Bottom part starts melting
    """
     ___  
    /___\\ 
    (o o) 
    ( : ) 
    """,
    # Stage 2: Only the head remains
    """
     ___  
    /___\\ 
    (o o) 
    """,
    # Stage 3: Snowman completely melted
    """
     ___  
    /___\\ 
    """
]

# List of secret words for the game
WORDS = ["python", "git", "github", "snowman", "meltdown"]


def get_random_word():
    """Select a random word from the WORDS list."""
    return random.choice(WORDS)


def print_snowman_stage(stages, mistakes):
    """Print the current snowman ASCII art based on mistakes made."""
    global REMAINING_LIVES
    stage_index = 2

    if REMAINING_LIVES < stage_index:
        print(stages[mistakes])
    else:
        print(stages[0])


def mask_secret_word(secret_word):
    """Create a masked version of the secret word with underscores."""
    return '_' * len(secret_word)


def check_guess(secret_word, guess, current_guessed_word):
    """
    Check if the guessed letter is correct and update the word display.

    Returns tuple of (updated_word, is_wrong_guess).
    """
    global REMAINING_LIVES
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
        return new_guessed_word, is_wrong
    else:
        REMAINING_LIVES -= 1
        is_wrong = True
        return current_guessed_word, is_wrong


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

        # Game introduction
        print("Welcome to Snowman Meltdown!")
        print_snowman_stage(STAGES, mistakes)
        print(f'Word: {" ".join(char for char in masked_word)}')
        print()

        # Main game loop
        while '_' in guessed_word:
            try:
                if REMAINING_LIVES >= 0:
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
                    guessed_word, is_wrong = check_guess(
                        secret_word, guess, guessed_word
                    )

                    if is_wrong:
                        mistakes += 1

                    print_snowman_stage(STAGES, mistakes)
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
        restart_request = input('\nYou want to play another round? (y/n): ')

        if restart_request == 'y':
            print("\n" * 100)
        elif restart_request == 'n':
            is_restarted = False
            print("\n" * 100)
            print("\nThanks for playing!")
        else:
            print('\nOnly "y" (yes) or "n" (no) are accepted.\n')
            continue


if __name__ == "__main__":
    play_game()