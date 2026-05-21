# Oriented-Object-Programming-OOP-
understanding object oriented programming 

1. Inheritance

What it is
Inheritance allows a class (child) to reuse and extend another class (parent).

Where it is used

```python
class Stark(Character)
class Baratheon(Character)
class Lannister(Character)
class King(Baratheon, Lannister)

this is to be able to prevent code reuse u just inherit from the parent classs

Polymorphism
What it is

Polymorphism means the same method name behaves differently depending on the class.

Example
die()
__str__() 
__repr__()
Where it appears
Each class can redefine the same method differently
Example: different families can behave differently even with same method names


Decorators
What they are

Decorators modify or extend the behavior of functions or methods.

Where used
@abstractmethod :forces implementation in child class
@staticmethod
@classmethod
Purpose
@staticmethod: function inside a class without self or cls, in other words it removes self or cls
@classmethod: function that works on the class itself (cls) in otherwords it replaces self with cls
Key idea

Decorators wrap functions and change how they behave without modifying their internal code. 


Operator Overloading
What it is

Operator overloading allows custom behavior for Python operators (+ - * /) in user-defined classes.

Example (ex03)
v1 + 5  → __add__
v1 * 5  → __mul__
v1 - 5  → __sub__
v1 / 5  → __truediv__
Concept
Python converts operators into method calls internally
Example:
v1 + 5  →  v1.__add__(5)
