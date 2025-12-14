import random
from xml.dom.minidom import ProcessingInstruction

word_list = [ 'apple', 'banana', 'mango', 'orange', 'cherry' ]
chances = 6

def display_hint(hint):
    print('HINT: ')
    print(' '.join(hint))

def display_answer(answer):
    print(' '.join(answer))

def display_chances(wrong_guesses):
    print(f'Wrong guesses: {wrong_guesses}')

def main():
    print('----HANGMAN GAME----')
    print('Guess limit: 6')
    print()
    answer = random.choice(word_list)
    hint = ['_'] * len(answer)
    wrong_guesses = 0
    guessed_letters = set()
    program_is_running = True

    while program_is_running:
        print()
        display_chances(wrong_guesses)
        display_hint(hint)
        guess = input('Guess a letter: ').lower()

        if len(guess) != 1 or not guess.isalpha():
            print('Invalid input')
            continue

        if guess in guessed_letters:
            print('You already guessed this letter')
            continue

        guessed_letters.add(guess)

        if guess in answer:
            for i in range(len(answer)):
                if guess == answer[i]:
                    hint[i] = guess
        else:
            wrong_guesses += 1

        if '_' not in hint:
            display_chances(wrong_guesses)
            display_answer(answer)
            print('YOU WIN!')
            program_is_running = False
        elif wrong_guesses == chances:
            display_chances(wrong_guesses)
            display_answer(answer)
            print('YOU LOSE!')
            program_is_running = False

if __name__ == '__main__':
    main()