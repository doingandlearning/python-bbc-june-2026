# file = open("test.log", mode="r")
# file.close()

# Context handler - to open a resource and make Python close it when you're done.
with open("test.log", mode="w") as file:
  file.write("Hello\n")
  file.write("It's so hot!\n")
  file.write("But Python is great.\n")







