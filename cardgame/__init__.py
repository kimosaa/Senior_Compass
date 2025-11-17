"""
Senior Compass Card Game Module

A simple, senior-friendly card game implementation designed for the Senior Compass app.
Features large, readable output and simple game mechanics.
"""

from .card import Card
from .deck import Deck
from .player import Player
from .game import Game

__version__ = "1.0.0"
__all__ = ["Card", "Deck", "Player", "Game"]
