import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from textblob import TextBlob

df = pd.DataFrame([
    {"Title": "Inception", "Genre": "Sci-Fi, Action", "Rating": 8.8, "Overview": "A thief steals secrets through dream-sharing technology."},
    {"Title": "The Shawshank Redemption", "Genre": "Drama", "Rating": 9.3, "Overview": "Two imprisoned men bond over years and find redemption."},
    {"Title": "The Dark Knight", "Genre": "Action, Crime", "Rating": 9.0, "Overview": "Batman faces chaos wreaked by the Joker in Gotham."},
    {"Title": "Spirited Away", "Genre": "Animation, Adventure", "Rating": 8.6, "Overview": "A girl wanders into a magical world of gods and spirits."},
    {"Title": "Interstellar", "Genre": "Sci-Fi, Drama", "Rating": 8.7, "Overview": "Explorers travel through a wormhole to save humanity."}
])

tfidf = TfidfVectorizer(stop_words="english")
tfidf_matrix = tfidf.fit_transform(df["Genre"] + " " + df["Overview"])

def show_movie(m):
    pol = TextBlob(m["Overview"]).sentiment.polarity
    mood = "😊 Positive" if pol > 0.05 else ("😟 Negative" if pol < -0.05 else "😐 Neutral")
    print(f"\n🎬 {m['Title']} | ⭐ {m['Rating']}/10\n🎭 {m['Genre']} | {mood}\n📖 {m['Overview']}\n")

def ai_pick():
    genre = input("Genre (or blank): ").strip()
    mood = input("Mood/plot keywords: ").strip()
    try:
        min_r = float(input("Min rating (e.g. 8.5): ") or 0)
    except ValueError:
        min_r = 0.0

    sub = df[df["Rating"] >= min_r]
    if genre and not sub[sub["Genre"].str.contains(genre, case=False)].empty:
        sub = sub[sub["Genre"].str.contains(genre, case=False)]
    elif sub.empty:
        print("⚠️ No exact match, searching all movies...")
        sub = df

    query = f"{genre} {mood}".strip()
    if query:
        scores = cosine_similarity(tfidf.transform([query]), tfidf_matrix[sub.index]).flatten()
        best = sub.assign(sim=scores).sort_values(["sim", "Rating"], ascending=False).iloc[0]
    else:
        best = sub.sort_values("Rating", ascending=False).iloc[0]
    show_movie(best)

choice = input("1. 🎲 Random  2. 🤖 AI: ").strip()
if choice == "1":
    show_movie(df.sample(1).iloc[0])
elif choice == "2":
    ai_pick()
else:
    print("❌ Enter 1 or 2.")
