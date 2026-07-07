headlines = [
    "General election: Labour and Tories clash over tax",
    "England crowned T20 world champions",
    "Summer travel chaos feared as airline strikes loom",
    "UK inflation rate falls to lowest level in three years",
    "New David Hockney exhibition opens in London",
    "Science discovers new way to tackle plastic waste",
    "Government announces new funding for NHS",
    "Stock market hits record high on tech boom",
    "Debate rages over future of Artificial Intelligence",
    "Classic Doctor Who episodes to be released in colour",
    "Trump manages to overthrow Fifa suspension"
]

total_words = 0

for headline in headlines:
  # total_words = total_words + len(headline.split())
  total_words += len(headline.split())

print(f"Total words: {total_words}") 
print(f"Average headline length: {round(total_words / len(headlines), 2)}")

matching_headlines = []
keyword = input("What do you want to search for? ")

for headline in headlines:
  if keyword.lower() in headline.lower():
    matching_headlines.append(headline)

print(f"You asked for {keyword}. Here are the matching headlines: ")

for headline in matching_headlines:
  print(f"- {headline}")