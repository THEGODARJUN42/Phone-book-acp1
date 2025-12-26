import random

def guess_the_number():
    
    # Generate a random number between 1 and 100
    secret_number = random.randint(1, 100)
    
    # Prompt the user to enter their name
    user_name = input("Hello! What is your name? ")
    
    # Print a welcome message
    print(f"Well, {user_name}, I'm thinking of a number between 1 and 100.")
    
    # Initialize the number of guesses
    num_guesses = 0
    
    while True:
        # Prompt the user to guess a number
        guess = int(input("Take a guess: "))
        
        # Increment the number of guesses
        num_guesses += 1
        
        # Check if the guess is correct
        if guess == secret_number:
            print(f"Good job, {user_name}! You guessed my number in {num_guesses} guesses!")
            break
        elif guess < secret_number:
            print("Your guess is too low.")
        else:
            print("Your guess is too high.")

guess_the_number()

def make_a_hangman_game():
    
    # Make a list of words for the game
    words = ["python", "hangman", "computer", "programming", "developer"]
    
    # Select a random word from the list
    secret_word = random.choice(words)
    
    # Initialize the number of chances
    chances = 6
    
    # Initialize the list of guessed letters
    guessed_letters = []
    
    while chances > 0:
        # Print the current word with underscores for unguessed letters
        word_display = ""
        for letter in secret_word:
            if letter in guessed_letters:
                word_display += letter + " "
            else:
                word_display += "_ "
        print(f"Current word: {word_display}")
        
        # Prompt the user to guess a letter
        guess = input("Guess a letter: ").lower()
        
        # Check if the guess is valid
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid guess. Please enter a single letter.")
            continue
        
        # Check if the letter has already been guessed
        if guess in guessed_letters:
            print(f"You already guessed the letter '{guess}'.")
            continue
        
        # Add the letter to the list of guessed letters
        guessed_letters.append(guess)
        
        # Check if the guess is correct
        if guess in secret_word:
            print(f"Good guess! '{guess}' is in the word.")
        else:
            chances -= 1
            print(f"Wrong guess. You have {chances} chances left.")
        
        # Check if the user has won
        if all(letter in guessed_letters for letter in secret_word):
            print(f"Congratulations! You guessed the word '{secret_word}'!")
            break
    
    # Check if the user has lost
    if chances == 0:
        print(f"Sorry, you ran out of chances. The word was '{secret_word}'.")

make_a_hangman_game()

def check_palindrome(word):
    # Remove any spaces or punctuation and convert to lowercase
    clean_word = ""
    for char in word:
        if char.isalnum():
            clean_word += char.lower()
    
    # Check if the word is equal to its reverse
    if clean_word == clean_word[::-1]:
        return True
    else:
        return False

# Test cases
print(check_palindrome("racecar"))
print(check_palindrome("Hello"))
print(check_palindrome("A man, a plan, a canal: Panama"))