from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import pandas as pd
from recommendation_system import get_similar_movies  # Import from recommendation_system.py

app = Flask(__name__, template_folder="templates")
CORS(app)  # Enable Cross-Origin Resource Sharing (CORS) for frontend interaction

# Load preprocessed movie data
movies_df = pd.read_csv("processed_movies.csv")

# ✅ Serve the frontend
@app.route('/')
def home():
    return render_template("index.html")

# ✅ API Endpoint for movie recommendations
@app.route('/recommend', methods=['POST'])
def recommend():
    data = request.json
    title = data.get('title', '')

    if not title:
        return jsonify({"error": "Movie title is required"}), 400

    recommendations = get_similar_movies(title, movies_df)

    return jsonify({
        "recommendations": recommendations if isinstance(recommendations, list) else [],
        "error": recommendations if isinstance(recommendations, str) else None
    })

if __name__ == '__main__':
    app.run(debug=True)
