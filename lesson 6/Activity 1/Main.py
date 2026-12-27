import time
import pandas as pd
from textblob import TextBlob

try:
    df=pd.read_clipboard("imdb_top_100.csv")
except FileExistsError:
    print("Error:'imdb_top_100.csv' not found.")
    exit()
genres=sorted({
    genre.strip()
    for row in df["Genre"].dropna().str.split(", ")
    for genre in row})
def dots():
    for _ in range(3):
        print(",",end="",flush=True)
        time.sleep(0.5)
    print()
def sentiment(polarity):
    if polarity > 0:
        return "Positive"
    elif polarity < 0:
        return "negative"
    else :
        return "Neutral"
def recommend(genre=None,mood=None,rating=None,n=5):
    data=df
    if genre:
        data=data[data["Genre"].str.contains(genre,case=False,na=False)]
    if rating is not None:
        data=data[data["Imdb_Ratings"] >= rating]
    if data.empty:
        return "No suitable movie recommendation found."
    recommendation=[]
    for _, row in data.sample(frac=1).iterrows():
        overview=row["Overview"]
        if pd.isna(overview):
            continue
        polarity=TextBlob(overview).sentiment.polarity
        if mood:
            if polarity >= 0:
                recommendation.append((row["Series_Title"],polarity))
        else:
            recommendation.append((row["Series_Title"],polarity))
        if len(recommendation) == n:
            break
        if recommendation:
            return recommendation
        else:
            return "No suitable movie found"
def show(recommendation):
    print("\nMovie recommendations:\n")
    for i,(title,polarity) in enumerate(recommendation,start=1):
        print(f"{i}.{title}")
        print(f" Sentiment:{sentiment(polarity)}")
        print(f" Polarity:{polarity:.2f}\n")
def get_genre():
    print("\nAvailable Genres:\n")
    for i,genre in enumerate(genres,start=1):
        print(f"{i}.{genre}")
    while True:
        choice=input("\nEnter genre no or name:").strip()
        if choice.isdigit():
            index=int(choice)
            if 1 <= index <= len(genres):
                return genres[index-1]
        if choice.title() in genres:
            return choice.title()
        print("Invalid input.Try again")
def get_rating():
    while True:
        choice=input("Enter minimum rating (7.6-9.3)or 'skip':")
        if choice.lower() == "skip":
            return None
        try:
            rating=float(choice)
            if 7.6 <= rating <= 9.3:
                return rating
            print("Rating should be between 7.6 and 9.3")
        except ValueError:
            print("Invalid input.")

print("Welcome to Ai movie recommenation syatem\n")
name=input("Enter your name:")
genre=get_genre()
mood=input("\nHow do you frll today?")
print("\nAnalysing your mood",end="")
dots()
mood_score=TextBlob(mood).sentiment.polarity
print(f"Detected mood:{sentiment(mood_score)}")
print(f"Polarity score:{mood_score:.2f}")
rating=get_rating()
print("\nFinding movies",end="")
dots()
movies=recommend(genre=genre,mood=mood,rating=rating,n=5)
if isinstance(movies,str):
    print(movies)
else:
    print(f"\nHello{name}!\n")
    show(movies)
while True:
    choice=input("Do you want more recommenation?(yes/no):").lower()
    if choice == "yes":
        movies=recommend(genre=genre,mood=mood,rating=rating,n=5)
        if isinstance(movies,str):
            print(movies)
        else:
            show(movies)
    elif choice == "no":
        print("Enjoy your movie")
        break
    else:
        print("Invalid choice")