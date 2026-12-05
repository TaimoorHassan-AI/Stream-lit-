import pandas as pd
import streamlit as st
from sklearn.tree import DecisionTreeClassifier

st.set_page_config(page_title="Movie Predictor", page_icon="🎬")
st.title("🎬 Movie Rating Predictor")
st.write("Enter a movie's details and find out if it will be rated **good** or **bad**.")

movies = pd.DataFrame({
    "genre":    [0, 0, 1, 1, 2, 2, 0, 1, 2, 1, 0, 2],
    "length":   [150, 130, 95, 100, 140, 160, 110, 90, 120, 105, 170, 135],
    "budget":   [200, 180, 40, 50, 20, 30, 150, 35, 25, 45, 220, 15],
    "good":     [1, 1, 0, 0, 1, 1, 0, 0, 1, 0, 1, 1],   # 1 = good, 0 = bad
})

# Split the table into inputs (X) and the answer we want to predict (y)
X = movies[["genre", "length", "budget"]]
y = movies["good"]

# Train the model right here, every time the app starts
model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X, y)

# User inputs
genre_name = st.selectbox("Genre", ["Action", "Comedy", "Drama"])
genre_code = ["Action", "Comedy", "Drama"].index(genre_name)
length = st.slider("Length (minutes)", 80, 180, 120)
budget = st.number_input("Budget (in thousands of dollars)", min_value=0, value=100)

if st.button("Predict"):
    new_movie = pd.DataFrame([[genre_code, length, budget]], columns=["genre", "length", "budget"])
    result = model.predict(new_movie)[0]

    if result == 1:
        st.success("This movie will likely be rated **good** 🎉")
    else:
        st.error("This movie will likely be rated **bad** 👎")