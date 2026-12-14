import random

MAX_ATTEMPTS = 7


def play():
    secret = random.randint(1, 100)
    attempts = 0
    print("Welcome to the Number Guess Game!")
    print(f"I'm thinking of a number between 1 and 100. You have {MAX_ATTEMPTS} attempts.")

    while attempts < MAX_ATTEMPTS:
        guess = input(f"Attempt {attempts + 1}/{MAX_ATTEMPTS} - Your guess: ")
        if not guess.isdigit():
            print("Please enter a whole number.")
            continue

        guess = int(guess)
        attempts += 1

        if guess < secret:
            print("Too low!")
        elif guess > secret:
            print("Too high!")
        else:
            print(f"Correct! You got it in {attempts} attempts.")
            return

    print(f"Out of attempts! The number was {secret}.")


if __name__ == "__main__":
    play()