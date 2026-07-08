# pip install pytest
# pip freeze > requirements.txt
# pytest

def add(a,b):
  if not isinstance(a, (int, float)) or isinstance(a, bool):
    raise TypeError("The values must be numbers.")

  if not isinstance(b, (int, float)) or isinstance(b, bool):
    raise TypeError("The values must be numbers.")

  return a + b


if __name__ == "__main__":
  print(add(1,1))
  print(add("1", "1"))