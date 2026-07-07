empty_set = set()  # {}

locations = ["London", "London", "Birmingham", "Preston", "Belfast", "Salford", "Salford"]
print(locations)
locations_set = list(set(locations))  # the most practical use case of sets.
print(locations_set)

unique_locations = []

for place in locations:
  if not place in unique_locations:
    unique_locations.append(place)

print(unique_locations)


# {}
# Removes duplicates
# Order is not guaranted