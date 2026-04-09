import random

def get_attempts(level):
    if level == "easy":
        return 10
    elif level == "medium":
        return 7
    elif level == "hard":
        return 5
    else:
        return 7

def give_hint(number):
    if number % 2 == 0:
        return "Hint: The number is even."
    else:
        return "Hint: The number is odd."

def save_score(username, attempts_used):
    with open("scores.txt", "a") as file:
        file.write(f"{username} - Attempts used: {attempts_used}\n")

def play_game():
    print("Welcome to Guess the Number Game!")
    username = input("Enter your name: ")

    level = input("Choose difficulty (easy, medium, hard): ").lower()
    attempts = get_attempts(level)

    number = random.randint(1, 100)
    tries = 0

    while tries < attempts:
        guess = int(input("Enter your guess (1-100): "))
        tries += 1

        if guess == number:
            print(f"Correct! You guessed it in {tries} attempts.")
            save_score(username, tries)
            return
        elif guess > number:
            print("Too High!")
        else:
            print("Too Low!")

        remaining = attempts - tries
        print(f"Remaining guesses: {remaining}")

        if tries == 3:
            print(give_hint(number))

    print(f"Game Over! The number was {number}.")

if __name__ == "__main__":
    play_game()

