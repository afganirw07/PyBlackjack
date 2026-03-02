import os
import time
import random
import sys

# clear console
def clear_console():
    os.system('cls' if os.name == 'nt' else 'clear')

# exit game
def exit_game():
    clear_console()
    print("Goodbye!")
    time.sleep(2)
    sys.exit()

# draw card
def draw_card():
    return random.randint(1, 11)

# play game
def play(wallet):
    clear_console()

    player = [draw_card(), draw_card()]
    dealer = [draw_card(), draw_card()]

    while True:
        clear_console()
        print("Dealer shows:", dealer[0])
        print("Your hand:", sum(player))

        if sum(player) > 21:
            print("You Bust!")
            wallet -= 10
            break

        choice = input("1. Hit\n2. Stand\nChoice: ")

        if choice == "1":
            player.append(draw_card())
        elif choice == "2":
            break

    # dealer turn
    while sum(dealer) < 17:
        dealer.append(draw_card())

    print("\nFinal Hands")
    print("Dealer:", sum(dealer))
    print("Player:", sum(player))

    if sum(dealer) > 21 or sum(player) > sum(dealer):
        print("You Win!")
        wallet += 10
    elif sum(player) == sum(dealer):
        print("Draw!")
    else:
        print("Dealer Wins!")
        wallet -= 10

    input("Press Enter to continue...")
    main_menu(wallet)

def main_menu(wallet):
    clear_console()
    print("Wallet: $", wallet)
    print("1. Play")
    print("2. Exit")
    choice = input("Choice: ")

    if choice == "1":
        play(wallet)
    else:
        exit_game()

main_menu(100)