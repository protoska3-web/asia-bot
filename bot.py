import telebot
from telebot import types

# حط التوكن بتاعك هنا
TOKEN = '6766190675:AAGu0BIeEvmxlDF8m_UfqEIauPO4iRoIVOc'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.InlineKeyboardMarkup(row_width=2)
    btn_points = types.InlineKeyboardButton(f"عدد نقاطك : 0 💰", callback_data="none")
    btn_order = types.InlineKeyboardButton("👤 تمويل قناتك او مجموعتك", callback_data="order")
    btn_transfer = types.InlineKeyboardButton("تحويل النقاط ♻️", callback_data="transfer")
    btn_collect = types.InlineKeyboardButton("تجميع النقاط ➕💎", callback_data="collect")
    markup.add(btn_points)
    markup.add(btn_order)
    markup.add(btn_transfer, btn_collect)
    markup.add(types.InlineKeyboardButton("🥳 الهدية اليومية 🎁", callback_data="daily"))

    text = f"• أهلاً بك يا {message.from_user.first_name} 👋🏼\n• البوت مخصص لتمويل القنوات والمجموعات 🚀\n— — — — — — — — — —\n• آيدي حسابك {{ `{message.from_user.id}` }} 🔹"
    bot.send_message(message.chat.id, text, reply_markup=markup, parse_mode="Markdown")

@bot.callback_query_handler(func=lambda call: True)
def handle_query(call):
    if call.data == "daily":
        bot.answer_callback_query(call.id, "تم إضافة 10 نقاط هدية! 🎉", show_alert=True)

bot.infinity_polling()
