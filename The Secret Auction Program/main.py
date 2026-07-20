logo = '''
  _______ _             _____ _ _            _                        _   _             
 |__   __| |           / ____(_) |          | |       /\             | | (_)            
    | |  | |__   ___  | (___  _| | ___ _ __ | |_     /  \  _   _  ___| |_ _  ___  _ __  
    | |  | '_ \ / _ \  \___ \| | |/ _ \ '_ \| __|   / /\ \| | | |/ __| __| |/ _ \| '_ \ 
    | |  | | | |  __/  ____) | | |  __/ | | | |_   / ____ \ |_| | (__| |_| | (_) | | | |
    |_|  |_| |_|\___| |_____/|_|_|\___|_| |_|\__| /_/    \_\__,_|\___|\__|_|\___/|_| |_|                                                                                        
                         ___________
                         \         /
                          )_______(
                          |"""""""|_.-._,.---------.,_.-._
                          |       | | |               | | ''-.
                          |       |_| |_             _| |_..-'
                          |_______| '-' `'---------'` '-'
                          )"""""""(
                         /_________\\
                       .-------------.
                      /_______________\\
'''
print(logo)
print("Welcome to the Secret Auction Programme.")

bid_list = {}

programme = True
while programme:
  name = input("What is your name?: ")
  bid = int(input("What is your bid?: Rs."))
  bid_list[name] = bid
  any_bidders = input("Are there any other bidders? Type 'yes' or 'no'.")
  any_bidders = any_bidders.lower()

  if any_bidders == "yes":
    print("\n" * 100)
    programme = True
  elif any_bidders == "no":
    def_price = 0
    def_name = ""
    for name,price in bid_list.items():
      if def_price < price:
        def_price = price
        def_name = name
    programme = False
    print(f"Winner is {def_name} and their Bid price is Rs.{def_price}.")
    break
  else:
    print("Enter the correct choice.")
    programme = True

