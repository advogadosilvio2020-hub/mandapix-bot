import os
import asyncio
from telegram.ext import Application, CommandHandler, ContextTypes
from telegram import Update

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))  # seu user_id no Telegram

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 Bot ativo e rodando 24/7 no Render (Worker)!")

async def stop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user and update.effective_user.id == ADMIN_ID:
        await update.message.reply_text("⛔ Bot desligando...")
        # Para o polling e finaliza o processo
        await context.application.stop()
    else:
        await update.message.reply_text("🚫 Você não tem permissão para parar o bot.")

async def main():
    if not TELEGRAM_TOKEN:
        raise RuntimeError("Variável de ambiente TELEGRAM_TOKEN não definida.")
    app = Application.builder().token(TELEGRAM_TOKEN).build()

    # Remove qualquer webhook antigo e descarta updates pendentes
    await app.bot.delete_webhook(drop_pending_updates=True)

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("stop", stop))

    # Inicia polling (único ponto de entrada)
    await app.run_polling(allowed_updates=None)

if __name__ == "__main__":
    asyncio.run(main())
