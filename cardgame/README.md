# Senior Compass Card Game Module

A simple, accessible card game implementation designed specifically for senior users as part of the Senior Compass app ecosystem.

## Overview

This module provides the foundation for various card games with an emphasis on:
- **Large, readable output** using full suit names
- **Simple, intuitive interface** with numbered card lists
- **Modular, extensible design** for future game types
- **Senior-friendly accessibility** features

## Installation

```python
# Import the module
from cardgame import Card, Deck, Player, Game
```

## Quick Start

```python
from cardgame import Game

# Create a new game
game = Game(player_name="Evelyn")

# The game automatically:
# - Creates a standard 52-card deck
# - Shuffles the deck
# - Deals 7 cards to the player

# Display the player's hand
game.player.show_hand()

# Player draws another card
game.player.draw(game.deck)

# Check game status
print(game.get_deck_status())
print(game.get_player_status())
```

## Module Structure

```
cardgame/
├── __init__.py       # Package initialization and exports
├── card.py           # Card class definition
├── deck.py           # Deck class with shuffling/dealing
├── player.py         # Player class with hand management
├── game.py           # Game orchestration class
└── README.md         # This file
```

## Classes

### Card

Represents a single playing card.

```python
from cardgame import Card

# Create a card
card = Card("Hearts", "Ace")
print(card)  # Output: "Ace of Hearts"

# Compare cards
card1 = Card("Hearts", "Ace")
card2 = Card("Hearts", "Ace")
print(card1 == card2)  # True
```

**Methods:**
- `__str__()` - Returns readable format: "Rank of Suit"
- `__eq__(other)` - Compare two cards for equality

### Deck

Represents a standard 52-card deck.

```python
from cardgame import Deck

# Create and shuffle a deck
deck = Deck()
print(len(deck))  # 52
deck.shuffle()

# Deal cards
card = deck.deal()
print(deck.cards_remaining())  # 51
```

**Methods:**
- `shuffle()` - Randomize card order
- `deal()` - Remove and return top card (returns None if empty)
- `cards_remaining()` - Get count of remaining cards

### Player

Represents a player with a hand of cards.

```python
from cardgame import Player, Deck

# Create a player
player = Player("Evelyn")

# Draw cards from a deck
deck = Deck()
player.draw(deck)
player.draw(deck)

# Display the hand
player.show_hand()

# Play a card
card = player.play_card(0)  # Play first card
print(f"Played: {card}")

# Check hand status
print(player.has_cards())  # True/False
print(player.get_hand_size())  # Number of cards
```

**Methods:**
- `draw(deck)` - Draw a card from deck to hand
- `show_hand()` - Display all cards in readable format
- `play_card(index)` - Remove and return card at index
- `has_cards()` - Check if player has any cards
- `get_hand_size()` - Get number of cards in hand

### Game

Orchestrates game setup and gameplay.

```python
from cardgame import Game

# Create a game (automatically sets up)
game = Game(player_name="Evelyn")

# Game status
print(game.get_deck_status())    # "Deck has 45 cards remaining"
print(game.get_player_status())  # "Evelyn has 7 cards in hand"

# Reset the game
game.reset_game()
```

**Methods:**
- `setup_game()` - Initialize deck and deal cards
- `get_deck_status()` - Get deck status string
- `get_player_status()` - Get player status string
- `reset_game()` - Reset to initial state
- `start_loop_placeholder()` - Placeholder for game logic

## Example Output

```
[Senior Compass Card Game Setup]
Deck has been shuffled.
Dealing 7 cards to Evelyn...

--- Evelyn's Hand ---
1. 9 of Diamonds
2. 9 of Hearts
3. 2 of Diamonds
4. 7 of Hearts
5. Queen of Clubs
6. 5 of Hearts
7. 10 of Hearts
--------------------
```

## Running the Demo

A demonstration script is provided in the root directory:

```bash
python cardgame_demo.py
```

This will run through:
- Basic game setup
- Card drawing and playing
- Individual component demonstrations
- Full gameplay examples

## Design Principles

### 1. Readability
- Full suit names: "Hearts", "Diamonds", "Clubs", "Spades"
- Full rank names: "Ace", "Jack", "Queen", "King"
- Clear, numbered card lists

### 2. Simplicity
- Single-responsibility classes
- Clear method names
- Minimal cognitive load

### 3. Accessibility
- Large text output
- High contrast (when integrated with UI)
- Simple, linear interactions
- Audio feedback hooks (for future integration)

### 4. Extensibility
- Modular design allows easy addition of new game types
- Base classes can be extended
- Clear separation of concerns

## Future Enhancements

### Planned Features
- [ ] Solitaire (Klondike) game implementation
- [ ] Memory matching game
- [ ] Simple Poker variants
- [ ] Score tracking and statistics
- [ ] Achievement system
- [ ] Difficulty levels

### Accessibility Enhancements
- [ ] Voice command integration
- [ ] Audio card announcements
- [ ] Touch gesture support
- [ ] Customizable themes (high contrast, large print)

### Social Features
- [ ] Multiplayer support
- [ ] Remote play with family members
- [ ] Score sharing
- [ ] Daily challenges

## Testing

To test the module:

```python
# Run the demo script
python cardgame_demo.py

# Or import and test manually
from cardgame import Game

game = Game("TestPlayer")
assert game.player.get_hand_size() == 7
assert game.deck.cards_remaining() == 45
print("All tests passed!")
```

## Requirements

- Python 3.7+
- No external dependencies (uses only Python standard library)

## Integration with Senior Compass App

This module integrates with the main Senior Compass application through:
- The "Games & Activities" section
- Large button UI for game selection
- High-contrast visual themes
- Audio feedback for actions
- Progress tracking and statistics

## Contributing

When extending this module:
1. Maintain senior-friendly design principles
2. Use clear, readable output formats
3. Add comprehensive docstrings
4. Test with actual senior users when possible
5. Consider accessibility in all features

## License

This module is part of the Senior Compass project. See the main project LICENSE file for details.

## Support

For issues or questions:
- See the main Senior Compass documentation
- Review the PRD_SENIOR_COMPASS.md file
- Check the demo script for usage examples

---

**Module Version**: 1.0.0
**Last Updated**: November 10, 2025
**Compatibility**: Python 3.7+
