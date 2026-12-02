import random

def play_game():
    secret_number = random.randint(1, 100)
    attempts = 0
    m_attempts = 5

    print("Welcome to the Number Guessing Game! \n")
    print(f"a number between 1 and 100 is chosen. You have {m_attempts} attempts to get the nummber right.")

    while attempts < m_attempts:
        try:
            guess = int(input("\nEnter your guess: \n"))
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if guess < 1 or guess > 100:
            print("guess a number. \n")
            continue

        attempts += 1

        if guess < secret_number:
            print(f"Too low! Attempts left: {m_attempts - attempts}")
        elif guess > secret_number:
            print(f"Too high! Attempts left: {m_attempts - attempts}")
        else:
            print(f"Congratulations you won ! You guessed the number {secret_number} in {attempts} attempts.")
            return
    print(" OHH NOO ")

    print(f"\nGame over!. The number was {secret_number}.")

if __name__ == "__main__":
    play_game()
