class calculator:
    """note vector is a list of numbers or 
    many numbers, the scalar chosen for this projct is 
    the number 5"""


    def __init__(self, vector):
       """initialize with a vector(list of floats)"""
       self.vector = vector


    def __add__(self, object) -> None:
       """add scalar to vector element"""
       result = [x + object for x in self.vector]
       print(result)


    def __mul__(self, object) -> None:
       """multiply vectors by scalar"""
       result = [x * object for x in self.vector]
       print(result)


    def __sub__(self, object) -> None:
       """subtract scalar from vector element"""
       result = [x - object for x in self.vector]
       print (result)


    def __truediv__(self, object) -> None:
       """divide vector element by the scalar"""
       if object == 0:
           print("Error: no division by 0")
           return
       result = [x / object for x in self.vector]
       print (result)