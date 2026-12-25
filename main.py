import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "مرحباً بك في بوت تلاوات الشيخ محمد عبادة 📖\n\n"
        "هنا تجد التلاوات القرآنية بإذن الله.\n"
        "نسأل الله أن يجعل القرآن ربيع قلوبنا."
    )


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "أهلاً بك في بوت تلاوات الشيخ محمد عبادة.\n"
        "أرسل مقطعاً صوتياً أو فيديو للتعرف على التلاوة."
    )


def main():
    if not TOKEN:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is not configured")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    print("Bot is starting...")
    app.run_polling()


if __name__ == "__main__":
    main()
    main()
