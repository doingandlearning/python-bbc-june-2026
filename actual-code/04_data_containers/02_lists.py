empty_list = []  # list()
print(empty_list)
print(type(empty_list))

beatles = ["John", "Paul", "George", "Ringo"]

# CRUD 
# Create
beatles.append("Kirsty")  # adds a single item
print(beatles)

beatles.extend(("Kwannie", "Elvin", "Becky", "Becky"))
print(beatles)

beatles.insert(1, "Ben")  # avoid this one if you can!
print(beatles)


# Read
print(beatles[0])
print(beatles[4:])

member = beatles.pop(0)
print(member)
print(beatles)

# Update
beatles[0] = "John"
print(beatles)


# Delete
del beatles[:4]
print(beatles)

for member in beatles:
  print(f"{member} is a surviving member of our beatles tribute band.")

print("Becky" in beatles)

while "Becky" in beatles:
  beatles.remove("Becky")

print(beatles)