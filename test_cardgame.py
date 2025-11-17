"""
Unit tests for the Senior Compass Card Game Module

This test suite ensures all components of the card game module
function correctly and maintain accessibility standards.
"""

import unittest
from cardgame import Card, Deck, Player, Game


class TestCard(unittest.TestCase):
    """Test cases for the Card class."""

    def test_card_creation(self):
        """Test creating a card with suit and rank."""
        card = Card("Hearts", "Ace")
        self.assertEqual(card.suit, "Hearts")
        self.assertEqual(card.rank, "Ace")

    def test_card_string_representation(self):
        """Test card's readable string format."""
        card = Card("Spades", "King")
        self.assertEqual(str(card), "King of Spades")

    def test_card_equality(self):
        """Test comparing two cards."""
        card1 = Card("Hearts", "Ace")
        card2 = Card("Hearts", "Ace")
        card3 = Card("Diamonds", "Ace")

        self.assertEqual(card1, card2)
        self.assertNotEqual(card1, card3)

    def test_card_repr(self):
        """Test card's developer representation."""
        card = Card("Clubs", "Queen")
        self.assertEqual(repr(card), "Card('Clubs', 'Queen')")


class TestDeck(unittest.TestCase):
    """Test cases for the Deck class."""

    def test_deck_creation(self):
        """Test creating a full 52-card deck."""
        deck = Deck()
        self.assertEqual(len(deck.cards), 52)

    def test_deck_contains_all_cards(self):
        """Test that deck contains all suits and ranks."""
        deck = Deck()
        suits = set()
        ranks = set()

        for card in deck.cards:
            suits.add(card.suit)
            ranks.add(card.rank)

        expected_suits = {'Hearts', 'Diamonds', 'Clubs', 'Spades'}
        expected_ranks = {'Ace', '2', '3', '4', '5', '6', '7', '8', '9', '10',
                         'Jack', 'Queen', 'King'}

        self.assertEqual(suits, expected_suits)
        self.assertEqual(ranks, expected_ranks)

    def test_deck_shuffle(self):
        """Test that shuffle randomizes the deck."""
        deck1 = Deck()
        deck2 = Deck()

        # Store original order
        original_order = [str(card) for card in deck1.cards]

        # Shuffle deck1
        deck1.shuffle()

        # Get shuffled order
        shuffled_order = [str(card) for card in deck1.cards]

        # Shuffled order should (very likely) be different from original
        # Note: There's a tiny chance they could be the same, but extremely unlikely
        self.assertNotEqual(original_order, shuffled_order)

    def test_deck_deal(self):
        """Test dealing cards from deck."""
        deck = Deck()
        initial_count = len(deck.cards)

        card = deck.deal()

        self.assertIsNotNone(card)
        self.assertIsInstance(card, Card)
        self.assertEqual(len(deck.cards), initial_count - 1)

    def test_deck_deal_empty(self):
        """Test dealing from an empty deck."""
        deck = Deck()

        # Deal all cards
        for _ in range(52):
            deck.deal()

        # Try to deal from empty deck
        card = deck.deal()
        self.assertIsNone(card)

    def test_deck_cards_remaining(self):
        """Test getting count of remaining cards."""
        deck = Deck()

        self.assertEqual(deck.cards_remaining(), 52)

        deck.deal()
        self.assertEqual(deck.cards_remaining(), 51)

    def test_deck_length(self):
        """Test len() function on deck."""
        deck = Deck()
        self.assertEqual(len(deck), 52)

        deck.deal()
        self.assertEqual(len(deck), 51)


class TestPlayer(unittest.TestCase):
    """Test cases for the Player class."""

    def test_player_creation(self):
        """Test creating a player."""
        player = Player("Evelyn")
        self.assertEqual(player.name, "Evelyn")
        self.assertEqual(len(player.hand), 0)

    def test_player_default_name(self):
        """Test player with default name."""
        player = Player()
        self.assertEqual(player.name, "Player")

    def test_player_draw(self):
        """Test player drawing a card."""
        player = Player("David")
        deck = Deck()

        result = player.draw(deck)

        self.assertTrue(result)
        self.assertEqual(len(player.hand), 1)
        self.assertEqual(len(deck.cards), 51)

    def test_player_draw_empty_deck(self):
        """Test drawing from an empty deck."""
        player = Player("Evelyn")
        deck = Deck()

        # Empty the deck
        for _ in range(52):
            deck.deal()

        result = player.draw(deck)

        self.assertFalse(result)
        self.assertEqual(len(player.hand), 0)

    def test_player_get_hand_size(self):
        """Test getting hand size."""
        player = Player("Evelyn")
        deck = Deck()

        self.assertEqual(player.get_hand_size(), 0)

        player.draw(deck)
        player.draw(deck)

        self.assertEqual(player.get_hand_size(), 2)

    def test_player_play_card(self):
        """Test playing a card from hand."""
        player = Player("Evelyn")
        deck = Deck()

        player.draw(deck)
        player.draw(deck)

        card = player.play_card(0)

        self.assertIsInstance(card, Card)
        self.assertEqual(len(player.hand), 1)

    def test_player_play_card_invalid_index(self):
        """Test playing card with invalid index."""
        player = Player("Evelyn")
        deck = Deck()

        player.draw(deck)

        with self.assertRaises(IndexError):
            player.play_card(5)

    def test_player_has_cards(self):
        """Test checking if player has cards."""
        player = Player("Evelyn")
        deck = Deck()

        self.assertFalse(player.has_cards())

        player.draw(deck)

        self.assertTrue(player.has_cards())

    def test_player_string_representation(self):
        """Test player's string representation."""
        player = Player("Evelyn")
        deck = Deck()

        player.draw(deck)
        player.draw(deck)

        self.assertEqual(str(player), "Evelyn with 2 cards")


