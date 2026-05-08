import random

words = ["apple", "tiger", "chair", "bread", "river"]

word = random.choice(words)
guessed_letters = []
attempts = 6
display = ["_"] * len(word)

print("Welcome to Hangman Game")

while attempts > 0:
    print("\nWord:", " ".join(display))
    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("You already guessed this letter")
        continue

    guessed_letters.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
        print("Correct guess")
    else:
        attempts -= 1
        print("Wrong guess. Attempts left:", attempts)

    if "_" not in display:
        print("You won! The word is:", word)
        break

if "_" in display:
    print("Game over! The word was:", word)