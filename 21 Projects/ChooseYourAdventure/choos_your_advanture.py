name = input("Can we know your Name: ")
print(f"Welcome {name} to this Advanture")
answer = input("You are on a dirt Road , it has come to an end , Choose Left or Right to Go: ").lower()
if answer == "left":
    answer = input("You come to a river , You can walk around it or swim across. type Walk to walk around or swim to swim across: ").lower()
    if answer == "walk":
        print("You walk alot , you run out of water, so you lose")
    elif answer == "swim":
        print("You Swim and eaten by a crocodile")
    else:
        print("Not a Valid Options. You Lose")
elif answer == "right":
    answer = input("You come to an wobbly bridge. do you want to cross or Go back. \noptions : (Cross/Back) : ").lower()
    if answer == "cross":
        answer = input("You crossed the bridge. you meet the stranger , do you want to talk to them? (YES?NO) : ").lower()
        if answer == "yes":
            print("You talk to the stranger and they give you the Gold.\nYou WIN!!!")
        elif answer == "no":
            print("you ignore the stranger and they get offended. You lose")
        else:
            print("Not a Valid Options. You Lose")       
    elif answer == "back":
        print("You go back to the main road.You lose")
    else:
        print("Not a Valid Options. You Lose")    
     
else:
    print("Not a Valid Options. You Lose")

print("\nThank you for Playing!!!")