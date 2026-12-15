import os
from dotenv import load_dotenv
import telebot

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)


@bot.message_handler(func=lambda message: True)
def echo_all(message):
    bot.reply_to(message, message.text)


def main():
    print("Бот запущений і чекає на повідомлення...")
    bot.infinity_polling()


if __name__ == "__main__":
    main()
