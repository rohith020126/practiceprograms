import random
logo=''' _   _                 _                     
| \ | |_   _ _ __ ___ | |__   ___ _ __       
|  \| | | | | '_ ` _ \| '_ \ / _ \ '__|      
| |\  | |_| | | | | | | |_) |  __/ |         
|_|_\_|\__,_|_| |_| |_|_.__/ \___|_|       _ 
 / ___|_   _  ___  ___ ___(_)_ __   __ _  | |
| |  _| | | |/ _ \/ __/ __| | '_ \ / _` | | |
| |_| | |_| |  __/\__ \__ \ | | | | (_| | |_|
 \____|\__,_|\___||___/___/_|_| |_|\__, | (_)
                                   |___/     '''
def check_answer(guess, answer):
    if guess>answer:
        print("Too high.")
        return False
    elif guess<answer:
        print("Too low.")
        return False
    else:
        print(f"You got it! The answer was {answer}.")
        return True
def playgame():
    print(logo)
    print("Welcome to the number guessing game!")
    print("I'm thinking of a number between 1 and 100.")
    choice=input("Choose a difficulty. Type 'easy' or 'hard': ").lower()
    if choice=="easy":
        attempts=10
    elif choice=="hard":
        attempts=5
    else:
        print("Invalid choice. Defaulting to 'easy' difficulty.")
        attempts=10
    number=random.randint(1,100)
    won=False
    while attempts>0:
        print(f"You have {attempts} attempts remaining to guess the number.")
        guess=int(input("Make a guess: "))
        if check_answer(guess, number):
            won=True
            break
        attempts-=1
    if not won:
        print(f"You've run out of guesses. The number was {number}.")
playgame() 
while input("Do you want to play again? Type 'y' or 'n': ").lower()=='y':
    print("\033c", end="")
    playgame()
