import random

print("🎮 Rock Paper Scissors Game 🎮")
print("rock, paper, ya scissors likho")

options = ["rock", "paper", "scissors"]

user = input("Tumhari choice: ").lower()
computer = random.choice(options)

print("Computer ki choice:", computer)

if user == computer:
    print("🤝 Game draw ho gaya!")
elif user == "rock" and computer == "scissors":
    print("🎉 Tum jeet gaye!")
elif user == "paper" and computer == "rock":
    print("🎉 Tum jeet gaye!")
elif user == "scissors" and computer == "paper":
    print("🎉 Tum jeet gaye!")
else:
    print("😢 Computer jeet gaya!")
