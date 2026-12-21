from collections import Counter
import random


class RockPaperScissorsAI:

  def __init__(self):
    self.player_history = []
    self.choices = ["rock", "paper", "scissors"]
    self.counters = {"rock": "paper", "paper": "scissors", "scissors": "rock"}

  def record_move(self, player_move):
    self.player_history.append(player_move)

  def choose_move(self):
   
    if len(self.player_history) < 3:
      return random.choice(self.choices)

   
    if random.random() < 0.7:
      most_common_move = Counter(self.player_history).most_common(1)[0][0]
      return self.counters[most_common_move]

    
    last_move = self.player_history[-1]
    return self.counters[last_move]


def get_winner(player, ai):
  if player == ai:
    return "tie"
  elif (
      (player == "rock" and ai == "scissors")
      or (player == "paper" and ai == "rock")
      or (player == "scissors" and ai == "paper")
  ):
    return "player"
  else:
    return "ai"


def play_game():
  ai = RockPaperScissorsAI()
  scores = {"player": 0, "ai": 0, "tie": 0}
  valid_inputs = {
      "r": "rock",
      "rock": "rock",
      "p": "paper",
      "paper": "paper",
      "s": "scissors",
      "scissors": "scissors",
  }

  print("=== Interactive Rock Paper Scissors ===")
  print("Type 'rock' (r), 'paper' (p), or 'scissors' (s) to play.")
  print("Type 'quit' (q) at any time to exit.\n")

  while True:
    user_input = input("Your move: ").strip().lower()

    if user_input in ["q", "quit"]:
      break

    if user_input not in valid_inputs:
      print("Invalid choice! Please enter rock, paper, or scissors.\n")
      continue

    player_move = valid_inputs[user_input]
    ai_move = ai.choose_move()

    ai.record_move(player_move)

    print(f"You chose: {player_move.capitalize()} | AI chose: {ai_move.capitalize()}")

    result = get_winner(player_move, ai_move)
    scores[result] += 1

    if result == "tie":
      print("Result: It's a tie!")
    elif result == "player":
      print("Result: You win this round!")
    else:
      print("Result: AI wins this round!")

    print(
        f"Score -> You: {scores['player']} | AI: {scores['ai']} | Ties:"
        f" {scores['tie']}\n"
    )

  print("\n=== Final Score ===")
  print(f"You: {scores['player']} | AI: {scores['ai']} | Ties: {scores['tie']}")
  print("Thanks for playing!")


if __name__ == "__main__":
  play_game()
