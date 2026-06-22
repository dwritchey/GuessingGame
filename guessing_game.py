import random


def get_guess():
    while True:
        raw = input("Your guess: ")
        if raw.isdigit():
            return int(raw)
        print("Please enter a whole number.")


def play_round(lower=1, upper=100):
    secret = random.randint(lower, upper)
    attempts = 0

    print(f"I'm thinking of a number between {lower} and {upper}.")
    while True:
        guess = get_guess()
        attempts += 1

        if guess < secret:
            print("Too low.")
        elif guess > secret:
            print("Too high.")
        else:
            print(f"Correct! It took you {attempts} guesses.")
            return attempts


def main():
    while True:
        play_round()
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            break


if __name__ == "__main__":
    main()
