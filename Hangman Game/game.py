import random
import words_list

hangman_logo = ''' _                                             
| |                                            
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |                      
                   |___/                       '''

stages = ['''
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

print(hangman_logo)
word = random.choice(words_list.words)
placeholder = ""
placeholder = len(word) * "_ "
print(placeholder)

x = 0
hangman = 0
correct_list = []
while x < len(word):
    letter = input("Guess a letter: ").lower()
    display = ""
    found = False

    for i in word:
        if i== letter:
            found = True
            display += letter + " "
        elif i in correct_list:
            display += i + " "
        else:
            display += "_ "
    print(display)
    
    if found == True:
        display += letter + " "
        correct_list.append(letter)
        print("Correct guess!")
        x = 0
        for i in word:
            if i in correct_list:
                x += 1
                if x == len(word):
                    print("*********** You win! ***********")
                    break
    else:
        hangman += 1
        print("Incorrect guess!")
        print("You have " + str(6 - hangman) + " guesses left.")
        print(stages[hangman])
        if hangman == 6:
            print("*********** You lose! ***********")
            break