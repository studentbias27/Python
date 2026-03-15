#from random import randint
#number = randint(1,50)
#as r
#number = r.randint(1,50)
import random
number = random.randint(1,50)
attempts = 0

print("Welcome to the Number Guessing Game! ")
print("I have picked a number between 1 to 50. ")

while True:
    guess = int(input("Enter your guess: "))
    attempts += 1

    if guess < number:
        print("Two low! Try higher. ")
    elif guess > number:
        print("Too high! Try lower. ")
    else:
        print(f"correct! you got it in {attempts} attempts! ")
        break

