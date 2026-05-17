import asyncio
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
from telegram.error import NetworkError

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = "8428967720:AAHB3zWgl11C4Zmu1TOfyjc3e4i_E4pbLQY" 

TEXT_MESSAGE = (
    "<b>Ready to scale your ecosystem?</b> 🌐\n\n"  
    "You've unlocked the official Reown collaboration hub.\n"
    "Access invites to presales, token drops, and whitelists from the strongest projects in Web3.\n\n"
    "Opportunities drop here first. Keep notifications on.\n\n"
    "https://reown.ltd"
)

async def safe_reply_text(update: Update, text: str, retries=3, delay=2):
    """Отправить сообщение с повторами при ошибках сети (например, 503 от прокси)."""
    for attempt in range(1, retries + 1):
        try:
            # добавлен parse_mode='HTML', чтобы жирный шрифт и будущие ссылки работали
            await update.message.reply_text(
                text,
                disable_web_page_preview=False,
                parse_mode='HTML'
            )
            return
        except NetworkError as e:
            logging.warning(f"Попытка {attempt} не удалась: {e}")
            if attempt == retries:
                logging.error("Все попытки исчерпаны, сообщение не отправлено.")
                return
            await asyncio.sleep(delay)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await safe_reply_text(update, TEXT_MESSAGE)

async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE):
    logging.error(f"Ошибка при обработке обновления: {context.error}")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_error_handler(error_handler)
    print("Бот Reown Collaborations запущен...")
    app.run_polling()

if __name__ == "__main__":
    main()