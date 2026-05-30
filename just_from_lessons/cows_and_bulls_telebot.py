import telebot
from cffi.model import BaseType
from telebot import types
import random as r
import pymysql
import time as t

a = 1234

TOKEN = "8102383224:AAHcq0iFHayHaSHWT_-Rn80JakXK1Pz3VYI"
bot = telebot.TeleBot(TOKEN)

def connect(query='SELECT * FROM messages;'):
    con = pymysql.connect(host='theyablo4ko.mysql.pythonanywhere-services.com',
    user='theyablo4ko',
    password='300811_Mm',
    db='theyablo4ko$default',
    cursorclass=pymysql.cursors.DictCursor)

    with con:
        cur = con.cursor()
        cur.execute(query)
        version = cur.fetchall()
        con.commit()
        return version

def generate_number():
    digits = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0']
    number = ''
    for digit in range(4):
        digit = r.choice(digits)
        digits.remove(digit)
        number += digit
    return number


@bot.message_handler(commands=['start'])
def send_welcome(message):
    player_id = message.from_user.id
    print(player_id)
    player_id_check = connect(f"SELECT * FROM cows_and_bulls WHERE player_id = '{player_id}';")
    print(player_id_check[0]['player_id'],type(player_id_check[0]['player_id']), player_id_check)
    if len(player_id_check) != 0:
        print('не пусто')
        if player_id_check[0]['player_id'] == str(player_id):
            print('с возвращением')
            bot.reply_to(message, 'Welcome back, little man')


        else:
            bot.reply_to(message, '''This is very cool! Let's start!''')


    else:
        connect(f'INSERT INTO cows_and_bulls (player_id, win, lose, try) VALUES ("{player_id}", 0, 0, 0);')


    t.sleep(0.5)
    bot.send_message(message.chat.id,'''If you will be want to stop game send "stop game"''')
    t.sleep(1)
    bot.send_message(message.chat.id, '''If you want to check your satistics, just send me "stats".''')






@bot.message_handler(content_types=['text'])
def start_game(message):
    player_id = message.from_user.id
    user_message = message.text
    get_stats = connect(f'SELECT attempts, number, win, lose FROM cows_and_bulls WHERE player_id = "{player_id}"')
    number = get_stats[0]["number"]
    win = get_stats[0]["win"]
    lose = get_stats[0]["lose"]
    play_msg = ''
    if user_message.lower() == 'start game':
        print('игра началася')
        generated_number = generate_number()
        attempts = 1
        connect(f'UPDATE cows_and_bulls SET number = "{generated_number}", attempts = "{attempts}"  WHERE player_id = "{player_id}";')
        bot.reply_to(message, '''This is very cool! Let's start!''')
        play_msg = bot.send_message(message.chat.id, '''If you will be want to stop game send "stop game"''')
        bot.send_message(message.chat.id, str(generated_number))


    elif user_message.lower() == 'stop game':
        bot.reply_to(message, '''This is so sad, but bye-bye''')
        connect(f'UPDATE cows_and_bulls SET attempts = 0, number = "0000" WHERE player_id = "{player_id}"')


    elif user_message.isdigit() and len(user_message) == 4 and len(set(user_message)) == len(user_message) and number != '0000':
        bulls = 0
        cows = 0
        print('проверка началася')
        attempts = get_stats[0]["attempts"]

        print('повторная проверка началася')
        if number[0] == user_message[0]:
            bulls += 1
        elif number[0] in user_message:
            cows += 1

        if number[1] == user_message[1]:
            bulls += 1
        elif number[1] in user_message:
            cows += 1

        if number[2] == user_message[2]:
            bulls += 1
        elif number[2] in user_message:
            cows += 1

        if number[3] == user_message[3]:
            bulls += 1
        elif number[3] in user_message:
            cows += 1

        if user_message == number: #win
            print('победил')
            bot.send_message(message.chat.id, 'You guess, human!(Next time you will be less luck, than this time, human.)')
            bot.send_message(message.chat.id, '''I've finished this game, but you can start a new one, just send: "start game" again.''')
            connect(f'UPDATE cows_and_bulls SET win = win + 1, number = "0000" WHERE player_id = "{player_id}";')
            print(player_id, type(player_id))

        else:
            print(play_msg.message_id, type(play_msg.message_id), message.chat.id, type(message.chat.id))
            bot.edit_message_text(chat_id=message.chat.id, message_id=play_msg.message_id, text=f"Your num\tBulls\tCows\n"
                                                                                                f"{' '*2}{number1}{' '*8}{bulls1}{' '*6}{cows1}\n"
                                                                                                f"{' '*2}{number2}{' '*8}{bulls2}{' '*6}{cows2}")

        print('сообщение с быкаи отправилося')

        connect(f'UPDATE cows_and_bulls SET attempts = attempts + 1 WHERE player_id = "{player_id}";') # add attempt
        print(f'добавилась попитка')

        if attempts == 10: # lose
            bot.send_message(message.chat.id, 'aha-ha-ha-h-ah-ah, human, you lose...')
            bot.send_message(message.chat.id, '''I've finished this game, but you can start a new one, just send: "start game" again.''')
            connect(f'UPDATE cows_and_bulls SET lose = lose + 1, number = "0000" WHERE player_id = "{player_id}";')
            print('ты проиграл, лох')


    elif user_message.lower() == "stats":
        bot.reply_to(message, f'''Your statistics:
        Wins: {str(win)}
        Loses: {str(lose)}
        Played games: {str(win + lose)}
        ''')


    else:
        print('сработал элз')
        bot.send_message(message.chat.id, '''why are you breaking my rules? try again, stupid human. send me valid number or send me "start game" for new game.''')










bot.polling()