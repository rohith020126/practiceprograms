import random
HangmanPICS = ['''
  +---+
  |   |
      |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========''', '''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========''']
hangman_status=HangmanPICS[0]
word_list = ["ardvark", "baboon", "camel"]
chosen_word = random.choice(word_list)
for letter in chosen_word:
    print("_", end=" ")
game_over = False
letters_guessed = []
i=0
while not game_over:
    guess = input("\nGuess a letter: ").lower()
    if guess in letters_guessed:
        print("You have already guessed that letter. Try again.")
        continue
    display=""
    for letter in chosen_word:
        if letter == guess:
            display += letter
        elif letter in letters_guessed:
            display += letter
        else:
            display += "_"
    letters_guessed.append(guess)
    if guess not in chosen_word:
            i += 1
            hangman_status=HangmanPICS[i]
            if i == 6:
                game_over = True
                print("You lose!")
                print(f"The word was {chosen_word}")
    print(display)
    print(hangman_status)
    print(f"You have {6-i} lives left")
    if display == chosen_word:
        game_over = True
        print("You win!")