import random
import re


class RuleBasedChatbot:

  def __init__(self):
    
    self.rules = {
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
            (
                "I can help with greetings, time/date queries, basic FAQs, or"
                " small talk. What do you need?"
            ),
            "Sure! Tell me a bit more about what you need assistance with.",
        ],
        r"\b(thank you|thanks)\b": [
            "You're very welcome!",
            "Happy to help! Let me know if you need anything else.",
        ],
    }

    self.exit_commands = ("bye", "exit", "quit", "goodbye")
    self.fallback_responses = [
        "I'm not sure I understand. Could you rephrase that?",
        "Interesting! Can you tell me more or ask in a different way?",
        (
            "Sorry, I don't have a rule for that yet. Try asking something"
            " else!"
        ),
    ]

  def get_response(self, user_input):
    cleaned_input = user_input.lower().strip()

   
    for pattern, responses in self.rules.items():
      if re.search(pattern, cleaned_input):
        return random.choice(responses)

    
    return random.choice(self.fallback_responses)

  def start_chat(self):
    print("Chatbot: Hello! Type 'bye' or 'exit' to end the conversation.\n")
    while True:
      user_input = input("You: ")
      if not user_input.strip():
        continue

      if any(word in user_input.lower().split() for word in self.exit_commands):
        print("Chatbot: Goodbye! Have a great day!")
        break

      response = self.get_response(user_input)
      print(f"Chatbot: {response}")


if __name__ == "__main__":
  bot = RuleBasedChatbot()
  bot.start_chat()
