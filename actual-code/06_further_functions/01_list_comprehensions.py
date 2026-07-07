locations = ["London", "Glasgow", "Salford", "Newcastle", "Belfast"]

upper_cased_locations = []

for location in locations:
  if "a" in location:
    upper_cased_locations.append(location.upper())

print(upper_cased_locations)

list_comp_upper_cased_locations = [l.upper() for l in locations if "a" in l]
print(list_comp_upper_cased_locations)