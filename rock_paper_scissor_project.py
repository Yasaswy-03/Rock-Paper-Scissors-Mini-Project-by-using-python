import random

print("Welcome to Rock Paper Scissors game")
print("You are playing with computer ")
x = str(input("Enter your turn Rock/ Paper / Scissors :")).lower()
computer = ["rock","paper","scissors"]
y = random.choice(computer)

if x == y:
    print("Match is draw , play another time")
elif x == "rock" and y == "scissors":
    print(f"{x} wins against {y}")
    print("User won")
elif x == "rock" and y == "paper":
    print(f"{y} wins against {x}")
    print("Computer won")
elif x == "scissors" and y == "paper": 
    print(f"{x} wins against {y}")
    print("User won")
elif x == "scissors" and y == "rock":
    print(f"{y} wins against {x}")
    print("Computer won")    
elif x == "paper" and y == "rock":
    print(f"{x} wins against {y}")
    print("User won")
elif x == "paper" and y == "scissors":
    print(f"{y} wins against {x}")
    print("Computer won")    
else:
    print("You haven't rolled anything ") 
    
print("Thanks for playing with me ")                  