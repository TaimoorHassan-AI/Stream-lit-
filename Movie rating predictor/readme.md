# Movie Rating Predictor 🎬

A simple machine learning app that predicts whether a movie will be rated good or bad, based on its genre, length, and budget.

## How it works
A decision tree is trained on a small set of example movies inside the app. It learns patterns such as "high-budget action films tend to be rated well" and uses them to predict new movies.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
