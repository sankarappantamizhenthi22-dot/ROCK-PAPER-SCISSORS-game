import random

choices = ["rock", "paper", "scissors"]

user_score = 0
bot_score = 0

while True:
    user = input("rock, paper or scissors?:").lower()
    bot = random.choice(choices)
    
    print("bot:", bot)
    
    if user == bot:
        print("DRAW")
    elif user == "rock" and bot == "scissors":
        print("you win")
        user_score += 1
    elif user == "paper" and bot == "rock":
        print("you win")
        user_score += 1
    elif user == "scissors" and bot == "paper":
        print("you win")
        user_score += 1
    else:
        print("you loose")
        bot_score += 1
    
    print("score--> you:", user_score, "bot:", bot_score)
    if user_score == 3:
        print("you won the best of three!!")
    if bot_score == 3:
        print("you lost to a bot hahaha...")
