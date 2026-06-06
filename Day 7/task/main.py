import random

# 1. Setup the game data
words = ['Karan', 'Hiran', 'Kiran']

# Select a random word and make it lowercase to avoid case-sensitivity bugs
secret_word = random.choice(words).lower()

# 2. Build the letter count dictionary (Your logic!)
# If secret_word is "karan", this builds: {'k': 1, 'a': 2, 'r': 1, 'n': 1}
letter_counts = {}
for letter in secret_word:
    if letter in letter_counts:
        letter_counts[letter] += 1
    else:
        letter_counts[letter] = 1

# Track game state
guessed_letters = set()
lives = 6

print("Welcome to Hangman!")

# 3. Main Game Loop
while lives > 0:
    # Display the current progress of the word (e.g., _ a _ a _ )
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    
    print(f"\nWord: {display_word}")
    print(f"Lives left: {lives}")
    
    # Check if the player has uncovered all the letters
    if "_" not in display_word:
        print("🎉 Congratulations! You won!")
        break
        
    # Get player input
    guess = input("Guess a letter: ").lower()
    
    # Validation: Ensure they only type a single alphabetical character
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single valid letter.")
        continue
    
    # Rule check: Has this letter already been guessed?
    if guess in guessed_letters:
        print(f"❌ You've already guessed '{guess}'! Try a different one.")
        continue
        
    # If it's a new guess, add it to our tracking set immediately
    guessed_letters.add(guess)
    
    # Dictionary check: Is the guessed letter in our word?
    if guess in letter_counts:
        # Pull the number of times it repeats from your dictionary
        # Since we added it to guessed_letters, the next loop will reveal ALL 'a's at once!
        repeat_count = letter_counts[guess]
        print(f"✅ Correct! '{guess}' appears {repeat_count} time(s).")
    else:
        print(f"❌ Wrong! '{guess}' is not in the word.")
        lives -= 1

# If the player runs out of lives
else:
    print(f"\n💥 Game Over! The correct word was '{secret_word.capitalize()}'.")
