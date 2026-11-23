import random

num = (random.randint(1,3))

computer_choice = ""

if num == 1:
    computer_choice = "rock"
elif num == 2:
    computer_choice = "paper"
elif num == 3:
    computer_choice = "scissors"

user_choice = input("Choose: rock, paper or scissors: ")

print("The computer chose:", computer_choice)

if computer_choice == user_choice:
    print("It's a tie")
elif computer_choice == "rock" and user_choice == "paper":
    print("You won")
elif computer_choice == "scissors" and user_choice == "rock":
    print("You won")
elif computer_choice == "paper" and user_choice == "scissors":
    print("You won")

else:
    print("You lost")