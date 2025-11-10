"""
Game class for the Senior Compass Card Game Module
"""

from .deck import Deck
from .player import Player


class Game:
    """
    A foundational class for card games, setting up the deck and player.

    This serves as the base for simple card games like Solitaire.
    Designed with accessibility in mind for senior users.
    """

    def __init__(self, player_name: str = "Evelyn"):
        """
        Initialize a new game with a player and deck.

        Args:
            player_name: Name of the player (default: "Evelyn")
        """
        self.deck = Deck()
        self.player = Player(player_name)
        self.setup_game()

    def setup_game(self):
        """
        Sets up the initial state: shuffles the deck and deals the starting hand.

        Default setup deals 7 cards to the player.
        """
        print("\n[Senior Compass Card Game Setup]")
        self.deck.shuffle()

        # Deal initial hand of 7 cards
        initial_deal_size = 7
        print(f"Dealing {initial_deal_size} cards to {self.player.name}...")
        for _ in range(initial_deal_size):
            self.player.draw(self.deck)

    def start_loop_placeholder(self):
        """
        Placeholder for the main game logic loop.

        This method demonstrates where specific game rules would be implemented.
        """
        print("\nGame logic loop started. (Further game rules would be implemented here.)")
        # Example of a turn:
        # while game_is_active:
        #     action = self.get_player_action()
        #     self.process_action(action)
        print(f"Deck remaining: {len(self.deck.cards)} cards.")

    def get_deck_status(self) -> str:
        """Returns a string describing the current deck status."""
        return f"Deck has {self.deck.cards_remaining()} cards remaining"

    def get_player_status(self) -> str:
        """Returns a string describing the current player status."""
        return f"{self.player.name} has {self.player.get_hand_size()} cards in hand"

    def reset_game(self):
        """
        Resets the game to initial state.

        Creates a new deck, clears the player's hand, and runs setup again.
        """
        print("\n[Resetting Game]")
        self.deck = Deck()
        self.player.hand = []
        self.setup_game()

    def __str__(self) -> str:
        """Returns a string representation of the game state."""
        return (
            f"Card Game - Player: {self.player.name}, "
            f"Hand: {self.player.get_hand_size()} cards, "
            f"Deck: {self.deck.cards_remaining()} cards"
        )
