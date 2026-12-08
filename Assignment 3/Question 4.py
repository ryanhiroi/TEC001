import random


def play_guessing_game():
    secret = random.randint(1, 10)
    guess = None
    while guess != secret:
        guess = int(input("Guess a number (1-10): "))
        if guess > secret:
            print("Too high")
        elif guess < secret:
            print("Too low")
        else:
            print("Correct")


play_guessing_game()
