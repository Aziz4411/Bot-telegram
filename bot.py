from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

async def monitor_chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message_text = update.message.text
    if message_text and "مرحبا" in message_text:
        await update.message.reply_text("أهلاً بك! أنا أعمل بنجاح.")

if __name__ == '__main__':
    app = ApplicationBuilder().token("9182596487:AAFmoiPWvy-LMhcGuv8JV0gFpFwzP314d6k").build()
    
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), monitor_chat))
    
    print("Bot is running...")
    app.run_polling()