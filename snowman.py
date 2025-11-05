import random
import sys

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
        mistakes += 1
        print(stages[mistakes])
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
        for i, char in enumerate(secret_word):
            if guess == char:
                new_guessed_word += char.upper()
            elif current_guessed_word[i] != '_':
                new_guessed_word += current_guessed_word[i]
            else:
                new_guessed_word += '_'
        return new_guessed_word
    else:
        REMAINING_LIVES -= 1
        return current_guessed_word


def play_game():
    secret_word = get_random_word()
    masked_word = mask_secret_word(secret_word)
    guessed_word = masked_word
    already_guessed = []
    mistakes = 0

    print("Welcome to Snowman Meltdown!")
    print_snowman_stage(STAGES, mistakes)
#    print(secret_word.upper())
    print(f'Word: {' '.join(char for char in masked_word)}')
    print()
    while '_' in guessed_word:
        if REMAINING_LIVES >= 0:
            guess = input("Guess a letter: ").lower()
            if guess in already_guessed:
                print('You already guessed this letter.\n')
                continue
            already_guessed.append(guess)
            guessed_word  = check_guess(secret_word, guess, guessed_word)
            mistakes = print_snowman_stage(STAGES, mistakes)
            print(f'Word: {' '.join(char for char in guessed_word)}\n')
        else:
            print(f'Game Over! The word was: {secret_word}')
            sys.exit()
    print(f'Congratulations, you saved the snowman!')

if __name__ == "__main__":
    play_game()