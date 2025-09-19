import random

words = ["apple", "banana", "grape", "orange", "mango"]
max_attempts = 6

word = random.choice(words)
guessed = set()
wrong = 0

print("🎮 Welcome to Hangman!")

while wrong < max_attempts:
    # Show word progress
    display = " ".join([ch if ch in guessed else "_" for ch in word])
    print("\nWord:", display)

    if "_" not in display:
        print("🎉 You guessed the word:", word)
        break

    guess = input("Guess a letter: ").lower()

    if len(guess) != 1 or not guess.isalpha():
        print("❌ Please enter a single letter.")
        continue

    if guess in guessed:
        print("⚠️ You already guessed that.")
        continue

    guessed.add(guess)

    if guess in word:
        print("✅ Good guess!")
    else:
        wrong += 1
        print(f"❌ Wrong! Attempts left: {max_attempts - wrong}")

if wrong == max_attempts:
    print("💀 Game over! The word was:", word)
