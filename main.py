import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQuery_Handler, ContextTypes
from pymongo import MongoClient

# 1. Logging Setup
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# 2. Environment Variables (Koyeb Settings से आएंगे)
TOKEN = os.getenv("BOT_TOKEN")
MONGO_URI = os.getenv("MONGO_URI")
WHATSAPP_NUMBER = "6207153728" # आपका नंबर

# MongoDB Setup
client = MongoClient(MONGO_URI)
db = client['swastik_puja_db']
bookings = db['bookings']

# --- Functions ---

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    keyboard = [
        [InlineKeyboardButton("🌸 Puja Services", callback_data='services')],
        [InlineKeyboardButton("📅 My Bookings", callback_data='my_bookings')],
        [InlineKeyboardButton("📞 Contact Pandit Ji", url=f"https://wa.me/{WHATSAPP_NUMBER}")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "नमस्ते! Swastik Poojas में आपका स्वागत है। 🙏\n"
        "हम आपकी सभी आध्यात्मिक ज़रूरतों के लिए यहाँ हैं।",
        reply_markup=reply_markup
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == 'services':
        text = "हमारे पास 150+ पूजा सेवाएँ उपलब्ध हैं:\n\n1. गृह प्रवेश\n2. महामृत्युंजय जाप\n3. सत्यनारायण कथा\n4. रुद्राभिषेक\n\nपूरी लिस्ट के लिए नीचे दिए बटन पर क्लिक करें।"
        keyboard = [[InlineKeyboardButton("Book on WhatsApp", url=f"https://wa.me/{WHATSAPP_NUMBER}?text=I_want_to_book_a_puja")]]
        await query.edit_message_text(text=text, reply_markup=InlineKeyboardMarkup(keyboard))

# --- Main Runner ---
if __name__ == '__main__':
    print("Bot is starting...")
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQuery_Handler(button_handler))

    app.run_polling()
