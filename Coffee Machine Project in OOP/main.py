from menu import Menu, MenuItem
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
from res import art

print(art)

menu = Menu()
money_machine = MoneyMachine()
coffee_maker = CoffeeMaker()

is_machine_on = True
while is_machine_on:
    choice = input("What would you like? (espresso/latte/cappuccino/): ").lower()
    if choice == "report":
        coffee_maker.report()
        money_machine.report()
    elif choice == "off":
        print("Good Bye!.........")
        is_machine_on = False
    else:
        drink = menu.find_drink(choice)
        if coffee_maker.is_resource_sufficient(drink):
            if money_machine.make_payment(drink.cost):
                coffee_maker.make_coffee(drink)

