import random
import re


RULES = {
    r"\b(hi|hello|hey|greetings)\b": [
        "Hello! How can I assist you today?",
        "Hi there! What can I help you with?",
        "Hey! Great to see you. How may I help?",
    ],
    r"\b(how are you|how's it going|how do you do)\b": [
        "I'm functioning smoothly, thank you! How are you doing?",
        "Doing great! Ready to answer your questions.",
    ],
    r"\b(your name|who are you)\b": [
        "I am an enhanced rule-based Python chatbot.",
        "You can call me PyBot, your virtual assistant!",
    ],
    r"\b(help|support|assist)\b": [
        "I can help with greetings, time/date queries, basic FAQs, or small "
        "talk. What do you need?",
        "Sure! Tell me a bit more about what you need assistance with.",
    ],
    r"\b(thank you|thanks)\b": [
        "You're very welcome!",
        "Happy to help! Let me know if you need anything else.",
    ],
}

FALLBACKS = [
    "I'm not sure I understand. Could you rephrase that?",
    "Interesting! Can you tell me more or ask in a different way?",
    "Sorry, I don't have a rule for that yet. Try asking something else!",
]
EXIT_COMMANDS = ("bye", "exit", "quit", "goodbye")


def get_response(user_input):
    message = user_input.lower().strip()
    for pattern, responses in RULES.items():
        if re.search(pattern, message):
            return random.choice(responses)
    return random.choice(FALLBACKS)


def start_chat():
    print("Chatbot: Hello! Type 'bye' or 'exit' to end the conversation.\n")
    while True:
        user_input = input("You: ")
        if not user_input.strip():
            continue
        if any(command in user_input.lower().split() for command in EXIT_COMMANDS):
            print("Chatbot: Goodbye! Have a great day!")
            break
        print(f"Chatbot: {get_response(user_input)}")


if __name__ == "__main__":
    start_chat()
