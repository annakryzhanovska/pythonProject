from tarfile import TruncatedHeaderError

from telebot import TeleBot

TOKEN = '8140541944:AAHAexZrypKCEun-fsSbsdh3lDYoikL0Ynw'

bot = TeleBot(TOKEN)

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    print(message)
    bot.reply_to(message, 'Howdy, how are you doing?')

@bot.message_handler(func=lambda message: True)
def echo_all(message):
    print(message)
    bot.reply_to(message, message.text)

bot.infinity_polling()