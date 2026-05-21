from abc import ABC, abstractmethod

#adds abstract behavior.
class Character(ABC):
    """Abstract class representing a character abstract class
    which is the blue print it can not instatiate itself."""

    @abstractmethod
    def __init__(self, first_name, is_alive=True):
        """Initialize the character."""
        self.first_name = first_name
        self.is_alive = is_alive

    def die(self):
        """Set character state to dead."""
        self.is_alive = False


class Stark(Character):
    """Class representing the Stark family
    inheriting from class character."""

    def __init__(self, first_name, is_alive=True):
        """Initialize a Stark character."""
        super().__init__(first_name, is_alive)