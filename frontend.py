import React, { useState } from "react";

const MovieRecommender = () => {
  const [movieTitle, setMovieTitle] = useState("");
  const [recommendations, setRecommendations] = useState([]);
  const [error, setError] = useState("");

  const fetchRecommendations = async () => {
    if (!movieTitle) return;
    try {
      const response = await fetch("http://127.0.0.1:5000/recommend", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title: movieTitle })
      });
      const data = await response.json();
      if (data.error) {
        setError(data.error);
        setRecommendations([]);
      } else {
        setRecommendations(data.recommendations);
        setError("");
      }
    } catch (err) {
      setError("Failed to fetch recommendations.");
      setRecommendations([]);
    }
  };

  return (
    <div className="flex flex-col items-center p-6 bg-gray-100 min-h-screen">
      <h1 className="text-2xl font-bold mb-4">Movie Recommendation System</h1>
      <input
        type="text"
        placeholder="Enter a movie title"
        value={movieTitle}
        onChange={(e) => setMovieTitle(e.target.value)}
        className="p-2 border border-gray-400 rounded w-80 mb-4"
      />
      <button
        onClick={fetchRecommendations}
        className="px-4 py-2 bg-blue-500 text-white rounded hover:bg-blue-600"
      >
        Get Recommendations
      </button>
      {error && <p className="text-red-500 mt-4">{error}</p>}
      {recommendations.length > 0 && (
        <div className="mt-6 bg-white p-4 rounded shadow-lg w-80">
          <h2 className="text-lg font-semibold">Recommended Movies:</h2>
          <ul className="mt-2">
            {recommendations.map((movie, index) => (
              <li key={index} className="py-1 border-b last:border-none">
                {movie}
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
};

export default MovieRecommender;
