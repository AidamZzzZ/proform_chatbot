import os
import logging
from dotenv import load_dotenv
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ConversationHandler, MessageHandler, filters

from handlers.start_handler import start_command
from handlers.proforma_conversation import (
    iniciar_proforma, recibir_nombre, recibir_ci_rif, recibir_domicilio, 
    recibir_correo, recibir_telefono, recibir_stock, recibir_modelo, 
    recibir_color, recibir_ano, recibir_serial_motor, recibir_serial_carroceria, 
    recibir_placa, recibir_precio_vehiculo, recibir_certificado, 
    recibir_costo_placa, recibir_traslado, confirmar_envio_correo, cancelar,
    NOMBRE, CI_RIF, DOMICILIO, CORREO, TELEFONO, STOCK, MODELO, COLOR, ANO, 
    SERIAL_MOTOR, SERIAL_CARROCERIA, PLACA, PRECIO_VEHICULO, CERTIFICADO, COSTO_PLACA, TRASLADO, CONFIRMAR_CORREO
)

from services.db_service import init_db

load_dotenv()
TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

def main():
    if not TOKEN or TOKEN == "AQUI_TU_TOKEN":
        print("⚠️ ERROR: Por favor configura TELEGRAM_BOT_TOKEN en el archivo .env")
        return

    # Inicializar la base de datos
    init_db()

    application = ApplicationBuilder().token(TOKEN).build()

    # Comando /start simple
    application.add_handler(CommandHandler('start', start_command))

    # Manejador de la conversación para la proforma
    conv_handler = ConversationHandler(
        entry_points=[CallbackQueryHandler(iniciar_proforma, pattern='^crear_proforma_')],
        states={
            NOMBRE: [MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_nombre)],
            CI_RIF: [MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_ci_rif)],
            DOMICILIO: [MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_domicilio)],
            CORREO: [MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_correo)],
            TELEFONO: [MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_telefono)],
            STOCK: [MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_stock)],
            MODELO: [MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_modelo)],
            COLOR: [MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_color)],
            ANO: [MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_ano)],
            SERIAL_MOTOR: [MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_serial_motor)],
            SERIAL_CARROCERIA: [MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_serial_carroceria)],
            PLACA: [MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_placa)],
            PRECIO_VEHICULO: [MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_precio_vehiculo)],
            CERTIFICADO: [MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_certificado)],
            COSTO_PLACA: [MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_costo_placa)],
            TRASLADO: [MessageHandler(filters.TEXT & ~filters.COMMAND, recibir_traslado)],
            CONFIRMAR_CORREO: [CallbackQueryHandler(confirmar_envio_correo, pattern='^enviar_correo_')]
        },
        fallbacks=[CommandHandler('cancelar', cancelar)]
    )

    application.add_handler(conv_handler)
    
    print("🤖 Bot iniciado y escuchando...")
    application.run_polling()

if __name__ == '__main__':
    main()
