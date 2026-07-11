import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes

ADMIN_ID = os.environ.get("TELEGRAM_ADMIN_ID")

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Envía un mensaje de bienvenida y muestra el menú principal."""
    user_id = str(update.effective_user.id)
    
    # Verificación opcional de administrador
    if ADMIN_ID and user_id != ADMIN_ID and ADMIN_ID != "AQUI_TU_ID":
        await update.message.reply_text('No tienes autorización para usar este bot.')
        return

    # Crear los botones Inline
    keyboard = [
        [InlineKeyboardButton("📄 Proforma sencilla", callback_data='crear_proforma_sencilla')],
        [InlineKeyboardButton("📄 Proforma completa", callback_data='crear_proforma_completa')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    welcome_text = (
        "¡Bienvenido al **Bot de Proformas Hyundai**! 🚗\n\n"
        "Estoy aquí para ayudarte a generar cotizaciones de forma rápida y sencilla.\n"
        "Haz clic en el botón de abajo para empezar a crear una nueva proforma."
    )

    await update.message.reply_text(
        text=welcome_text,
        reply_markup=reply_markup,
        parse_mode='Markdown'
    )
