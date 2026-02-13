from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# تعریف توکن ربات
TOKEN = "8153568939:AAEm69ANJFiqJ-7Ym3tOFF1B8vRdBh7WNi4"

# تعریف تابع start برای خوش‌آمدگویی
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('سلام! چطور می‌تونم کمکتون کنم؟')

# تعریف تابع echo برای پاسخ دادن به پیام‌ها
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(update.message.text)

def main():
    # ایجاد Application به جای Updater
    application = ApplicationBuilder().token(TOKEN).build()

    # افزودن handler ها
    application.add_handler(CommandHandler('start', start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    # شروع به شنیدن
    application.run_polling()

# اجرای برنامه
if __name__ == '__main__':
    main()
