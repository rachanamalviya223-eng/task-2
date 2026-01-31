import random
import time
import sys

# ----------- Animation Functions -----------
def slow_print(text, delay=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def loading(msg="Loading"):
    slow_print(msg, 0.05)
    for _ in range(3):
        sys.stdout.write(".")
        sys.stdout.flush()
        time.sleep(0.5)
    print("\n")

# ----------- Game Start -----------
loading("🎮 Welcome to the Number Guessing Game")

slow_print("🤖 I have selected a secret number between 1 and 100.")
slow_print("💡 Can you guess it correctly?\n")

secret_number = random.randint(1, 100)
attempts = 0

while True:
    try:
        guess = int(input("👉 Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            slow_print("📉 Too Low! Try again...\n")
        elif guess > secret_number:
            slow_print("📈 Too High! Try again...\n")
        else:
            slow_print("🎉 Congratulations! You guessed it right 🎯")
            slow_print(f"🔢 Secret Number: {secret_number}")
            slow_print(f"🏆 Attempts Taken: {attempts}")
            slow_print("✨ Thanks for playing! Keep coding 🚀")
            break

    except ValueError:
        slow_print("⚠️ Oops! Please enter a valid number.\n")
