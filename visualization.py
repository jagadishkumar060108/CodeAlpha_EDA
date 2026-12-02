
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("cleaned_movies.csv")

df.columns = df.columns.str.strip()

# Set chart style
sns.set_theme(style="whitegrid")

# 1. Top 10 highest-rated movies
top_rated = df.sort_values(
    by="Rating", ascending=False
).head(10)

plt.figure(figsize=(12, 6))
sns.barplot(data=top_rated, x="Rating", y="Title")
plt.title("Top 10 Highest Rated Movies")
plt.xlabel("Rating")
plt.ylabel("Movie")
plt.tight_layout()
plt.savefig("top_rated_movies.png")
plt.show()


# 2. Top 10 most popular movies
popular = df.sort_values(
    by="Popularity", ascending=False
).head(10)

plt.figure(figsize=(12, 6))
sns.barplot(data=popular, x="Popularity", y="Title")
plt.title("Top 10 Most Popular Movies")
plt.xlabel("Popularity")
plt.ylabel("Movie")
plt.tight_layout()
plt.savefig("popular_movies.png")
plt.show()


# 3. Most common genres
genres = df["Genre"].dropna().str.split(", ").explode()
top_genres = genres.value_counts().head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x=top_genres.values, y=top_genres.index)
plt.title("Top 10 Most Common Movie Genres")
plt.xlabel("Number of Movies")
plt.ylabel("Genre")
plt.tight_layout()
plt.savefig("movie_genres.png")
plt.show()


# 4. Movie language distribution
languages = df["Language"].value_counts().head(10)

plt.figure(figsize=(10, 6))
sns.barplot(x=languages.values, y=languages.index)
plt.title("Top 10 Movie Languages")
plt.xlabel("Number of Movies")
plt.ylabel("Language")
plt.tight_layout()
plt.savefig("movie_languages.png")
plt.show()


# 5. Movies released each year
df["Release Date"] = pd.to_datetime(
    df["Release Date"], errors="coerce"
)

df["Release Year"] = df["Release Date"].dt.year

year_counts = df["Release Year"].value_counts().sort_index()

plt.figure(figsize=(12, 6))
sns.lineplot(x=year_counts.index, y=year_counts.values, marker="o")
plt.title("Movies Released Each Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Movies")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("movies_by_year.png")
plt.show()

print("ALL CHARTS CREATED SUCCESSFULLY!")
