import requests
import pandas as pd
import os
import time

from dotenv import load_dotenv

# Step 1: Load API token
load_dotenv()

TOKEN = os.getenv("TMDB_TOKEN")

if not TOKEN:
    raise ValueError("TMDB token not found in .env file")

# Step 2: API URL
BASE_URL = "https://api.themoviedb.org/3"

# Step 3: Authentication headers
headers = {
    "Authorization": f"Bearer {TOKEN}",
    "accept": "application/json"
}

# Step 4: Get movie genres
genre_url = f"{BASE_URL}/genre/movie/list"

genre_response = requests.get(
    genre_url,
    headers=headers,
    params={"language": "en"},
    timeout=30
)

genre_response.raise_for_status()

genre_data = genre_response.json()

# Create genre ID to name dictionary
genres = {}

for genre in genre_data["genres"]:
    genres[genre["id"]] = genre["name"]

# Step 5: Create empty movie list
movies = []

# Step 6: Visit 5 pages
for page in range(1, 6):

    url = f"{BASE_URL}/movie/popular"

    params = {
        "language": "en-US",
        "page": page
    }

    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=30
    )

    response.raise_for_status()

    data = response.json()

    all_movies = data["results"]

    # Step 7: Extract movie information
    for movie in all_movies:

        movie_id = movie.get("id")

        title = movie.get("title")

        release_date = movie.get("release_date")

        rating = movie.get("vote_average")

        language = movie.get("original_language")

        popularity = movie.get("popularity")

        overview = movie.get("overview")

        vote_count = movie.get("vote_count")

        # Convert genre IDs into genre names
        genre_names = [
            genres.get(gid, "Unknown")
            for gid in movie.get("genre_ids", [])
        ]

        genre = ", ".join(genre_names)

        # Store movie information
        movies.append({

            "Movie ID": movie_id,
            "Title": title,
            "Release Date": release_date,
            "Rating": rating,
            "Language": language,
            "Genre": genre,
            "Popularity": popularity,
            "Vote Count": vote_count,
            "Overview": overview

        })

    print("Page", page, "completed")

    # Small delay between requests
    time.sleep(0.25)

# Step 8: Convert list into DataFrame
df = pd.DataFrame(movies)

# Step 9: Save movie collection
df.to_csv("movies.csv", index=False, encoding="utf-8-sig")

# Step 10: Display final results
print("\nMovie scraping completed!")

print("Total movies collected:", len(movies))

print("\nFirst 5 movies:")

print(df.head())

print("\nData saved successfully in movies.csv")
