import random
import math

lower = int(input("Enter lower bound number: "))
upper = int(input("Enter upper bound number: "))

guesses = round(math.log2(upper - lower + 1))
print("You have", guesses, "guesses.\n")

to_guess = random.randint(lower, upper)

count = 0

while count < guesses:
    number = int(input("Enter your guess: "))
    count += 1
    if number > to_guess:
        print("Guess too high.\n")
    if number < to_guess:
        print("Guess too low.\n")
    if number == to_guess:
        print("Congratulations! You won! You took", count, "guesses.\n")
        break

if count > guesses:
    print("You lost! The number was:", to_guess)
