import random

word_bank = ["apple", "banana", "cherry", "grape", "orange"]

word = random.choice(word_bank)

guessedWord = ["_"] * len(word)
guessedWord = ["_"] * len(word)
guessedWord = ["_"] * len(word)
guessedWord = ["_"] * len(word)
guessedWord = ["_"] * len(word)
 

attempts = 10

while attempts > 0:
    print("Current word: " + " ".join(guessedWord))
    guess = input("Guess a letter: ").lower()

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                guessedWord[i] = guess
                print('Great Guess!')
    else:
        attempts -= 1
        print('Wrong Guess! Attempts left: ' + str(attempts))

    if "_" not in guessedWord:
        print("Congratulations! You've guessed the word: " + word)
        break

    if attempts == 0 and '_' in guessedWord:
        print("Sorry, you've run out of attempts. The word was: " + word)