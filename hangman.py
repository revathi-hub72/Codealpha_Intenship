
import random

# List of 5 predefined words
words = ["python", "apple", "tiger", "school", "flower"]

# Select a random word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum incorrect guesses
max_attempts = 6
wrong_guesses = 0

print("================================")
print("       WELCOME TO HANGMAN")
print("================================")
print("Guess the hidden word!")
print("You have 6 incorrect guesses.")

# Main game loop
while wrong_guesses < max_attempts:

    # Display the word with blanks
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Wrong guesses left:", max_attempts - wrong_guesses)

    # Check if the player won
    if all(letter in guessed_letters for letter in secret_word):
        print("\nCongratulations! You won!")
        break

    # Get user input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter!")
        continue

    guessed_letters.append(guess)

    # Check the guessed letter
    if guess in secret_word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")

# Check if the player lost
if wrong_guesses == max_attempts:
    print("\nSorry! You lost.")
    print("The correct word was:", secret_word)

print("\nThank you for playing Hangman!")
