import random
# Rock
rock="""
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

# Paper
paper="""
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

# Scissors
scissors="""
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""
print("Type 0 for Rock, 1 for Paper or 2 for Scissors")
user_choice = int(input("What do you choose? "))
computer_choice = random.randint(0,2)
print(f"Computer chose {computer_choice}")
if user_choice == 0 and computer_choice == 2:
    print("user chose:",rock)
    print("computer chose:",scissors)
    print("You win!")
elif user_choice == 0 and computer_choice == 0:
    print("user chose:",rock)
    print("computer chose:",rock)
    print("It's a draw!")
elif user_choice == 0 and computer_choice == 1:
    print("user chose:",rock)
    print("computer chose:",paper)
    print("You lose!")
elif user_choice == 1 and computer_choice == 0:
    print("user chose:",paper)
    print("computer chose:",rock)
    print("You win!")
elif user_choice == 1 and computer_choice == 1:
    print("user chose:",paper)
    print("computer chose:",paper)
    print("It's a draw!")
elif user_choice == 1 and computer_choice == 2:
    print("user chose:",paper)
    print("computer chose:",scissors)
    print("You lose!")
elif user_choice == 2 and computer_choice == 0:
    print("user chose:",scissors)
    print("computer chose:",rock)
    print("You lose!")
elif user_choice == 2 and computer_choice == 1:
    print("user chose:",scissors)
    print("computer chose:",paper)
    print("You win!")
elif user_choice == 2 and computer_choice == 2:
    print("user chose:",scissors)
    print("computer chose:",scissors)
    print("It's a draw!")