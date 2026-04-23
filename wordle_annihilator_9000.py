"""
Wordle Solver

A simple command-line Wordle assistant that suggests guesses
based on letter frequency and feedback from the user.
"""

# ----------------------
# Helper Functions
# ----------------------

def initialize_word_list(filename):
    """Load word list from file."""
    with open(filename) as f:
        return f.read().splitlines()

def frequency_analysis(word_list):
    """Compute frequency of each letter across all words."""
    letter_frequency = {}
    for word in word_list:
        for letter in word:
            letter_frequency[letter] = letter_frequency.get(letter, 0) + 1
    return letter_frequency

def make_a_guess(possible_guesses, letter_frequency, exhausted, found, in_word, not_in_word):
    """Generate the best next guess."""
    possible_guesses = possible_guesses.copy()

    # Filter Based on the "Green" Letters
    for letter, position in found:
        new_possible_guesses = []
        for word in possible_guesses:
            if word[position] == letter:
                new_possible_guesses.append(word)
        possible_guesses = new_possible_guesses

    # Filter Based on the "Yellow" Letters
    for letter, position in in_word:
        new_possible_guesses = []
        for word in possible_guesses:
            if letter in word and word[position] != letter:
                new_possible_guesses.append(word)
        possible_guesses = new_possible_guesses

    # Filter Based on the "Black" Letters
    for letter, position in not_in_word:
        exhausted[letter] = True
        new_possible_guesses = []
        for word in possible_guesses:
            if word[position] != letter:
                new_possible_guesses.append(word)
        possible_guesses = new_possible_guesses

    # Score each remaining valid guess based on letter frequency
    word_scores = {}

    for word in possible_guesses:
        score = 0
        for letter in set(word):
            if not exhausted[letter]:
                score += letter_frequency.get(letter, 0)
        word_scores[word] = score

    # Select the word with the highest score
    guess = max(word_scores, key=word_scores.get)
    print(f"Possible guesses: {len(possible_guesses)}. Guessing: {guess}")
    return guess, possible_guesses

def get_feedback():
    """Prompt user for Wordle's feedback."""
    feedback = input("Enter feedback (G for green, Y for yellow, B for black): ").upper()

    for char in feedback:
        if char not in ['G', 'Y', 'B']:
            print("Invalid feedback. Please enter G, Y, or B for each letter.")
            return get_feedback()

    feedback_list = []
    for char in feedback:
        feedback_list.append(char)

    return feedback_list

# ----------------------
# Main Wordle Solver
# ----------------------

def main():
    word_list = initialize_word_list("five_letter_words.txt")
    letter_frequency = frequency_analysis(word_list)

    possible_guesses = word_list.copy()

    exhausted = {}
    for letter in letter_frequency:
        exhausted[letter] = False

    found = set()
    in_word = set()
    not_in_word = set()

    attempts = 6

    print("Welcome to the Wordle solver!")
        
    for attempt in range(1, attempts + 1):
        guess, possible_guesses = make_a_guess(possible_guesses, letter_frequency, exhausted, found, in_word, not_in_word)
            
        feedback = get_feedback()
        print("Feedback: " + " ".join(feedback))

        if feedback == ['G', 'G', 'G', 'G', 'G']:
            print(f"Congratulations! You've guessed the word {guess} in {attempt} attempts!")
            break
        else:
            for i in range(5):
                if feedback[i] == 'G':
                    found.add((guess[i], i))

                elif feedback[i] == 'Y':
                    in_word.add((guess[i], i))

                elif feedback[i] == 'B':
                    not_in_word.add((guess[i], i))

    if attempt == 6 and feedback != ['G', 'G', 'G', 'G', 'G']:
        print("[FAILURE] Could not guess the word within 6 attempts.")


# ----------------------
# Entry Point
# ----------------------

if __name__ == "__main__":
    main()