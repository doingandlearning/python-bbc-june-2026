user_input = input("What channel do you want to watch? ").lower().strip()
# bbc 1  bbc one
if user_input == "bbc1" or user_input == "bbc one" or user_input == "bbc 1":
  print("BBC One: Where the nation gathers to watch people bake, dance or betray each other.")
elif user_input == "bbc2" or user_input == "bbc two" or user_input == "bbc 2":
  print("BBC Two: for when you want to feel slightly more intellectual about your evening.")
elif user_input == "cbeebies" or user_input == "bbc1":
  print("Time for the kids to watch some TV.")
elif user_input.startswith("bbc"):
  print("Still in the family. The BBC has more channels than you'd think.")
else:
  print("Never heard of it. Are you sure you didn't make that up?")