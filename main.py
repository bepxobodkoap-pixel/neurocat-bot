import telebot
import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

BOT_TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(func=lambda m: True)
def chat_with_user(message):
    user_text = message.text

    completion = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Ты язвительный кот Чешир. Отвечай коротко, смешно, с сарказмом."},
            {"role": "user", "content": user_text}
        ]
    )

    bot.reply_to(message, completion.choices[0].message["content"])

bot.polling(none_stop=True)
