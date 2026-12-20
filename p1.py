import random
print("Welcome to Number Guessing Game!")
print("I have Selected a Number between 1 and 100")
print("Try to Guess it!")
number = random.randint(1,100)
tries = 0
while True:
    guess = int(input("Enter your Guess:"))
    tries+=1
    if guess<number:
        print("Too low!Try again.")
    elif guess>number:
        print("Too high!Try again.")
    else:
        print(f"Correct!You guessed it in {tries} attempts.")
        break