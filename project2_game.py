import random

def number_guessing_game():
    print("\n--- Number Guessing Game ---")
    secret = random.randint(1, 50)
    attempts = 0
    while True:
        guess = int(input("Guess a number between 1 and 50: "))
        attempts += 1
        if guess < secret:
            print("Too low! Try again.")
        elif guess > secret:
            print("Too high! Try again.")
        else:
            print(f"Congratulations! You guessed it in {attempts} attempts.")
            break

def word_counter():
    print("\n--- File-Based Word Counter ---")
    filename = input("Enter file name (or press Enter to create sample.txt): ")
    if not filename:
        filename = "sample.txt"
        with open(filename, "w") as f:
            f.write("Hello InternCircle! This is a Python word counter project.")
        print("Created sample.txt with sample text.")

    try:
        with open(filename, "r") as f:
            text = f.read()
            words = text.split()
            print(f"Total Words: {len(words)}")
            print(f"Total Characters: {len(text)}")
    except FileNotFoundError:
        print("File not found!")

while True:
    print("\n=== Number Guessing Game & Word Counter ===")
    print("1. Play Number Guessing Game\n2. Word Counter Tool\n3. Exit")
    choice = input("Select an option (1/2/3): ")
    if choice == '1':
        number_guessing_game()
    elif choice == '2':
        word_counter()
    elif choice == '3':
        print("Exiting...")
        break
    else:
        print("Invalid option!")
