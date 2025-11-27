#
# Functions section
#
import random

def generate_random():
    first=random.randint(1,9)
    numbers=[]
    numbers.append(first)
    i=0
    while i<3:
        new_digit=random.randint(0,9)
        if new_digit not in numbers:
            numbers.append(new_digit)
            i+=1
    secret=""
    for d in numbers:
        secret=secret+str(d)
    return secret


def verify_number(n):
    if n[0]=='0':
        return 0
    if len(n)!=4:
        return 0
    for i in range(len(n)):
        if n[i] not in "0123456789":
            return 0
    for i in range(3):
        for j in range(i+1,4):
            if n[i]==n[j]:
                return 0
    return 1

def number_of_codes(secret:str,choice:str) -> int:
    """
        Checks if the current element of the string is on the correct position in the secret number, if so then it increases the counter
    :param secret: string
    :param choice: string
    :return: int
    """
    nr=0
    for i in range(len(secret)):
        if choice[i]==secret[i]:
            nr+=1
            continue
    return nr

def number_of_runners(secret:str, choice:str) -> int:
    """
        Checks if the current element of the string is not on the correct position in the secret number and if it is on a different position, then it increases the counter.
    :param secret: string
    :param choice: string
    :return: integer
    """
    nr=0
    for i in range(len(secret)):
        if choice[i]!=secret[i] and choice[i] in secret:
            nr+=1
            continue
    return nr