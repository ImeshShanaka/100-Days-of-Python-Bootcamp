from art import logo,vs
from game_data import data
import random

game = True
score = 0
option_2 = random.choice(data)


while game:
    print(logo)
    option_1 = option_2
    option_2 = random.choice(data)
    if option_1 == option_2:
        option_2 = random.choice(data)

    """Compare A datas"""
    name_1 = option_1["name"]
    desc_1 = option_1["description"]
    country_1 = option_1["country"]
    followers_1 =option_1["follower_count"]

    """Compare B datas"""
    name_2 = option_2["name"]
    desc_2 = option_2["description"]
    country_2 = option_2["country"]
    followers_2 =option_2["follower_count"]


    print(f"Compare A: {name_1}, a {desc_1}, from {country_1}")
    print(vs)
    print(f"Compare B: {name_2}, a {desc_2}, from {country_2}")
    answer = input("Who has more followers? Type 'A' or 'B': ").lower()

    if followers_1 > followers_2:
        if answer == "a":
            score += 1
            print(f"You're right! Current score: {score}.")
            print("\n" * 5)
        elif answer == "b":
            print(f"Sorry, that's wrong. Final score: {score}.")
            print("\n" * 5)
            break
        else:
            print("Wrong input, Enter the correct input.")
            print("\n" * 5)
    else:
        if answer == "b":
            score += 1
            print(f"You're right! Current score: {score}.")
            print("\n" * 5)
        elif answer == "a":
            print(f"Sorry, that's wrong. Final score: {score}.")
            print("\n" * 5)
            break
        else:
            print("Wrong input, Enter the correct input.")
            print("\n" * 5)
            