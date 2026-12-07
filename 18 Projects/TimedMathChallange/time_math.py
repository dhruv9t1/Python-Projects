import time
import random
OPERATORS = ["+","-","*"]
MIN_OPERAND = 3
MAX_OPERAND = 12
TOTAL_PROBLEMS = 10
def generate_problem():
    left = random.randint(MIN_OPERAND,MAX_OPERAND)
    right = random.randint(MIN_OPERAND,MAX_OPERAND)
    operator = random.choice(OPERATORS)
    expr = str(left) +" "+ operator + " "+ str(right)
    answer = eval(expr)
    return expr,answer
wrong = 0
input("Press Enter to Start ")
print("*******************************")
start_time = time.time()

for i in range(TOTAL_PROBLEMS):


    expr , answer = generate_problem()
    while True:
        guess = input(f"Problem No. is {i+1} : {expr} = ")
        if guess == str(answer):
            break
        wrong+=1
end_time = time.time()
total_time = round(end_time - start_time,2)
print("*******************************")
print("Nice Work")
print(f"You have Completed in : {total_time} seconds")