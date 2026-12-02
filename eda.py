
import pandas as pd

df = pd.read_csv("movies.csv")

# Remove duplicate rows
df = df.drop_duplicates()

# Clean missing values where columns exist
if "overview" in df.columns:
    df["overview"] = df["overview"].fillna("No overview available")

if "genres" in df.columns:
    df["genres"] = df["genres"].fillna("Unknown")

if "vote_average" in df.columns:
    df["vote_average"] = df["vote_average"].fillna(0)

# Convert release date if available
if "release_date" in df.columns:
    df["release_date"] = pd.to_datetime(
        df["release_date"], errors="coerce"
    )
    df["release_year"] = df["release_date"].dt.year

# Save cleaned dataset
df.to_csv("cleaned_movies.csv", index=False)

print("DATA CLEANING COMPLETED!")
print("Dataset shape:", df.shape)
print("\nMissing values:")
print(df.isnull().sum())
print("\nSaved as cleaned_movies.csv")
