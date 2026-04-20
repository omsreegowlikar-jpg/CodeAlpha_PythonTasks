import random

words = ["python", "apple", "mango", "chair", "table"]
word = random.choice(words)

guessed = ["_"] * len(word)
attempts = 6

print("Welcome to Hangman Game!")

guesses = ["a", "e", "i", "o", "u", "p", "t"]

for guess in guesses:
    print("\nGuess:", guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess
    else:
        attempts -= 1

    print("Word:", " ".join(guessed))
    print("Attempts left:", attempts)

if "_" not in guessed:
    print("You won! Word:", word)
else:
    print("You lost! Word:", word)
