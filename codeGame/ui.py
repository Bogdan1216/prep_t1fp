#
# User interface section
#
from functions import *

def start():
    secret=generate_random()
    while True:
        choice=input("Enter a number: ")
        if secret==choice:
            print("You win!")
            break
        if choice=="8086":
            print("The secret number is: ",secret)
            continue
        if verify_number(choice)==1:
           codes=number_of_codes(secret,choice)
           runners=number_of_runners(secret,choice)
           print("There are ",codes," codes and ",runners," runners!")
        else:
            print("The computer wins!")
            break

