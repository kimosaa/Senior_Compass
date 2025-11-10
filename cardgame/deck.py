"""
Deck class for the Senior Compass Card Game Module
"""

import random
from typing import List, Optional
from .card import Card


# Configuration for Readability (Senior-Friendly UI)
# Use full suit names for clarity, as requested for simple output.
SUITS = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
RANKS = ['Ace', '2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King']


class Deck:
    """
    Represents a standard 52-card deck.

    Provides methods to shuffle and deal cards.
    """

    def __init__(self):
        """Initialize a full deck of 52 cards."""
        # Generates a full deck of 52 Card objects
        self.cards: List[Card] = [Card(suit, rank) for suit in SUITS for rank in RANKS]

    def shuffle(self):
        """
        Randomizes the order of the cards in the deck.

        Provides audio/visual feedback for accessibility.
        """
        random.shuffle(self.cards)
        print("Deck has been shuffled.")

    def deal(self) -> Optional[Card]:
        """
        Removes and returns a single card from the top of the deck.

        Returns:
            Card object if deck has cards, None if deck is empty
        """
        if not self.cards:
            return None  # Deck is empty
        return self.cards.pop()

    def cards_remaining(self) -> int:
        """Returns the number of cards remaining in the deck."""
        return len(self.cards)

    def __len__(self) -> int:
        """Returns the number of cards in the deck."""
        return len(self.cards)

    def __str__(self) -> str:
        """Returns a string representation of the deck."""
        return f"Deck with {len(self.cards)} cards remaining"
