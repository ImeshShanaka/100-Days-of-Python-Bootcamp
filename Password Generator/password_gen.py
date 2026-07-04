import random

letters_list = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
                'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z',
                'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L',
                'M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']

symbols_list = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

numbers_list = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

print("Welcome to the PyPassword Generator!")
print("How many letters would you like in your password?")
letters = int(input("your choice: "))
print("How many symbols would you like?")
symbols = int(input("your choice: "))
print("How many numbers would you like?")
numbers = int(input("your choice: "))

password_list = []

for le in range(0, letters):
    password_list.append(random.choice(letters_list))

for sy in range(0, symbols):
    password_list.append(random.choice(symbols_list))

for nu in range(0, numbers):
    password_list.append(random.choice(numbers_list))

random.shuffle(password_list)

password = ""
for i in password_list:
    password = password + i


print(f"Your password is: {password}")