logo = """
 _____________________
|  _________________  |
| | Imesh           | |  .----------------.  .----------------.  .----------------.  .----------------.
| |_________________| | | .--------------. || .--------------. || .--------------. || .--------------. |
|  ___ ___ ___   ___  | | |     ______   | || |      __      | || |   _____      | || |     ______   | |
| | 7 | 8 | 9 | | + | | | |   .' ___  |  | || |     /  \     | || |  |_   _|     | || |   .' ___  |  | |
| |___|___|___| |___| | | |  / .'   \_|  | || |    / /\ \    | || |    | |       | || |  / .'   \_|  | |
| | 4 | 5 | 6 | | - | | | |  | |         | || |   / ____ \   | || |    | |   _   | || |  | |         | |
| |___|___|___| |___| | | |  \ `.___.'\  | || | _/ /    \ \_ | || |   _| |__/ |  | || |  \ `.___.'\  | |
| | 1 | 2 | 3 | | x | | | |   `._____.'  | || ||____|  |____|| || |  |________|  | || |   `._____.'  | |
| |___|___|___| |___| | | |              | || |              | || |              | || |              | |
| | . | 0 | = | | / | | | '--------------' || '--------------' || '--------------' || '--------------' |
| |___|___|___| |___| |  '----------------'  '----------------'  '----------------'  '----------------'
|_____________________|
"""
print(logo)

def add(a,b):
    result = a + b
    return result

def sub(a,b):
    result = a - b
    return result 

def multify(a,b):
    result = a * b
    return result

def divide(a,b):
    result = a / b
    return result

def calculator():
    result = 0
    programme = True

    first_num = float(input("What is the First number?: "))
    while programme:
        print("+")
        print("-")
        print("*")
        print("/")
        operation = input("Pick an operation: ")
        second_num = float(input("What is the Next number?: "))
        if operation == "+":
            result = add(a = first_num, b= second_num)
        elif operation == "-":
            result = sub(a = first_num, b= second_num)
        elif operation == "*":
            result = multify(a = first_num, b= second_num)
        elif operation == "/":
            result = divide(a = first_num, b= second_num)
        else:
            print("Enter the correct operation!")
            break
        print(f"{first_num} {operation} {second_num} = {result}")
        continue_programme = input(f"Type 'y' to continue with {result}, or type 'n' to start a new calculation and type 'q' to quit: ")
        continue_programme = continue_programme.lower()
        if continue_programme == "y":
            programme = True
            first_num = result
        elif continue_programme == "q":
            programme = False
            print("Good Bye!")
            break
        elif continue_programme == "n":
            print("\n" * 100)
            calculator()
        else:
            print("Wrong input!")
            calculator()

calculator()
