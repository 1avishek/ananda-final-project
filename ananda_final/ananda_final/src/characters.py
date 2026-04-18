# src/characters.py
"""
Character-related functionality for testing.
"""

class CharCreator:
    """
    A class for creating and managing a list of characters.
    """
    
    def __init__(self):
        """Initialize with empty character list."""
        self.characters = []
    
    def add_char(self, char):
        """Add a character to the list."""
        self.characters.append(char)
    
    def remove_char(self):
        """Remove the last character from the list."""
        if self.characters:
            self.characters.pop()