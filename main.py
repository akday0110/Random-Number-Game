import random
print("Lets play a number guessing game. You pick the boundaries, I pick the number")

upper = int(input("Enter an upper bound: "))
while upper < 2:
    upper = int(input(f"Enter an upper bound ({upper} too low): "))

lower = int(input("Enter a lower bound: "))
if lower >= upper - 1:
    lower = int(input(f"Enter a lower bound ({lower} too high): "))

number = random.randint(lower,upper)


currentGuess = int(input(f"Guess a number {lower} to {upper}: "))
while True:
    if (currentGuess > upper) or (currentGuess<lower):
        print(f"{currentGuess} is invalid must be from {lower} to {upper}")
    elif currentGuess > number:
        print("Too High! Try Again!")
    elif currentGuess < number:
        print("Too Low! Try Again!")
    else:
        break
    currentGuess = int(input("Enter your guess: "))
print("You got it!")