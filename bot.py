import telebot

API_TOKEN = "8518994213:AAFYO_huDBEbZEblTCM7OtaKFzL5u4S09Is"

bot = telebot.TeleBot(API_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "🎬 Salom! Kino nomini yozing.")

@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.reply_to(message, f"Siz yozdingiz: {message.text}")

bot.infinity_polling()
