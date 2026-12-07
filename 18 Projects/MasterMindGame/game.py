import random

COLORS = ['R','G','B','Y','W','Q']
TRIES = 10
CODE_LENGTH = 4

def generate_code():
    code = []
    for _ in range(CODE_LENGTH):
        color = random.choice(COLORS)
        code.append(color)
    return code

def guess_code():
    while True:
        guess = input("Enter your Guess : ").upper().split(" ")
        if len(guess) != CODE_LENGTH:
            print(f"You must Guess {CODE_LENGTH} Colors!")
            continue
        for color in guess:
            if color not in COLORS:
                print(f"Invalid color : {color}.Try Again")
                break
        else:
            break
    return guess

def check_code(guess,real_code):
    color_count = {}
    correct_pos = 0
    incorrect_pos = 0

    for color in real_code:
        if color not in color_count:
            color_count[color] = 0
        color_count[color] += 1
    for guess_color,real_color in zip(guess,real_code):
        if guess_color == real_color:
            correct_pos +=1
            color_count[guess_color] -= 1
    for guess_color,real_color in zip(guess,real_code):
        if guess_color in real_color and color_count[guess_color] > 0:
            incorrect_pos +=1
            color_count[guess_color] -= 1
    return correct_pos , incorrect_pos

def game():
    print(f"Welcome to the MasterMind, you have {TRIES} to get the correct code...")
    print("The valid colors are ",*COLORS)
    code = generate_code()
    for attempts in range(1,TRIES+1):
        guess = guess_code()
        correct_pos , incorrect_pos = check_code(guess,code)
        if correct_pos == CODE_LENGTH:
            print(f"You guessed code in : {attempts} tries !")
            break 
        print(f"Correct Position : {correct_pos} and Incorrect Position : {incorrect_pos} ")
    else:
        print("You ran out of tries , the code was : ",*code)
if __name__ == "__main__":
    while True:
        
        game()
        reply = input("Would you like to continue (yes/no) : ")
        if reply != "yes":
            quit()
        else:
            continue
