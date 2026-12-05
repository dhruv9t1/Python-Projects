import random

user_wins = 0
computer_wins = 0
options = ["rock","paper","scissor"]

while True:
    user_input = input("Select Rock/Paper/Scissors or Q for Quit : ").lower()
    if user_input == "q":
        break
    if user_input not in options:
        continue
    random_number = random.randint(0,2)
    computer_pick = options[random_number]

    print("Computer Picked "+ computer_pick + " .")
    
    if user_input == computer_pick:
        print("its a Tie")
    elif (user_input == "paper" and computer_pick =="rock") or (user_input == "rock" and computer_pick =="scissor") or (user_input == "scissors" and computer_pick =="paper"):
        print(f"You Won !! {user_input} beats {computer_pick}" )
        user_wins +=1
    else:
        print("You Loose !!")
        computer_wins +=1

print(f"You won {user_wins} times and Computer Won {computer_wins}")
print("GoodByee")