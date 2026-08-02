import random
logo = r"""
.------.            _     _            _    _            _    
|A_  _ |.          | |   | |          | |  (_)          | |   
|( \/ ).-----.     | |__ | | __ _  ___| | ___  __ _  ___| | __
| \  /|K /\  |     | '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
|  \/ | /  \ |     | |_) | | (_| | (__|   <| | (_| | (__|   < 
`-----| \  / |     |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\\
      |  \/ K|                            _/ |                
      `------'                           |__/           
"""
print(logo)

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

def blackjack():
      user_cards = random.choices(cards,k = 2)
      user_score = sum(user_cards)
      if user_score > 21:
            print("💥 Bust! You went over 21. You lose.")
      print(f"Your Cards: {user_cards}, Current Score: {user_score}")
      com_cards = random.choices(cards, k = 1)
      print(f"Computer's First Card: {com_cards}")
      second_com_card = random.choices(cards, k =1)
      com_score = sum(com_cards) + sum(second_com_card)
      if com_score < 17:
            third_com_card = random.choices(cards, k =1)
            com_score = com_score + sum(third_com_card)
      com = com_cards + second_com_card
      user = user_cards        
      another_card = input("Type 'y' to get another card, type 'n' to pass: ")
      another_card = another_card.lower()
      if another_card == "y":
            second_user_card = random.choices(cards, k =1)
            user = second_user_card + user_cards
            user_score = sum(second_user_card) +user_score
            if user_score > 21:
                  print("💥 Bust! You went over 21. You lose.")
            elif com_score > 21:
                  print("✅ Victory! Computer went over 21. You win!")
            else:
                  print(f"Your Final hand: {user}, Final Score: {user_score}")
                  print(f"Computer's Final hand: {com}, Final Score: {com_score}")
                  if user_score == com_score:
                        print("🔄 Same score! Draw.")
                  elif user_score > com_score:
                        print("✅ Victory! Well played!")
                  else:
                        print("❌ Defeat! Better luck next time.")
      elif another_card == "n":
            print(f"Your Final hand: {user}, Final Score: {user_score}")
            print(f"Computer's Final hand: {com}, Final Score: {com_score}")
            if user_score == com_score:
                  print("🔄 Same score! Draw.")
            elif user_score > com_score:
                  print("✅ Victory! Well played!")
            else:
                  print("❌ Defeat! Better luck next time.")
      else:
            print("Enter the correct input!")



continue_game = True

while continue_game:
      game = input("Do you want to play a game of Blackjack? Type 'y' or 'n': ")
      game = game.lower()
      if game == "y":
            blackjack()
            print(" " * 20)
      elif game == "n":
            print("Good Bye!")
            continue_game = False
            exit()
      else:
            print("Enter the correct choice!")