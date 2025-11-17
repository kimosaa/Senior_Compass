"""
Player class for the Senior Compass Card Game Module
"""

from typing import List
from .card import Card
from .deck import Deck


class Player:
    """
    Represents a player with a hand of cards.

    Designed for simplicity with clear, readable output suitable for seniors.
    """

    def __init__(self, name: str = "Player"):
        """
        Initialize a player with a name and empty hand.

        Args:
            name: The player's name (default: "Player")
        """
        self.name = name
        self.hand: List[Card] = []

    def draw(self, deck: Deck) -> bool:
        """
        Adds a card from the deck to the player's hand.

        Args:
            deck: The deck to draw from

        Returns:
            True if card was drawn successfully, False if deck is empty
        """
        card = deck.deal()
        if card:
            self.hand.append(card)
            return True
        return False  # Draw failed (deck empty)

    def show_hand(self):
        """
        Prints all cards in the player's hand in a clear, simple list.

        Uses large, readable formatting suitable for the Senior Compass UI.
        """
        print(f"\n--- {self.name}'s Hand ---")
        if not self.hand:
            print("Hand is empty.")
            return

        # Simple, readable format suitable for the Senior Compass UI
        for i, card in enumerate(self.hand, 1):
            print(f"{i}. {card}")
        print("--------------------")

    def get_hand_size(self) -> int:
        """Returns the number of cards in the player's hand."""
        return len(self.hand)

    def play_card(self, index: int) -> Card:
        """
        Remove and return a card from the player's hand by index.

        Args:
            index: The position of the card to play (0-based)

        Returns:
            The card at the specified index

        Raises:
            IndexError: If index is out of range
        """
        if 0 <= index < len(self.hand):
            return self.hand.pop(index)
        raise IndexError(f"Card index {index} is out of range")

    def has_cards(self) -> bool:
        """Returns True if the player has cards in their hand."""
        return len(self.hand) > 0

    def __str__(self) -> str:
        """Returns a string representation of the player."""
        return f"{self.name} with {len(self.hand)} cards"
