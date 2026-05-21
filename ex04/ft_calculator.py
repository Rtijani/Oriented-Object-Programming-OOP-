class calculator:
    """calculator for vector operations without instantiation"""
   
    @staticmethod
    def dotproduct(V1: list[float], V2: list[float]) -> None:
       """compute dot product of two vectors"""
       result = sum(x * y for x, y in zip(V1, V2))
       print(f"dot product is: {result}")

    @staticmethod
    def add_vec(V1: list[float], V2: list[float]) -> None:
       """add two vectors"""
       result = [x + y for x, y in zip(V1, V2)]
       print(f"add vector is: {result}")

    @staticmethod
    def sous_vec(V1: list[float], V2: list[float]) -> None:
       """subtract two vectors"""
       result = [x - y for x, y in zip(V1, V2)]
       print(f"sous vector is : {result}")