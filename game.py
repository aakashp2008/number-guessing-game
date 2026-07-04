import random

print("=== Number Guessing Game ===")
print("You have 5 attempts to guess the number (1 to 20)")

secret_number = random.randint(1, 20)
attempts = 5

while attempts > 0:
    guess = int(input("Enter your guess: "))

    if guess == secret_number:
        print("🎉 Congratulations! You guessed it right.")
        break
    elif guess < secret_number:
        print("Too low! Try again.")
    else:
        print("Too high! Try again.")

    attempts -= 1
    print("Remaining attempts:", attempts)

if attempts == 0 and guess != secret_number:
    print("😢 Game Over! The correct number was:", secret_number)
