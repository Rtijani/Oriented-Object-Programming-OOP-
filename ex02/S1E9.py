from abc import ABC, abstractmethod


class Character(ABC):
    """Abstract class representing a character."""

    @abstractmethod
    def __init__(self, first_name, is_alive=True):
        """Initialize the character(constructor)."""
        self.first_name = first_name
        self.is_alive = is_alive

    def die(self):
        """Set character state to dead.(method)"""
        self.is_alive = False


class Stark(Character):
    """Class representing the Stark family."""

    def __init__(self, first_name, is_alive=True):
        """Initialize a Stark character."""
        super().__init__(first_name, is_alive)