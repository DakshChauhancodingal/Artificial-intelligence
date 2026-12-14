
from textblob import TextBlob

POSITIVE, NEGATIVE = 0.25, -0.25
feedback = [
    "The pasta was delicious and the staff were friendly.",
    "The queue was too long and the soup was cold.",
    "Lunch was okay.",
    "I love the new fruit salad!",
    "The chairs are broken and the room is dirty.",
    "Great, they forgot my order again.",
    "The pizza on Friday is amazing.",
    "Food is served at noon.",
]
print(f"{len(feedback)} feedback cards")

print("\nPART 1: Scores")

print("\nPART 2: Moods")

print("\nPART 3: Best and worst")

print("\nPART 4: Clues for the worst card")
