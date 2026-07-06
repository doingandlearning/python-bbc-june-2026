# find a user in a list 

target = int(input("What user number do you want to search for? "))

# 0, 1, 2, 3, 4, ... 19  # iterable
for number_to_check in range(20):
  if number_to_check == target:
    print(f"Found it! It was {number_to_check}")
    break
  else:
    print(f"It wasn't {number_to_check}, still looking!")

for character in "This is a string":
  print(character)

