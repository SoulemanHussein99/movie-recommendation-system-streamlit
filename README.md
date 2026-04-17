# Movie Recommendation System

A machine learning-based movie recommendation system that suggests similar movies based on genre similarity using TF-IDF and cosine similarity.  
The app also fetches movie posters using the TMDB API and provides a Streamlit interface.

---

## Features

- Content-based movie recommendation system
- TF-IDF vectorization on movie genres
- Cosine similarity for recommendation ranking
- Fetch movie posters using TMDB API
- Interactive Streamlit UI
- Search and select movies easily

---

## How It Works

1. Load movie dataset (`movies_metadata.csv`)  
2. Extract genres from dataset  
3. Convert genres into numerical vectors using TF-IDF  
4. Compute cosine similarity between movies  
5. Find most similar movies based on selected title  
6. Fetch movie posters using TMDB API  
7. Display recommendations in Streamlit UI  

---

## Recommendation Logic

- Input: Movie title  
- Process:
  - Find index of selected movie  
  - Compute similarity scores with all movies  
  - Sort by similarity  
  - Return top N similar movies  

---

## Poster API

Movie posters are fetched using:

- TMDB API  
- Endpoint: `/search/movie`  
- Fallback image used if no poster is found  

---

## Technologies Used

- Python
- Pandas
- Scikit-learn
- TF-IDF Vectorizer
- Cosine Similarity
- Requests (API calls)
- Streamlit
