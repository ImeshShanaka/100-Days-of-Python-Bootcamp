import random
from art import logo

print(logo)
print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100.")
level = input("Choose a difficulty. Type 'easy' or 'hard': ")
level = level.lower()


random_number = random.randint(1,101)

game = True
if level == "easy":
    attempts = 10
    print(f"You have {attempts} attempts remaining to guess the number.")

    while game:
        guess_number = int(input("Make a guess: "))
        if attempts <= 0:
            print("You Loose! All attempts are Over")
            game = False
            break
        if guess_number == random_number:
            game = False
            print("You Win!")
        elif guess_number > random_number:
            attempts -= 1
            print("Too high.")
            print("Guess again.")
            print(f"You have {attempts} attempts remaining to guess the number.")
            print("\n" * 3)
        elif guess_number < random_number:
            attempts -= 1
            print("Too low.")
            print("Guess again.")
            print(f"You have {attempts} attempts remaining to guess the number.")
            print("\n" * 3)

elif level == "hard":
    attempts = 5
    print(f"You have {attempts} attempts remaining to guess the number.")
    
    while game:
        guess_number = int(input("Make a guess: "))
        if attempts <= 0:
            print("You Loose! All attempts are Over")
            game = False
            break
        if guess_number == random_number:
            game = False
            print("You Win!")
        elif guess_number > random_number:
            attempts -= 1
            print("Too high.")
            print("Guess again.")
            print(f"You have {attempts} attempts remaining to guess the number.")
            print("\n" * 3)
        elif guess_number < random_number:
            attempts -= 1
            print("Too low.")
            print("Guess again.")
            print(f"You have {attempts} attempts remaining to guess the number.")
            print("\n" * 3)

else:
    print("Enter the correct choice!")