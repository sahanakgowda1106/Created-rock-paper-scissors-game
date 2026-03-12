import random
choices=["ROCK","PAPER","SCISSORS"]
player_choice=input("Enter ROCK, PAPER, SCISSORS: ").upper()
computer_choice=random.choice(choices)

print(f"YOU CHOSE: {player_choice}")
print(f"COMPUTER CHOSE: {computer_choice}")

if (player_choice=="rock" and computer_choice=="scissors")or\
(player_choice=="paper" and computer_choice=="rock")or\
(player_choice=="scissors" and computer_choice=="paper"):
    print("YOU WIN!!")
elif player_choice==computer_choice:
    print("IT'S A TIE!!")
else:
    print("COMPUTER WINS!!")
