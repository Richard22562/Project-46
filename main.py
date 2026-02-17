import random
choices=["rock", "paper", "scissors"]
player_history={"rock":0, "paper":0, "scissors":0}
def ai_choice():
    if sum(player_history.values())==0:
        return random.choice(choices)
    predicted=max(player_history, key=player_history.get)
    if predicted == "rock":
        return "paper"
    elif predicted == "paper":
        return "scissors"
    else:
        return "rock"

def winner(player, ai):
    if player == ai:
        return "Its a Tie"
    elif (player=="rock" and ai=="scissors") or \
    (player=="paper" and ai=="rock") or \
    (player=="scissors" and ai=="paper"):
        return "You Win"
    else:
        return "Ai Wins"
while True:
    player_choice=input("Choose rock, paper, or scissors (or 'quit' to stop):").lower()
    if player_choice=="quit":
        print("Thanks for playing")
        break
    if player_choice not in choices:
        print("Invalid Choice, Please try again")
        continue
    player_history[player_choice] +=1
    ai = ai_choice()
    print(f"Ai chose: {ai}")
    print(winner(player_choice,ai))
    print()