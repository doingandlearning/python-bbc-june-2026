def add(a,b):
  print("i'm about to add up")
  return a + b

add_lambda = lambda a,b: a + b

people = [
    {"name": "Alice",   "age": 34, "score": 82},
    {"name": "Bob",     "age": 28, "score": 91},
    {"name": "Charlie", "age": 41, "score": 88},
    {"name": "Diana",   "age": 60, "score": 88},
    {"name": "Eve",     "age": 22, "score": 95},
]

def get_age(person):
  return person.get("age")

def get_score(person):
  return person.get("score")

people.sort(key=get_score)
people.sort(key=lambda p: p.get("score", 0))

# loop over people, apply your function to each person, sort the values
print(sorted(people, key=lambda x: (x.get("score", 0), x.get("age", 0))))

names = []

for person in people:
  names.append(person.get("name"))

print(names)

names = list(map(lambda p: p.get("name"), people))
print(names)