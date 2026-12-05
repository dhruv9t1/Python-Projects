print("Welcome to the Quiz Game !!!")

playing = input("Do you want to play? :").lower()
if playing !="yes":
    quit()
print("Okay Lets play :)")
score = 0
answer = input("What does CPU Stands for ? : ").lower()
if answer == "central processing unit":
    print("Correct!!!!")
    score+=1
else:
    print('Oops , Your answer is incorrect')

print("Loading Next Question !!")
answer = input("What does PSU Stands for ? : ").lower()
if answer == "power supply unit":
    print("Correct!!!!")
    score+=1
else:
    print('Oops , Your answer is incorrect')

answer = input("What does GPU Stands for ? : ").lower()
if answer == "graphics processing unit":
    print("Correct!!!!")
    score+=1
else:
    print('Oops , Your answer is incorrect')

answer = input("What does RAM Stands for ? : ").lower()
if answer == "random access memory":
    print("Correct!!!!")
    score+=1
else:
    print('Oops , Your answer is incorrect')
print(f"You have Scored : {score} out of 4")