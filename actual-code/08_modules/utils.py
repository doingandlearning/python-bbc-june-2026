"""
This is a utility module.
"""

def insecure_printer(message):
  print("I'm about to print")
  print(message)
  print("Did I do okay? (insecurely)")

class Shape:
  def __init__(self, name, type):
    self.name = name
    self.type = type

  def __str__(self):
    return f"{self.name} is a {self.type}"

triangle = Shape("Triangle", "Polygon")

if __name__ == "__main__":
  print(f"This message is from utils.py - my name {__name__}")