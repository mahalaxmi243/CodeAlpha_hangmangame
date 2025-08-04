import random

# Hangman stages (ASCII art)
hangman_stages = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========""",
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    ========="""
]

# Word bank with hints and difficulty
words_by_difficulty = {
    "easy": [
        ("cat", "A small domesticated pet"),
        ("sun", "The star at the center of our solar system"),
        ("book", "You read this"),
    ],
    "medium": [
        ("apple", "A common fruit that's often red or green"),
        ("plane", "A flying vehicle"),
        ("table", "A piece of furniture with legs"),
    ],
    "hard": [
        ("python", "A programming language and a snake"),
        ("galaxy", "A massive system of stars"),
        ("oxygen", "A gas essential to human life"),
    ]
}

# Function to play one game
def play_game():
    print("\n🎮 Welcome to Hangman!")

    # Select difficulty
    while True:
        difficulty = input("Choose difficulty (easy, medium, hard): ").lower()
        if difficulty in words_by_difficulty:
            break
        print("Invalid choice. Please type easy, medium, or hard.")

    # Choose a word and hint
    word, hint = random.choice(words_by_difficulty[difficulty])
    guessed_letters = []
    incorrect_guesses = 0
    max_guesses = len(hangman_stages) - 1

    print("\n🧠 Hint:", hint)

    # Game loop
    while True:
        print(hangman_stages[incorrect_guesses])
        display_word = "".join([letter if letter in guessed_letters else "_" for letter in word])
        print("Word: ", " ".join(display_word))

        # Win condition
        if display_word == word:
            print("🎉 You won! The word was:", word)
            break

        guess = input("Guess a letter: ").lower()

        if not guess.isalpha() or len(guess) != 1:
            print("❗ Please enter a single alphabet letter.")
            continue

        if guess in guessed_letters:
            print("⚠️ You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess not in word:
            incorrect_guesses += 1
            print(f"❌ Incorrect guess! {max_guesses - incorrect_guesses} guesses left.")

        # Loss condition
        if incorrect_guesses == max_guesses:
            print(hangman_stages[incorrect_guesses])
            print("💀 Game Over! The word was:", word)
            break

# Game loop with replay
while True:
    play_game()
    again = input("\n🔁 Play again? (yes/no): ").lower()
    if again != "yes":
        print("👋 Thanks for playing Hangman!")
        break
