empty_dictionary = {}  # dict()
print(empty_dictionary)
print(type(empty_dictionary))

user = ["Kirsty", "Preston", "3 years", "Sport team data"]
user_name = user[0]
user_location = user[1]
user_team = user[2]
user_experience = user[3]

user_one = {
  "name": {"first_name": "Kirsty", "last_name": "Jones"},
  "location": "Preston",
  "team": "Sport team data",
  "experience": "3 years",
  "previous_roles": ["Juggler", "Professional footballer"],
  2: "",
  (0,1): ""
}
user_two = {
  "name": "Dan",
  "location": "Birmingham",
  "team": "BBC Verify",
  "experience": "R for data viz"
}

users = [user_one, user_two]

## Create
user_one["main_programming_language"] = "JavaScript"  # Objects in JS
print(user_one)

## Read
print(user_one.get("previous_roles", [])[0])
print(user_two.get("previous_roles", ["Unknown"])[0])

## Update
user_one["main_programming_language"] = "Python"
user_one.update({"location": "Buttermere"})
print(user_one)

## Delete
del user_one["previous_roles"]
print(user_one)


print("name" in user_one)
print("Kirsty" in user_one)

print(user_one.keys())
print(user_one.values())
print(user_one.items())

for key in user_one.keys():
  print(f"The {key} has a value of {user_one.get(key)}")

for value in user_one.values():
  print(f"{value} is a value.")

for data in user_one.items():
  print(f"The {data[0]} has a value of {data[1]}.")

for key, value in user_one.items():
  print(f"The {key} has a value of {value}.")



print(user_one.get("name", {}).get("first_name"))