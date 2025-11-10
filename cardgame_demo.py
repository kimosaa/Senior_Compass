"""
Senior Compass Card Game - Demonstration Script

This script demonstrates the functionality of the card game module
as specified in the Senior Compass PRD.

Designed for simplicity and readability for senior users.
"""

from cardgame import Card, Deck, Player, Game


def main():
    """Main demonstration function."""
    print("=" * 60)
    print("SENIOR COMPASS CARD GAME - DEMONSTRATION")
    print("=" * 60)

    # 1. Create a new Game instance (which creates and shuffles a deck)
    solitaire_game = Game(player_name="Evelyn")

    # 2. The player and the initial hand of 7 cards have already been created and dealt
    # in the Game.__init__ and Game.setup_game methods.

    # 3. Printing the player's hand in a simple, readable format
    solitaire_game.player.show_hand()

    # Example of a player drawing another card during gameplay
    print("\n--- Gameplay Example ---")
    solitaire_game.player.draw(solitaire_game.deck)
    print("Evelyn draws a card.")
    solitaire_game.player.show_hand()

    # Placeholder for the main game loop
    solitaire_game.start_loop_placeholder()

    # Additional demonstrations
    print("\n" + "=" * 60)
    print("ADDITIONAL FEATURES DEMONSTRATION")
    print("=" * 60)

    # Show game status
    print(f"\n{solitaire_game.get_deck_status()}")
    print(f"{solitaire_game.get_player_status()}")

    # Demonstrate playing a card
    print("\n--- Playing a Card ---")
    if solitaire_game.player.has_cards():
        played_card = solitaire_game.player.play_card(0)
        print(f"Evelyn plays: {played_card}")
        solitaire_game.player.show_hand()

    # Show final game state
    print("\n--- Final Game State ---")
    print(solitaire_game)

    print("\n" + "=" * 60)
    print("DEMONSTRATION COMPLETE")
    print("=" * 60)


def demo_basic_components():
    """Demonstrate individual card game components."""
    print("\n\n" + "=" * 60)
    print("BASIC COMPONENTS DEMONSTRATION")
    print("=" * 60)

    # Create and display individual cards
    print("\n1. Creating Individual Cards:")
    card1 = Card("Hearts", "Ace")
    card2 = Card("Spades", "King")
    print(f"   Card 1: {card1}")
    print(f"   Card 2: {card2}")

    # Create and shuffle a deck
    print("\n2. Creating and Shuffling a Deck:")
    deck = Deck()
    print(f"   New deck created with {len(deck)} cards")
    deck.shuffle()

    # Deal some cards
    print("\n3. Dealing Cards:")
    dealt_cards = []
    for i in range(5):
        card = deck.deal()
        if card:
            dealt_cards.append(card)
            print(f"   Dealt card {i + 1}: {card}")

    # Create a player and add cards
    print("\n4. Creating a Player:")
    player = Player("David")
    print(f"   Player created: {player}")

    # Draw cards from deck
    print("\n5. Player Drawing Cards:")
    for i in range(3):
        if player.draw(deck):
            print(f"   {player.name} drew card {i + 1}")

    player.show_hand()

    print("\n" + "=" * 60)


if __name__ == "__main__":
    # Run main demonstration
    main()

    # Run basic components demonstration
    demo_basic_components()
