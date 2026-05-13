import random
import sys

print("****************************************************")
print("*******  Welcome to Number guessing game  **********")
print("****************************************************\n")

play_prompt = input("Do you want to play? ").strip().lower()
if play_prompt not in ['yes', 'y']:
    print("Maybe next time.")
    sys.exit()

number = random.randint(1, 100)
tries = 0

print("I am thinking of a Number between 1 and 100")

while True:
    try:
        user_number = int(input("Guess the number from 1 to 100: "))
        if user_number < 0 or user_number > 100:
            print("Out of range. Please Enter a number between 1 and 100.")
        tries += 1

        if user_number > number:
            print("Too High. Try again: ")
        elif user_number < number:
            print("Too Low. Try again: ")  
        else:
            print(f"You got it. It Took you {tries} tries to get the answer.")
            break

    except ValueError:
        print("Invalid Input, Please Enter a Number between 1 and 100 ")

print("***********************************")
print("**** See You Next Time ************")
print("***********************************")