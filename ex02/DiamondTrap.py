from S1E7 import Baratheon, Lannister


class King(Baratheon, Lannister):
    """class representing the king...
    class king INHERITING FROM Baratheon, Lannister"""
    
    def __init__(self, first_name, is_alive=True):
        """Initializing the king using Baratheon default"""
        super().__init__(first_name, is_alive)
        
    def set_eyes(self, eyes):
            """set eye color"""
            self.eyes = eyes

    def set_hairs(self, hairs):
            """set hair color"""
            self.hairs = hairs
    
    def get_eyes(self):
            """return color of the eye"""
            return self.eyes

    def get_hairs(self):
            """get hair color"""
            return self.hairs
