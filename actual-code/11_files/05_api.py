import requests
import json
import csv
# request -> response [status_code, data]

# url, method [GET, POST, PATCH, PUT, DELETE]
# https://pokeapi.co/api/v2/pokemon/pikachu
response = requests.get("https://pokeapi.co/api/v2/pokemon")
data = response.json()

with open("pokemon.json", "w") as file:
  file.write(json.dumps(data, indent=2))

with open("pokemon.csv", "w") as file:
  writer = csv.writer(file)
  pokemon = data["results"]

  for p in pokemon:
    writer.writerow([p["name"], p["url"]])