class TestGame(unittest.TestCase):
    """Test cases for the Game class."""

    def test_game_creation(self):
        """Test creating a new game."""
        game = Game("Evelyn")

        self.assertIsNotNone(game.deck)
        self.assertIsNotNone(game.player)
        self.assertEqual(game.player.name, "Evelyn")

    def test_game_default_player_name(self):
        """Test game with default player name."""
        game = Game()
        self.assertEqual(game.player.name, "Evelyn")

    def test_game_initial_setup(self):
        """Test that game setup deals 7 cards."""
        game = Game("David")

        self.assertEqual(game.player.get_hand_size(), 7)
        self.assertEqual(game.deck.cards_remaining(), 45)

    def test_game_get_deck_status(self):
        """Test getting deck status string."""
        game = Game("Evelyn")
        status = game.get_deck_status()

        self.assertIn("45", status)
        self.assertIn("cards remaining", status.lower())

    def test_game_get_player_status(self):
        """Test getting player status string."""
        game = Game("Evelyn")
        status = game.get_player_status()

        self.assertIn("Evelyn", status)
        self.assertIn("7", status)

    def test_game_reset(self):
        """Test resetting the game."""
        game = Game("Evelyn")

        # Draw some cards
        game.player.draw(game.deck)
        game.player.draw(game.deck)

        # Reset
        game.reset_game()

        # Should be back to initial state
        self.assertEqual(game.player.get_hand_size(), 7)
        self.assertEqual(game.deck.cards_remaining(), 45)

    def test_game_string_representation(self):
        """Test game's string representation."""
        game = Game("Evelyn")
        game_str = str(game)

        self.assertIn("Evelyn", game_str)
        self.assertIn("7", game_str)
        self.assertIn("45", game_str)


class TestIntegration(unittest.TestCase):
    """Integration tests for complete game scenarios."""

    def test_complete_game_flow(self):
        """Test a complete game flow."""
        # Create game
        game = Game("Evelyn")

        # Verify initial state
        self.assertEqual(game.player.get_hand_size(), 7)

        # Player draws a card
        game.player.draw(game.deck)
        self.assertEqual(game.player.get_hand_size(), 8)

        # Player plays a card
        card = game.player.play_card(0)
        self.assertIsInstance(card, Card)
        self.assertEqual(game.player.get_hand_size(), 7)

        # Check remaining deck
        self.assertEqual(game.deck.cards_remaining(), 44)

    def test_multiple_players_scenario(self):
        """Test scenario with multiple players."""
        deck = Deck()
        deck.shuffle()

        player1 = Player("Evelyn")
        player2 = Player("David")

        # Deal 5 cards to each player
        for _ in range(5):
            player1.draw(deck)
            player2.draw(deck)

        self.assertEqual(player1.get_hand_size(), 5)
        self.assertEqual(player2.get_hand_size(), 5)
        self.assertEqual(deck.cards_remaining(), 42)

    def test_empty_deck_scenario(self):
        """Test handling of empty deck scenario."""
        deck = Deck()
        player = Player("Evelyn")

        # Draw all cards
        cards_drawn = 0
        while player.draw(deck):
            cards_drawn += 1

        self.assertEqual(cards_drawn, 52)
        self.assertEqual(player.get_hand_size(), 52)
        self.assertEqual(deck.cards_remaining(), 0)

        # Try to draw from empty deck
        result = player.draw(deck)
        self.assertFalse(result)


def run_tests():
    """Run all tests with detailed output."""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    # Add all test classes
    suite.addTests(loader.loadTestsFromTestCase(TestCard))
    suite.addTests(loader.loadTestsFromTestCase(TestDeck))
    suite.addTests(loader.loadTestsFromTestCase(TestPlayer))
    suite.addTests(loader.loadTestsFromTestCase(TestGame))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegration))

    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)

    # Print summary
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    print(f"Tests run: {result.testsRun}")
    print(f"Successes: {result.testsRun - len(result.failures) - len(result.errors)}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print("=" * 70)

    return result.wasSuccessful()


if __name__ == "__main__":
    success = run_tests()
    exit(0 if success else 1)
