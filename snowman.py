import random
import sys
from curses.ascii import isdigit

REMAINING_LIVES = 2

# Snowman ASCII Art stages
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

# List of secret words
WORDS = ["python", "git", "github", "snowman", "meltdown"]

def get_random_word():
    """Selects a random word from the list."""
    return WORDS[random.randint(0, len(WORDS) - 1)]

def print_snowman_stage(stages, mistakes):
    global REMAINING_LIVES
    stage_index = 2

    if REMAINING_LIVES < stage_index:
        if mistakes < len(stages):
            print(stages[mistakes])
        else:
            print(stages[-1])
    else:
        print(stages[0])

    return mistakes

def mask_secret_word(secret_word):
    """Returns the secret word as underscores."""
    return '_' * len(secret_word)


def check_guess(secret_word, guess, current_guessed_word):
    """Checks if the guess is correct and updates the guessed word."""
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
    is_restarted = True

    while is_restarted:

        secret_word = get_random_word()
        masked_word = mask_secret_word(secret_word)
        guessed_word = masked_word
        already_guessed = []
        is_wrong = False
        mistakes = 0

        print("Welcome to Snowman Meltdown!")
        print_snowman_stage(STAGES, mistakes)
    #    print(secret_word.upper())
        print(f'Word: {' '.join(char for char in masked_word)}')
        print()
        while '_' in guessed_word:
            try:
                if REMAINING_LIVES >= 0:

                    guess = input("Guess a letter: ").lower()

                    if guess in already_guessed:
                        print('\nYou already guessed this letter.\n')
                        continue
                    elif isdigit(guess):
                        print(f'\nOnly alphabetic characters are allowed!\n')
                        continue

                    already_guessed.append(guess)
                    guessed_word, is_wrong = check_guess(secret_word, guess, guessed_word)
                    if is_wrong:
                        mistakes += 1
                    print_snowman_stage(STAGES, mistakes)

                    print(f'Word: {' '.join(char for char in guessed_word)}\n')

                    if '_' not in guessed_word:
                        print(f'Congratulations, you saved the snowman!\n')

                else:
                    print(f'Game Over! The word was: {secret_word}')
                    break

            except TypeError:
                print(f'\nOnly single characters allowed!\n')

        restart_request = input(f'You want to play another round? (y/n)')
        if restart_request == 'y':
            print("\n" * 100)

        elif restart_request == 'n':
            is_restarted = False
            print("\n" * 100)

        else:
            print(f'Only "y" (yes) or "n" (no) are excepted.')
            continue

if __name__ == "__main__":
    play_game()