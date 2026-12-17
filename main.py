import telebot

from config import TOKEN
from logic import tFacts,facts


bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message,'этот бот озвучивает интересные факты')


@bot.message_handler(commands=['fact'])
def send_fact(message):
    text=facts()
    bot.reply_to(message,text)
    tFacts(text)


bot.infinity_polling()