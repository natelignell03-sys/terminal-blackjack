import time
from deck import Deck
from player import Dealer
from player import Player

def show_hand(name, hand):
    print(f"\n{name}'s hand:")
    for card in hand:
        print(card)

# -----
# Setup
# -----
dealer = Dealer()
player = Player()
deck = Deck()
# Track results across multiple rounds
wins = 0
losses = 0
ties = 0
# Welcome message and game instructions
print("\n================================")
print("       WELCOME TO BLACKJACK!")
print("================================")
print("HOW TO PLAY:")
print("- Your goal is to get closer to 21 than the dealer.")
print("- Going over 21 means you bust and lose.")
print("- Number cards are worth their face value.")
print("- Face cards (J, Q, K) are worth 10.")
print("- Aces are worth 1 or 11.")
print("- Type 'hit' to draw another card.")
print("- Type 'stand' to keep your current hand.")
print("- The dealer draws until reaching at least 17.")
print("================================")
print("Good luck!\n")
while True:
    start_game = input("Type 'play' to begin a new game: ").strip().lower()
    if start_game == "play":
        break

# ---------
# Game Loop
# ---------
while True:
    print("\n================================")
    print("          NEW ROUND")
    print("================================")
    print("\n" + "-" * 40)
    dealer_score = 0
    player_score = 0
    player_bust = False
    round_over = False

    dealer.reset_hand()
    player.reset_hand()
    deck.reset_deck()

    # Dealer draws 2 cards
    dealer.draw_card(deck)
    dealer.draw_card(deck)

    time.sleep(1)

    # Reveal 1 dealer card
    print("\nDealer's Hand:")
    print(dealer.hand[0])
    print("Second card is face down")

    time.sleep(1)

    # Player draws 2 cards
    player.draw_card(deck)
    player.draw_card(deck)

    show_hand("Player", player.hand)
    
    player_score = player.get_score()
    print("Player score: ", player_score)

    time.sleep(1)

    # Check for early Blackjack
    dealer_score = dealer.get_score()
    if player_score == 21 and dealer_score == 21:
        print("\nYou and the dealer have Blackjack! It's a tie!")
        show_hand("Dealer", dealer.hand)
        ties += 1
        round_over = True

    elif dealer_score == 21:
        print("\nDealer has Blackjack! You lose.")
        show_hand("Dealer", dealer.hand)
        losses += 1
        round_over = True

    # -----------
    # Player Turn
    # -----------
    if not round_over:
        while True:

            # Check for blackjack (auto-win)
            if player_score == 21:
                print("Blackjack! You win!")
                show_hand("Dealer", dealer.hand)
                wins += 1
                round_over = True
                break

            # Players enters 'hit' or 'stand'
    # Ask the player for a valid choice
            while True:
                player_turn = input("Enter 'hit' or 'stand': ").strip().lower()

                if player_turn in ("hit", "stand"):
                    break

                print("Invalid choice! Please enter 'hit' or 'stand'.")

            if player_turn == 'hit':
                player.draw_card(deck)
                show_hand("Player", player.hand)

            # Determine player score
            player_score = player.get_score()
            print("Player score: ", player_score)

            # Player bust logic
            if player_score > 21:
                print("You bust!")
                losses += 1
                player_bust = True
                break

            # when player stands
            if player_turn == 'stand':
                break
        
        time.sleep(1)

        if player_bust:
            show_hand("Dealer", dealer.hand)
            print("Dealer wins!")
            losses += 1
            round_over = True
        
        # ------------
        # Dealer Logic
        # ------------
        if not round_over:
            # Reveal Dealer hand
            show_hand("Dealer", dealer.hand)

            # Dealer draws more if total < 17
            while dealer_score < 17:
                dealer.draw_card(deck)
                print("Dealer draws:", dealer.hand[-1])
                dealer_score = dealer.get_score()

            # Dealer bust logic
            if dealer_score > 21:
                print("Dealer busts!")
                print("You win!")
                wins += 1
            elif player_score > dealer_score:
                print("You win!")
                wins += 1
            elif dealer_score > player_score:
                print("Dealer wins!")
                losses += 1
            else:
                print("It's a tie!")
                ties += 1
    # Display the scoreboard after each round
    print("\n===== SESSION SCOREBOARD =====")
    print("Wins:", wins)
    print("Losses:", losses)
    print("Ties:", ties)
    print("==============================")


    # Final Score
    print(f"\nFinal Scores — You: {player_score} | Dealer: {dealer_score}")

    play_again = input("Play again? (yes/no): ").lower()
    if play_again != "yes":
        break