import hangman_words as hw
import hangman_art as ha
import random

print(ha.logo)

word = random.choice(hw.word_list)
placeholder = []
wrongGuesses = []

for _ in range(len(word)):
    placeholder.append("_")

print(f"It's a {len(word)} letter word.")

lives = 6
while lives != 0:

    print(" ".join(placeholder))
    guessLetter = input("Guess a letter: ").lower()

    if guessLetter in wrongGuesses:
        print("You have already WRONGLY guessed this letter:",guessLetter)
        print("Your wrongly guessed letters are :", wrongGuesses)
        continue

    correct = False
    for index, letter in enumerate(word):
        if letter == guessLetter:

            if placeholder[index] == letter:
                print("You have already guessed this letter:",letter)
                correct = True
                break
            else:
                placeholder[index] = letter
                correct = True

    if "_" not in placeholder:
        print(" ".join(placeholder))
        print("====================== YOU WON ======================")
        break

    if not correct :
        print(f"The letter {guessLetter} is not in the word , you lose a life!")
        wrongGuesses.append(guessLetter)
        lives -= 1

    print(ha.stages[lives])
    print(f"====================== {lives}/6 LIVES LEFT ======================")

if lives == 0:
    print("====================== YOU LOST ======================")
    print("And Marty Died !")
    print("The word was:", word)
    print("Better luck next time!")