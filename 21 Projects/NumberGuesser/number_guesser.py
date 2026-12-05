import random

top_of_range = input("Enter a Number : ")
if top_of_range.isdigit():
    top_of_range=int(top_of_range)
    if top_of_range < 0 :
        print("Please enter a number larger than 0")
        quit()
else:
    print("Please Enter a Number Next Time :) ")
    quit()
random_number = random.randint(0,top_of_range)
guesses = 0

while True:
    guesses+=1
    user_guess = input("Enter a Guess : ")
    if user_guess.isdigit():
         user_guess=int(user_guess)
    else:
        print("Please Enter a Number Next Time :) ")
        continue
    if user_guess == random_number:
        print("You Guessed it correctly!!")
        break
    else:
        if user_guess < random_number:
            print("You guess was smaller.")
        else:
            print("Your guess was bigger")

print(f"You got it correct in {guesses} guess")