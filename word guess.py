import random

def word_guess():

    words = [
        'rainbow', 'fruit', 'game', 'football', 'castle', 'mouse', 'cat', 'dog', 'computer', 'javascript', 'programming',
        'developer', 'purple', 'playstation', 'singer', 'queue', 'supermarket', 'championship', 'integration'
    ]

    word = random.choice(words)

    print('Guess the characters.')

    guesses = ''
    turns = 12

    while turns > 0:

        failed = 0

        for char in word:
            if char in guesses:
                print(char)
            else:
                print('_')
                failed += 1

        if failed == 0:
            print('You win!')
            print(f'The word is {word}.')
            print('Play again at any time.')
            break

        print()

        guess = input('Guess a character: ')
        guesses += guess

        if guess not in word:

            turns -= 1
            print(f'Wrong, you have {turns} guesses left.')

            if turns == 0:
                print('You loose.')

if __name__ == '__main__':
    word_guess()