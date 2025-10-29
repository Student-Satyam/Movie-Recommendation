# streamlit_app.py
import streamlit as st
import pandas as pd

st.title("Movie Recommendation System 🎬")
st.markdown("Recommend movies similar to your favorite movie based on user ratings.")

# 🔹 Step 1: Load ratings and movies
ratings = pd.read_csv("u.data", sep="\t", names=["user_id", "movie_id", "rating", "timestamp"], engine='python')
movies = pd.read_csv("u.item", sep="|", encoding='latin-1', names=[
    "movie_id", "title", "release_date", "video_release_date", "IMDb_URL",
    "unknown", "Action", "Adventure", "Animation", "Children", "Comedy",
    "Crime", "Documentary", "Drama", "Fantasy", "Film-Noir", "Horror",
    "Musical", "Mystery", "Romance", "Sci-Fi", "Thriller", "War", "Western"
], engine='python')
movies = movies[["movie_id", "title"]]

# 🔹 Step 2: Merge and create user-item matrix
data = pd.merge(ratings, movies, on="movie_id")
user_movie_matrix = data.pivot_table(index="user_id", columns="title", values="rating")

# 🔹 Step 3: Streamlit input for favorite movie
movie_list = user_movie_matrix.columns.tolist()
selected_movie = st.selectbox("Select your favorite movie:", movie_list)

# 🔹 Step 4: Compute correlation
movie_ratings = user_movie_matrix[selected_movie]
similar_movies = user_movie_matrix.corrwith(movie_ratings)
corr_movies = pd.DataFrame(similar_movies, columns=["correlation"])
corr_movies.dropna(inplace=True)
corr_movies = corr_movies.sort_values("correlation", ascending=False)

# 🔹 Step 5: Show top 5 recommendations
st.subheader(f"Top 5 movies similar to '{selected_movie}'")
st.table(corr_movies.head(6).iloc[1:])  # skip the selected movie itself
