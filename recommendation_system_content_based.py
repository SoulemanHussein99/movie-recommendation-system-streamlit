import requests
import streamlit as st
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.feature_extraction.text import TfidfVectorizer


movies = pd.read_csv("movies_metadata.csv")

# Remove words like and, and, .......
tfidf = TfidfVectorizer(stop_words="english")
# fit for learning words like action, comedy
# transform for tansforming to vector
tfidf_met = tfidf.fit_transform(movies['genres'])

def rec(movie_title, n= 30):
    idx = movies[movies["title"] == movie_title].index[0]
    # find the similarity depending on the movie[index]
    scores = cosine_similarity(tfidf_met[idx], tfidf_met).flatten()
    matches = list(enumerate(scores))
    
    # sort from the biggest ti the smallest
    matches = sorted(matches, key= lambda x:x[1], reverse=True)[1: n+1]
    # iloc for fetching row by index
    return [movies.iloc[i[0]]['title'] for i in matches]

#--------------------
# getting movie poster
#--------------------

# API_KEY

API_KEY = "API_KEY"
#--------------------
def get_poster(movie_name):
    url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={movie_name}"
    data = requests.get(url).json()
    if data['results']:
        poster_path = data['results'][0]['poster_path']
        return f"https://image.tmdb.org/t/p/w500{poster_path}"
    return "https://via.placeholder.com/200x300.png?text=No+Image"

#------------------
# UI using Streamlit
#------------------

# dropna for cleaning the column & astype for converting to string
movie_list = movies["title"].dropna().astype(str).tolist()

st.title("Recommendation")

# ----------------------------
# Autocomplete the input of movie_name

user_in = st.selectbox("Enter movie name", movie_list)
if user_in:
    filt = [m for m in movie_list if user_in.lower() in m.lower()]
else:
    filt = movie_list[:20]
#-------------------------------


# Columns
if st.button("Recommend"):
    action = rec(user_in)
    if len(action) == 0:
        st.error("Movie not found!")
    else:
        st.success("Recommendations")
        cols = st.columns(3)
        for i, movie in enumerate(action):
            with cols[ i % 3]:
                st.image(get_poster(movie), use_container_width= True)
                st.write(movie)
                    