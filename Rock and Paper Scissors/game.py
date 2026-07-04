import random

rock = """
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
"""

paper = """
     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)
"""

scissors = """
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
"""

print("What do you Choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.")

user_choice = int(input("Your Choice: "))
comp_choice = random.randint(0,2)

def game_instructions():
    if user_choice >= 3 or user_choice < 0:
        print("You typed an invalid number, you Lose!")
    elif user_choice == 2 and comp_choice == 0:
        print("You Loose!, Computer Wins!")
    elif user_choice == 1 and comp_choice == 2:
        print("You Loose!, Computer Wins!")
    elif user_choice == 0 and comp_choice == 1:
        print("You Loose!, Computer Wins!")
    elif comp_choice == 2 and user_choice ==0:
        print("You win!")
    elif comp_choice == 1 and user_choice == 2:
        print("You win!")
    elif comp_choice == 0 and user_choice == 1:
        print("You win!")
    elif comp_choice == user_choice:
        print("It's a Draw!")

def print_user_choices():
    if user_choice == 0:
        print(rock)
    elif user_choice == 1:
        print(paper)
    elif user_choice == 2:
        print(scissors)
    else:
        print("You typed an invalid number, you Lose!")
        exit()

def print_comp_choices():
    if comp_choice == 0:
        print(rock)
    elif comp_choice == 1:
        print(paper)
    elif comp_choice == 2:
        print(scissors)

print_user_choices()
print_comp_choices()
game_instructions()


