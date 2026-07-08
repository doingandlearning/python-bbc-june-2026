import pandas as pd

class MovieDataError(Exception):
  pass


def load_movies(path="movies.csv"):
  """
  Loads the movies CSV into a DataFrame.
  Raises MovieDataError if the file is missing or empty.
  """
  try:
    movies_df = pd.read_csv(path)
  except FileNotFoundError as e:
    raise MovieDataError(f"Couldn't find a movies file at {path}") from e

  if movies_df.empty:
    raise MovieDataError(f"{path} loaded but contained no rows.")

  return movies_df



# DataFrame (spreadsheet) -> Series (columns)
df = load_movies()

# Get to know the data
print(df.head())
print(df.tail())
print(df.sample(5))
print(df.info())
print(df.describe())

# looped over all of column - applied the transformation and created the new data
df["years_since_release"] = 2026 - df["Year"]  # vectorising the data


df["Genre"] = df["Genre"].str.strip().str.title()
# pandas -> masking
df[df["years_since_release"] > 10].to_csv("older_movies.csv", index=False)

def label_era(years_since_release):
  if years_since_release >= 25:
    return "Classic"
  if years_since_release >= 10:
    return "Modern Classic"
  return "Recent"

df["era"] = df["years_since_release"].apply(label_era)
print(df.tail())

class MovieCatalog:
  def __init__(self, movies_df):
    self.df = movies_df

  def __str__(self):
    return f"MovieCatalog with {len(self.df)} movies across {self.df['Genre'].nunique()} genres."

  def __len__(self):
    return len(self.df)

  def recent(self, years=10):
    return self.df[self.df["years_since_release"] < years]

  def by_genre(self, genre):
    return self.df[self.df["Genre"] == genre]

  def summary(self):
    """
    Returns a plain dict so it's easy to log, print, or dump to JSON.
    """
    return {
      "total_movies": len(self.df),
      "genres": self.df["Genre"].value_counts().to_dict(),
      "oldest": self.df.loc[self.df["Year"].idxmin(), "Title"],
      "newest": self.df.loc[self.df["Year"].idxmax(), "Title"],
    }


catalog = MovieCatalog(df)
print(catalog)  # uses __str__
print(len(catalog))  # uses __len__
print(catalog.recent(5))
print(catalog.by_genre("Sci-Fi"))

