import random
wordList= ["apple", "banana", "grape", "mango", "peach"]

#choosing one random word
secretWord = random.choice(wordList)
## secretWord="apple"
guessedLetters = []
incorrectGusses= 0
maxIncorrect=6

print("Welcome to Hangman!")

while incorrectGusses < maxIncorrect:

    display =""
    for letter in secretWord:
        if letter in guessedLetters:
            display+=letter
        else:
            display+="_"
    print("\nWord:", display)
    print("Incorrect guesses left: ", maxIncorrect - incorrectGusses)

    if display == secretWord:
        print("You guessed the word correctly!")
        break

    guess = input("Enter a letter: ").lower()

    if len(guess)!= 1 or not guess.isalpha():
        print("Enter a single valid letter.")
        continue

    if guess in guessedLetters:
        print("You already guessed that letter!")
        continue

    guessedLetters.append(guess)

    if guess in secretWord:
        print("Correct!")

    else:
        print("Wrong!")
        incorrectGusses +=1

if incorrectGusses == maxIncorrect:
    print("\n💀 Game Over! The word was:", secretWord)   



