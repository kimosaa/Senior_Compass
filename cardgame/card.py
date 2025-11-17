"""
Card class for the Senior Compass Card Game Module
"""


class Card:
    """
    Represents a single playing card with a suit and rank.

    Designed for clarity and simplicity, using full suit names for readability.
    """

    def __init__(self, suit: str, rank: str):
        """
        Initialize a card with a suit and rank.

        Args:
            suit: The card's suit (e.g., 'Hearts', 'Diamonds', 'Clubs', 'Spades')
            rank: The card's rank (e.g., 'Ace', '2', 'Jack', 'King')
        """
        self.suit = suit
        self.rank = rank

    def __str__(self) -> str:
        """
        Returns a human-readable description of the card.

        Returns:
            String in format: 'Ace of Spades'
        """
        return f"{self.rank} of {self.suit}"

    def __repr__(self) -> str:
        """Returns a developer-friendly representation of the card."""
        return f"Card('{self.suit}', '{self.rank}')"

    def __eq__(self, other) -> bool:
        """Check if two cards are equal (same suit and rank)."""
        if not isinstance(other, Card):
            return False
        return self.suit == other.suit and self.rank == other.rank
