
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("cleaned_movies.csv")

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Convert numerical columns
df["Rating"] = pd.to_numeric(df["Rating"], errors="coerce")
df["Popularity"] = pd.to_numeric(df["Popularity"], errors="coerce")

# 1. Top 10 highest-rated movies
print("\nTOP 10 HIGHEST RATED MOVIES")

top_rated = df.sort_values(
    by="Rating", ascending=False
).head(10)

print(top_rated[["Title", "Rating"]].to_string(index=False))


# 2. Top 10 most popular movies
print("\nTOP 10 MOST POPULAR MOVIES")

popular = df.sort_values(
    by="Popularity", ascending=False
).head(10)

print(popular[["Title", "Popularity"]].to_string(index=False))


# 3. Average movie rating
print("\nAVERAGE MOVIE RATING")

print(round(df["Rating"].mean(), 2))


# 4. Top 10 movie languages
print("\nTOP 10 MOVIE LANGUAGES")

print(df["Language"].value_counts().head(10))


# 5. Most common genres
print("\nTOP 10 MOVIE GENRES")

genres = df["Genre"].dropna().str.split(", ").explode()

print(genres.value_counts().head(10))


# 6. Movies released each year
print("\nMOVIES RELEASED EACH YEAR")

df["Release Date"] = pd.to_datetime(
    df["Release Date"], errors="coerce"
)

df["Release Year"] = df["Release Date"].dt.year

print(df["Release Year"].value_counts().sort_index())


print("\nMOVIE ANALYSIS COMPLETED!")
