from random import choice
from config import TOKEN
import telebot

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message,'hi')

@bot.message_handler(commands=['info'])
def info(message):
    bot.reply_to(message,'gbhjuyt7')

@bot.message_handler(commands=['joke'])
def joke(message):
    joke=choice["— Почему параноик всегда выглядит хорошо? — За ним есть кому следить.",
    "Полюбил ходить по болотам. Затягивает.",
    "— Что будет, если поставить стекло на ринг? — Оно будет биться.",
    "Наш хомяк сперва боялся робота-пылесоса, а потом ничего, втянулся.",
    "Два математика подрались. Видимо, что-то не поделили."]
    bot.reply_to(message,joke)

@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text)




bot.infinity_polling()