""" Human Made """

import random 
import string

def generate_password(min_length, numbers = True , special_characters=True):
    letters = string.ascii_letters
    digits = string.digits
    special = string.punctuation
    character = letters 
    if numbers :
        character += digits
    if special_characters :
        character += special

    pwd = ""
    meets_criteria = False 
    has_numbers = False
    has_specials = False

    while not meets_criteria or len(pwd)<min_length:
        new_char = random.choice(character)
        pwd += new_char
        if new_char in digits:
            has_numbers = True
        elif new_char in special :
            has_specials = True
        meets_criteria = True
        if numbers:
            meets_criteria = has_numbers
        if special_characters:
            meets_criteria = meets_criteria and has_specials
    
    return pwd

min_length = int(input("Enter the Minimum length of the Password : "))
has_numbers = input("Do you Want to have Numbers (Y/N)? : ").lower() == "y"
has_specials = input("Do you want to have Special Characters (Y/N)? : ").lower() == "y"
password = generate_password(min_length,has_numbers,has_specials)
print(f"Your Password is : {password}")



""" AIIIIII Generated """


import string
import secrets

def generate_password(min_length, numbers=True, special_characters=True):
    letters = string.ascii_letters
    digits = string.digits
    specials = string.punctuation

    # 1. Build the pool of characters we can use
    characters = letters
    if numbers:
        characters += digits
    if special_characters:
        characters += specials

    # 2. GUARANTEE: Force 1 of each required type first
    # This is the 10/10 trick. No more "while not meets_criteria" guessing.
    pwd_chars = []
    if numbers:
        pwd_chars.append(secrets.choice(digits))
    if special_characters:
        pwd_chars.append(secrets.choice(specials))

    # 3. Fill the rest randomly
    while len(pwd_chars) < min_length:
        pwd_chars.append(secrets.choice(characters))

    # 4. Shuffle so the forced characters aren't always at the start
    # Otherwise every password would be like "5!aBc..."
    secrets.SystemRandom().shuffle(pwd_chars)

    return "".join(pwd_chars)

while True:
    try:
        min_length = int(input("Enter Minimum Length of the Password: "))

        if min_length < 4:
            print("Too short. Minimum is 4.")
            continue

        has_numbers = input("Include numbers? (1 = Yes, 0 = No): ").strip() == "1"
        has_specials = input("Include special characters? (1 = Yes, 0 = No): ").strip() == "1"

        password = generate_password(min_length, has_numbers, has_specials)
        print(f"\nYour Password is: {password}\n")

        again = input("Generate another? (Y/N): ").strip().lower()
        if again != "y":
            print("Closing... Stay safe!")
            break

    except ValueError:
        print("Please enter a valid number for length.")
