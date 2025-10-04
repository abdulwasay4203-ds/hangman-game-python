#hangman game

import random

words = ["apple", "monkey", "java", "icecream", "potato", "popcorn"]

word = random.choice(words)
guessed = ["_"] * len(word)

attempts = 6
guessed_letters = []

print("Welcome To The Hangman Game!")
print("\nGuess The Word:")
print(" ".join(guessed))

while attempts > 0 and "_" in guessed:
    guess = input("\nEnter a Letter: ").lower()

    if not guess.isalpha() or len(guess) != 1:
        print("Please Enter Only Alphabet Letters.")
        continue

    if guess in guessed_letters:
        print("\nYou've Already Guessed That Letter.")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct!")

        for i in range(len(word)):
            if word[i] == guess:
                guessed[i] = guess   

    else:
        attempts -= 1
        print("Wrong! Attempts Left:", attempts)

    print(" ".join(guessed))

if "_" not in guessed:
    print("\n Congratulations! You Win!")
    print("The Word Was:", word)
else:
    print("\n Better Luck Next Time!")
    print("The Word Was:", word)
