import telebot
from bs4 import BeautifulSoup as Bs
import requests
import random
from time import sleep
from telebot import types
from datetime import datetime

token = '8405224724:AAE1l9xS8Qi8wdROLQcQxPUe2s5B1Ml10UQ'
lst_img = [
    'paper.png', 'scissors.png', 'rock.png',
    'scissors.png', 'rock.png', 'paper.png',
    'rock.png', 'paper.png', 'scissors.png'
]

dct_result = {
    'player': 0,
    'bot': 0,
    'draw': 0
}

bot = telebot.TeleBot(token=token)
database = 'data.txt'

@bot.message_handler(commands=['start'])
def main_func(message):
    user = bot.send_message(
        message.chat.id,
        text='Hello!',
        reply_markup=keyboard()
    )
    bot.register_next_step_handler(user, option_func)

def option_func(message):
    if message.text == 'Game':
        game_func(message)
    elif message.text == 'Reminders':
        set_reminder(message)

@bot.message_handler(commands=['setreminder'])
def set_reminder(message):
    bot.reply_to(
        message,
        text='When do you want to reminder? Enter time in format: YYYY-MM-DD HH:MM | task'
    )
    bot.register_next_step_handler(message, handle_message)

def handle_message(message):
    user = message.text.split(' | ')
    try:
        reminder_datetime = datetime.strptime(
            user[0],
        '%Y-%m-%d %H:%M'
        )
        if reminder_datetime < datetime.now():
            bot.reply_to(
                message,
                text='Remind'
            )
            file = open(database, 'a', encoding='UTF-8')
            file.write(f'{user[0]} : {user[1]}\n')
            file.close()
            reminder_spam(message, user)

    except ValueError:
        bot.send_message(message.chat.id, text='Error')

def reminder_spam(message, user):
    bot.send_message(message.chat.id, text=f'{user[0]} : {user[1]}\n')
    bot.register_next_step_handler(message, reminder_spam, user)

def game_func(message):
    buttons = types.ReplyKeyboardMarkup(
        resize_keyboard=True,
        row_width=2
    )
    button1 = types.KeyboardButton(text='paper')
    button2 = types.KeyboardButton(text='scissors')
    button3 = types.KeyboardButton(text='rock')
    button4 = types.KeyboardButton(text='stop')
    buttons.add(button1, button2, button3, button4)

    user_choice = bot.send_message(
        message.chat.id,
        text='Choose',
        reply_markup=buttons
    )

    bot.register_next_step_handler(user_choice, game_result)

def game_result(message):
    if message.text == 'stop':
        bot.send_message(message.chat.id, text=f'result: {dct_result}')
        main_func(message)
        return
    elif message.text not in ['paper', 'scissors', 'rock']:
        bot.send_message(message.chat.id, text='Invalid choice please try again!')
        game_func(message)
        return

    bot_choice = str(random.choice(lst_img))
    bot.send_sticker(
        message.chat.id,
        sticker=open(f'images/{bot_choice}', 'rb')
    )
    bot.send_sticker(
        message.chat.id,
        sticker=open(f'images/{message.text}.png', 'rb')
    )

    botcheck_choice = bot_choice.removesuffix('.png')

    if botcheck_choice == 'scissors' and message.text == 'rock' or \
        botcheck_choice == 'paper' and message.text == 'scissors' or \
        botcheck_choice == 'rock' and message.text == 'paper':
        dct_result['player'] += 1
    elif botcheck_choice == message.text:
        dct_result['draw'] += 1
    else:
        dct_result['bot'] += 1

    bot.send_message(message.chat.id, text=f'bot: {botcheck_choice}, {dct_result}')
    game_func(message)

def keyboard():
    buttons = types.ReplyKeyboardMarkup(
        resize_keyboard=True,
        row_width=2
    )
    button1 = types.KeyboardButton(text='Game')
    button2 = types.KeyboardButton(text='button2')
    button3 = types.KeyboardButton(text='button3')
    buttons.add(button1, button2, button3)
    return buttons

if __name__ == '__main__':
    bot.polling(non_stop=True)