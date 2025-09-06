import pandas as pd

def load_and_process_data():
    # Load movies dataset (update the path if needed)
    movies = pd.read_csv("movies.csv")

    # Extract necessary columns
    movies = movies[['movieId', 'title', 'genres']]
    
    # Replace '|' with space for better processing
    movies['processed_genres'] = movies['genres'].str.replace('|', ' ', regex=True)

    # Save processed data
    movies.to_csv("processed_movies.csv", index=False)
    print("✅ Processed movies saved as 'processed_movies.csv'")

if __name__ == "__main__":
    load_and_process_data()
