import random
from ascii_art import STAGES, WORDS
def get_random_word():
    """Selects a random word from the list."""
    return WORDS[random.randint(0, len(WORDS) - 1)]

def play_game():
    secret_word = get_random_word()
    mistakes = 0
    print(STAGES[mistakes])
    print("Welcome to Snowman Meltdown!")
    guessed_letters = []
    while mistakes < len(STAGES) - 1:
          guess = input("Guess a letter: ").lower()

        # Validation: ensure only a single alphabetical character
          if not guess.isalpha() or len(guess) != 1:
            print("Please enter a single letter.")
            continue
          if guess in secret_word:
              print(f"Correct! {guess} is in the word.")
              guessed_letters.append(guess)
          else:
              mistakes += 1
              print(f"Wrong! You have {len(STAGES) - 1 - mistakes} tries left.")
              
          print(STAGES[mistakes])
          
          # Check if the playr won 
          if all(letter in guessed_letters for letter in secret_word):
              print("Congratulations! You saved the snowman!")
              return
    print(f"Game Over! The word was: {secret_word}")
