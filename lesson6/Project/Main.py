import time
import pandas as pd
from textblob import TextBlob

try:
    df = pd.read_csv("imdb_top_1000.csv")
except FileNotFoundError:
    print("Error: 'imdb_top_1000.csv' not found.")
    exit()

genres = sorted({
    genre.strip()
    for row in df["Genre"].dropna().str.split(", ")
    for genre in row
})

def dots():
    for _ in range(3):
        print(".", end="", flush=True)
        time.sleep(0.5)
    print()

def sentiment(polarity):
    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "Negative"
    else:
        return "Neutral"

def recommend(genre=None, mood_score=None, rating=None, n=5):
    data = df
    if genre:
        data = data[data["Genre"].str.contains(genre, case=False, na=False)]
    if rating is not None:
        data = data[data["IMDB_Rating"] >= rating]
    if data.empty:
        return "No suitable movie recommendation found."

    recommendation = []
    for _, row in data.sample(frac=1).iterrows():
        overview = row["Overview"]
        if pd.isna(overview):
            continue
        polarity = TextBlob(overview).sentiment.polarity
        if mood_score is not None:
            if (mood_score >= 0 and polarity >= 0) or (mood_score < 0 and polarity < 0):
                recommendation.append((row["Series_Title"], row["Genre"], row["IMDB_Rating"], polarity))
        else:
            recommendation.append((row["Series_Title"], row["Genre"], row["IMDB_Rating"], polarity))
        if len(recommendation) == n:
            break

    if recommendation:
        return recommendation
    else:
        return "No suitable movie found."

def random_recommend(n=5):
    recommendation = []
    for _, row in df.sample(n=n).iterrows():
        overview = str(row["Overview"]) if pd.notna(row["Overview"]) else ""
        polarity = TextBlob(overview).sentiment.polarity
        recommendation.append((row["Series_Title"], row["Genre"], row["IMDB_Rating"], polarity))
    return recommendation

def show(recommendation):
    print("\nMovie recommendations:\n")
    for i, (title, genre, imdb_rating, polarity) in enumerate(recommendation, start=1):
        print(f"{i}. {title}")
        print(f"   Genre: {genre}")
        print(f"   IMDB Rating: {imdb_rating}")
        print(f"   Sentiment: {sentiment(polarity)}")
        print(f"   Polarity: {polarity:.2f}\n")

def get_genre():
    print("\nAvailable Genres:\n")
    for i, genre in enumerate(genres, start=1):
        print(f"{i}. {genre}")
    while True:
        choice = input("\nEnter genre no or name (or 'skip'): ").strip()
        if choice.lower() == "skip":
            return None
        if choice.isdigit():
            index = int(choice)
            if 1 <= index <= len(genres):
                return genres[index - 1]
        for g in genres:
            if g.lower() == choice.lower():
                return g
        print("Invalid input. Try again.")

def get_rating():
    while True:
        choice = input("Enter minimum rating (7.6-9.3) or 'skip': ").strip()
        if choice.lower() == "skip":
            return None
        try:
            rating = float(choice)
            if 7.6 <= rating <= 9.3:
                return rating
            print("Rating should be between 7.6 and 9.3")
        except ValueError:
            print("Invalid input.")

print("Welcome to AI Movie Recommendation System\n")
name = input("Enter your name: ").strip()
mode = input("\nChoose mode (1 for AI-based, 2 for Random): ").strip()

if mode == "2":
    print("\nPicking random movies", end="")
    dots()
    movies = random_recommend(n=5)
    print(f"\nHello {name}!\n")
    show(movies)
else:
    genre = get_genre()
    mood = input("\nHow do you feel today? ")
    print("\nAnalysing your mood", end="")
    dots()
    mood_score = TextBlob(mood).sentiment.polarity
    print(f"Detected mood: {sentiment(mood_score)}")
    print(f"Polarity score: {mood_score:.2f}\n")
    rating = get_rating()
    print("\nFinding movies", end="")
    dots()
    movies = recommend(genre=genre, mood_score=mood_score, rating=rating, n=5)
    if isinstance(movies, str):
        print(movies)
    else:
        print(f"\nHello {name}!\n")
        show(movies)

while True:
    choice = input("Do you want more recommendations? (yes/no): ").strip().lower()
    if choice == "yes":
        if mode == "2":
            movies = random_recommend(n=5)
        else:
            movies = recommend(genre=genre, mood_score=mood_score, rating=rating, n=5)
        if isinstance(movies, str):
            print(movies)
        else:
            show(movies)
    elif choice == "no":
        print("Enjoy your movie!")
        break
    else:
        print("Invalid choice.")
