import pandas as pd  # Import pandas for handling CSV data
import re  # Import regular expressions for text processing
from sklearn.metrics.pairwise import cosine_similarity  # Import cosine similarity for recommendation

# Load the dataset
movies_df = pd.read_csv("movies.csv")  # Read the movies.csv file into a DataFrame

# Preprocess: Remove the year from movie titles
def remove_year(title):
    """Removes the year from the movie title (e.g., 'Avatar (2009)' → 'Avatar')."""
    return re.sub(r"\s*\(\d{4}\)", "", title)  # Use regex to remove '(YYYY)' pattern from titles

# Apply the remove_year function to the 'title' column and create a new 'clean_title' column
movies_df["clean_title"] = movies_df["title"].apply(remove_year)

# Convert genres from a single string (e.g., "Action|Adventure") into a list format
movies_df["genres"] = movies_df["genres"].str.split("|")

# Explode the genre lists so that each genre has its own row
genres_exploded = movies_df.explode("genres")

# Convert genres into a one-hot encoded format (each genre becomes its own column with 1 or 0 values)
genre_dummies = pd.get_dummies(genres_exploded["genres"])

# Combine the genre encoding with the movie dataset, keeping only movieId and clean_title
movies_genre_df = pd.concat([genres_exploded[["movieId", "clean_title"]].drop_duplicates().reset_index(drop=True), genre_dummies], axis=1)

# Function to find the closest movie match based on a given title
def get_closest_movie(movie_title):
    """Finds the closest matching movie title without considering the year."""
    # Search for movies whose clean_title contains the input movie_title (case insensitive)
    matching_movies = movies_genre_df[movies_genre_df["clean_title"].str.contains(movie_title, case=False, na=False)]
    
    # If no match is found, return None
    if matching_movies.empty:
        return None
    
    # Return the first matched movie title
    return matching_movies.iloc[0]["clean_title"]

# Function to get similar movies based on genre similarity
def get_similar_movies(movie_title, top_n=10):
    """Returns the top N similar movies based on genre similarity."""
    
    # Get the closest movie match for the given title
    closest_match = get_closest_movie(movie_title)
    
    # If no match is found, return an error message
    if not closest_match:
        return f"Movie '{movie_title}' not found. Try a different name."

    # Get the index of the closest matching movie
    movie_idx = movies_genre_df[movies_genre_df["clean_title"] == closest_match].index[0]
    
    # Extract the genre vector of the matched movie
    movie_vector = movies_genre_df.iloc[movie_idx, 2:].values.reshape(1, -1)  # Reshape for cosine similarity

    # Compute cosine similarity between the selected movie and all other movies
    similarities = cosine_similarity(movie_vector, movies_genre_df.iloc[:, 2:])

    # Get indices of top N similar movies (excluding the input movie itself)
    similar_indices = similarities.argsort()[0][-top_n-1:-1][::-1]

    # Retrieve recommended movie titles
    recommendations = movies_genre_df.iloc[similar_indices]["clean_title"].values
    
    # Return formatted recommendation list
    return f"Closest match: {closest_match}\nRecommended movies:\n" + "\n".join(recommendations)

# Example function call in Jupyter Notebook (change the movie name as needed)
get_similar_movies("Toy Story", 5)  # Try different movies to test
