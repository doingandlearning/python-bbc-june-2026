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
    "Classic Doctor Who episodes to be released in colour"
]

class Headline:
  def __init__(self, text, source):
    self.text = text
    self.source = source

  def __str__(self):
    return f"{self.text} ({self.source})"
  
  def __repr__(self):
    return f"Headline(text={self.text}, source={self.source})"

  def word_count(self):
    return len(self.text.split())

headlines_with_class = []

for headline in headlines:
  h = Headline(headline, "BBC")
  headlines_with_class.append(h)

print(headlines_with_class)

total_words = 0

for headline in headlines_with_class:
  total_words += headline.word_count()

print(total_words)


# __str__  <- print()

# __repr__  []  <- print()