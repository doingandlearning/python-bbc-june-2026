import sys
print("Hello!")

for number in range(100):
  print(number)
  if number == 10:
    sys.exit()  # quits the program
    break # quits the loop

print("Goodbye!")


