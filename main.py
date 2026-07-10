import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Configuración de logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('¡Hola! Soy el bot de creación de proformas para Hyundai. ¿En qué te puedo ayudar?')

if __name__ == '__main__':
    # Aquí iría el token de tu bot de Telegram
    # TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
    # application = ApplicationBuilder().token(TOKEN).build()
    
    # application.add_handler(CommandHandler('start', start))
    
    # application.run_polling()
    print("Bot inicializado (esperando configuración del token).")
