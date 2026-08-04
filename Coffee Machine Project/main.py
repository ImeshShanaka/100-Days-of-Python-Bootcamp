from res import art
MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "milk": 0,
            "coffee": 18,
        },
        "cost": 1.50,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.50,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.00,
    }
}


resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

Total_money = 0
def make_coffee(flavour):
    resources["water"] -= MENU[flavour]["ingredients"]["water"]
    resources["milk"] -= MENU[flavour]["ingredients"]["milk"]
    resources["coffee"] -= MENU[flavour]["ingredients"]["coffee"]
    print(f"Here is your 🍵 {flavour}. Enjoy!")
    print("\n" * 6)


def check_coins(flavour):
    global Total_money
    print("Please insert coins.")
    while True:
        try:
            quarter = int(input("How many quarters?: "))
            dimes = int(input("How many dimes?: "))
            nickle = int(input("How many nickles?: "))
            pennies = int(input("How many pennies?: "))
            break
        except ValueError:
            print("Please enter a valid number.")
    money = (
        quarter * 0.25 +
        dimes * 0.10 +
        nickle * 0.05 +
        pennies * 0.01
    )
    cost = MENU[flavour]["cost"]
    if cost == money:
        Total_money+= cost
        make_coffee(flavour)
        return
    elif cost < money:
        Total_money+= cost
        change = money - cost
        change = round(change,2)
        print(f"Here get your change money. ${change}")
        make_coffee(flavour)
        return        
    else:
        print("Sorry that's not enough money. Money refunded.")
        return


def check_resources(flavour, resources):
    ingredients = MENU[flavour]["ingredients"]

    for item in ingredients:
        if resources[item] < ingredients[item]:
            print(f"Sorry there is not enough {item}.")
            return

    check_coins(flavour)
    

print(art)

machine = True
while machine:
    flavour = input("What would you like? (espresso/latte/cappuccino): ").lower()
    if flavour == "off":
        machine = False
        print("Good Bye!")
    elif flavour == "report":
        for ind,value in resources.items():
            if ind == "water" or ind == "milk":
                print(f"{ind}: {value}ml")
            elif ind == "coffee":
                print(f"{ind}: {value}g")
        print(f"Money: ${Total_money}")
    elif flavour == "espresso":
        check_resources(flavour,resources)
    elif flavour == "latte":
        check_resources(flavour,resources)
    elif flavour == "cappuccino":
        check_resources(flavour,resources)
    else:
        print("Please enter the correct choice!")
    