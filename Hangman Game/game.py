import random

word_list = ["aardvark", "baboon", "camel"]
word = random.choice(word_list)
placeholder = ""
placeholder = len(word) * "_ "
print(placeholder)

x = 0
correct_list = []
while x < len(word):
    letter = input("Guess a letter: ").lower()
    display = ""

    for i in word:
        if i== letter:
            display += letter + " "
            correct_list.append(letter)
            x+=1
        elif i in correct_list:
            display += i + " "
        else:
            display += "_ "

    print(display)
print("You win!")