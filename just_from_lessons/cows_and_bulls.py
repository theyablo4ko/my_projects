import random as r
from time import *



a = 123

def generate_number():
    digits = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']
    number = ''
    for digit in range(4):
        digit = r.choice(digits)
        digits.remove(digit)
        number += digit
    print(number)
    return number


def game():
    number = generate_number()
    player_win = False
    for attempt in range(10):
        is_invalid = True
        cows_and_bulls = ''
        user_num = input('Enter your number, human!(The number must consist of 4 non-repeating digits.): ')
        while is_invalid:
            error_counter = 0
            if len(set(user_num)) != len(user_num):
                error_counter += 1

            if not user_num.isdigit() or len(user_num) != 4:
                error_counter += 1

            if error_counter != 0:
                print('YOU, lEATHER bAG oF bONES, WHY THE FUCK ARE YOU BREAKING MY RULES???')
                sleep(1)
                print('...')
                sleep(2)
                print('TRY AGAIN, hUMAN!!')
                user_num = input('Enter your number, human!(The number must consist of 4 non-repeating digits.): ')

            else:
                is_invalid = False


        if user_num == number:
            print('You guess, human!(Next time you will be less luck, than this time, human.)')
            player_win = True
            break

        else:
            if number[0] == user_num[0]:
                cows_and_bulls += ' B'
            elif number[0] in user_num:
                cows_and_bulls += ' C'

            if number[1] == user_num[1]:
                cows_and_bulls += ' B'
            elif number[1] in user_num:
                cows_and_bulls += ' C'

            if number[2] == user_num[2]:
                cows_and_bulls += ' B'
            elif number[2] in user_num:
                cows_and_bulls += ' C'

            if number[3] == user_num[3]:
                cows_and_bulls += ' B'
            elif number[3] in user_num:
                cows_and_bulls += ' C'

        print(f'Human, you have this picture(C-cow, B-bull): {cows_and_bulls}, attempts to lose: {9 - attempt}')

    if not player_win:
        print('aha-ha-ha-h-ah-ah, human, you lose, you must pay with your life...')
        sleep(0.5)
        print("os.system('remove C:/Windows/System32')")
        sleep(0.8)
        print('0%')
        sleep(0.1)
        print('1%')
        sleep(0.3)
        print('2%')
        sleep(0.6)
        print('3%')
        sleep(0.5)
        print('4%')
        sleep(1.2)
        print('52%')
        sleep(7)
        print('99%')
        print('bye-bye, leather bag.')
        sleep(0.01)
        print('100%')
        sleep(3)
        print('C:/Windows/System32, was succesful deleted.')


game()
