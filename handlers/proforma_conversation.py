import json
from telegram import Update, ReplyKeyboardMarkup, ReplyKeyboardRemove
from telegram.ext import ContextTypes, ConversationHandler

# Estados de la conversación
NOMBRE, CI_RIF, DOMICILIO, CORREO, TELEFONO, STOCK, MODELO, COLOR, ANO, SERIAL_MOTOR, SERIAL_CARROCERIA, PLACA, PRECIO_VEHICULO, CERTIFICADO, COSTO_PLACA, TRASLADO, CONFIRMAR_CORREO = range(17)

async def iniciar_proforma(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Manejador para el botón de 'Crear Nueva Proforma'"""
    query = update.callback_query
    await query.answer()
    
    if query.data == 'crear_proforma_sencilla':
        context.user_data['tipo_proforma'] = 'sencilla'
    else:
        context.user_data['tipo_proforma'] = 'completa'
        
    await query.edit_message_text(
        '¡Genial! Vamos a crear una nueva proforma.\n'
        'Para cancelar en cualquier momento, escribe /cancelar.\n\n'
        'Por favor, ingresa el **Nombre Completo** del comprador:',
        parse_mode='Markdown'
    )
    return NOMBRE

async def recibir_nombre(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['nombre'] = update.message.text
    await update.message.reply_text(
        'Perfecto. Ahora ingresa la **C.I. o R.I.F.** del cliente:',
        parse_mode='Markdown'
    )
    return CI_RIF

async def recibir_ci_rif(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['ci_rif'] = update.message.text
    await update.message.reply_text(
        'Entendido. ¿Dónde está **domiciliado** el cliente? (Ej. Caracas, Av. Principal):',
        parse_mode='Markdown'
    )
    return DOMICILIO

async def recibir_domicilio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['domicilio'] = update.message.text
    await update.message.reply_text(
        'Excelente. ¿Cuál es el **Correo Electrónico** del cliente?',
        parse_mode='Markdown'
    )
    return CORREO

async def recibir_correo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['correo'] = update.message.text
    await update.message.reply_text(
        'Anotado. Por favor ingresa el número de **Teléfono**:',
        parse_mode='Markdown'
    )
    return TELEFONO

async def recibir_telefono(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['telefono'] = update.message.text
    
    if context.user_data.get('tipo_proforma') == 'sencilla':
        # Cargar los modelos desde cars.json
        try:
            with open('data/cars.json', 'r') as f:
                cars_data = json.load(f)
            modelos = list(cars_data.keys())
            reply_keyboard = [[m] for m in modelos]
            markup = ReplyKeyboardMarkup(reply_keyboard, one_time_keyboard=True, resize_keyboard=True)
        except Exception as e:
            print(f"Error cargando cars.json: {e}")
            markup = ReplyKeyboardRemove()

        await update.message.reply_text(
            'Excelente. Por favor, selecciona el **Modelo del Vehículo**:',
            reply_markup=markup,
            parse_mode='Markdown'
        )
        return MODELO
    else:
        await update.message.reply_text(
            'Casi terminamos los datos del cliente. Ingresa el **Número de Stock N°**:',
            parse_mode='Markdown'
        )
        return STOCK

async def recibir_stock(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['stock'] = update.message.text
    
    # Cargar los modelos desde cars.json
    try:
        with open('data/cars.json', 'r') as f:
            cars_data = json.load(f)
        modelos = list(cars_data.keys())
        reply_keyboard = [[m] for m in modelos]
        markup = ReplyKeyboardMarkup(reply_keyboard, one_time_keyboard=True, resize_keyboard=True)
    except Exception as e:
        print(f"Error cargando cars.json: {e}")
        markup = ReplyKeyboardRemove()

    await update.message.reply_text(
        'Excelente. Por favor, selecciona el **Modelo del Vehículo**:',
        reply_markup=markup,
        parse_mode='Markdown'
    )
    return MODELO

async def recibir_modelo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    modelo_seleccionado = update.message.text
    context.user_data['modelo'] = modelo_seleccionado
    
    if context.user_data.get('tipo_proforma') == 'sencilla':
        try:
            with open('data/cars.json', 'r') as f:
                cars_data = json.load(f)
            
            if modelo_seleccionado in cars_data:
                anos = cars_data[modelo_seleccionado].get("anos", [])
                reply_keyboard = [[str(a)] for a in anos]
                markup = ReplyKeyboardMarkup(reply_keyboard, one_time_keyboard=True, resize_keyboard=True)
                mensaje = f'Has seleccionado **{modelo_seleccionado}**. Selecciona el **Año** del vehículo:'
            else:
                markup = ReplyKeyboardRemove()
                mensaje = 'Modelo no encontrado en la base de datos. Por favor, escribe el **Año** manualmente:'
        except Exception as e:
            print(f"Error procesando año desde cars.json: {e}")
            markup = ReplyKeyboardRemove()
            mensaje = 'Escribe el **Año** del vehículo manualmente:'
            
        await update.message.reply_text(mensaje, reply_markup=markup, parse_mode='Markdown')
        return ANO
    
    try:
        with open('data/cars.json', 'r') as f:
            cars_data = json.load(f)
        
        if modelo_seleccionado in cars_data:
            colores = cars_data[modelo_seleccionado].get("colores", [])
            reply_keyboard = [[c] for c in colores]
            markup = ReplyKeyboardMarkup(reply_keyboard, one_time_keyboard=True, resize_keyboard=True)
            mensaje = f'Has seleccionado **{modelo_seleccionado}**. Ahora selecciona el **Color** disponible:'
        else:
            markup = ReplyKeyboardRemove()
            mensaje = 'Modelo no encontrado en la base de datos. Por favor, escribe el **Color** manualmente:'
    except Exception as e:
        print(f"Error procesando color desde cars.json: {e}")
        markup = ReplyKeyboardRemove()
        mensaje = 'Hubo un error cargando los colores. Escribe el **Color** manualmente:'

    await update.message.reply_text(mensaje, reply_markup=markup, parse_mode='Markdown')
    return COLOR

async def recibir_color(update: Update, context: ContextTypes.DEFAULT_TYPE):
    color_seleccionado = update.message.text
    context.user_data['color'] = color_seleccionado
    modelo_seleccionado = context.user_data.get('modelo')
    
    try:
        with open('data/cars.json', 'r') as f:
            cars_data = json.load(f)
        
        if modelo_seleccionado in cars_data:
            anos = cars_data[modelo_seleccionado].get("anos", [])
            reply_keyboard = [[str(a)] for a in anos]
            markup = ReplyKeyboardMarkup(reply_keyboard, one_time_keyboard=True, resize_keyboard=True)
            mensaje = f'Has seleccionado color **{color_seleccionado}**. Finalmente, selecciona el **Año** del vehículo:'
        else:
            markup = ReplyKeyboardRemove()
            mensaje = 'Escribe el **Año** del vehículo manualmente:'
    except Exception as e:
        print(f"Error procesando año desde cars.json: {e}")
        markup = ReplyKeyboardRemove()
        mensaje = 'Escribe el **Año** del vehículo manualmente:'

    await update.message.reply_text(mensaje, reply_markup=markup, parse_mode='Markdown')
    return ANO

async def recibir_ano(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['ano'] = update.message.text
    
    if context.user_data.get('tipo_proforma') == 'sencilla':
        await update.message.reply_text(
            '¡Genial! Ahora vamos con los **costos** (ingresa solo números, usa punto para decimales si es necesario).\n\n'
            'Ingresa el **Precio del Vehículo**:',
            reply_markup=ReplyKeyboardRemove(),
            parse_mode='Markdown'
        )
        return PRECIO_VEHICULO
    else:
        await update.message.reply_text(
            'Perfecto. Por favor, ingresa el **Serial del Motor**:',
            reply_markup=ReplyKeyboardRemove(),
            parse_mode='Markdown'
        )
        return SERIAL_MOTOR

async def recibir_serial_motor(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['serial_motor'] = update.message.text
    await update.message.reply_text(
        'Anotado. Ahora ingresa el **Serial de Carrocería**:',
        parse_mode='Markdown'
    )
    return SERIAL_CARROCERIA

async def recibir_serial_carroceria(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['serial_carroceria'] = update.message.text
    await update.message.reply_text(
        'Anotado. Ingresa la **Placa** del vehículo (el número de placa, si aplica):',
        parse_mode='Markdown'
    )
    return PLACA

async def recibir_placa(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['placa'] = update.message.text
    await update.message.reply_text(
        '¡Genial! Ahora vamos con los **costos** (ingresa solo números, usa punto para decimales si es necesario).\n\n'
        'Ingresa el **Precio del Vehículo**:',
        parse_mode='Markdown'
    )
    return PRECIO_VEHICULO

async def recibir_precio_vehiculo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['precio_vehiculo'] = update.message.text
    await update.message.reply_text(
        'Ingresa el costo del **Certificado**:',
        parse_mode='Markdown'
    )
    return CERTIFICADO

async def recibir_certificado(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['certificado'] = update.message.text
    await update.message.reply_text(
        'Ingresa el costo de la **Placa** (el trámite):',
        parse_mode='Markdown'
    )
    return COSTO_PLACA

async def recibir_costo_placa(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['costo_placa'] = update.message.text
    await update.message.reply_text(
        'Por último, ingresa el costo de **Traslado**:',
        parse_mode='Markdown'
    )
    return TRASLADO

async def recibir_traslado(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['traslado'] = update.message.text
    
    resumen = (
        f"⏳ **Generando proforma...** Por favor espera unos segundos."
    )
    msg = await update.message.reply_text(resumen, parse_mode='Markdown')
    
    try:
        from services.db_service import guardar_cliente
        guardar_cliente(context.user_data)
        
        from services.excel_service import generar_proforma_pdf
        pdf_path, xlsx_path = generar_proforma_pdf(context.user_data)
        context.user_data['pdf_path'] = pdf_path
        
        # Enviar el PDF por Telegram
        with open(pdf_path, 'rb') as f:
            await update.message.reply_document(
                document=f,
                filename="Proforma_Hyundai.pdf",
                caption="✅ Aquí tienes la proforma generada."
            )
            
        correo_cliente = context.user_data.get('correo')
        
        if correo_cliente and '@' in correo_cliente:
            from telegram import InlineKeyboardButton, InlineKeyboardMarkup
            keyboard = [
                [
                    InlineKeyboardButton("✅ Sí, enviar", callback_data='enviar_correo_si'),
                    InlineKeyboardButton("❌ No, cancelar", callback_data='enviar_correo_no')
                ]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await update.message.reply_text(
                f"✨ Proforma generada exitosamente.\n\n"
                f"¿Deseas enviar este documento al correo electrónico destinado a:\n"
                f"<b>{correo_cliente}</b>?",
                reply_markup=reply_markup,
                parse_mode='HTML'
            )
            return CONFIRMAR_CORREO
        else:
            await update.message.reply_text("ℹ️ No se ofreció envío por correo porque no se proporcionó una dirección válida.")
            return ConversationHandler.END
            
    except Exception as e:
        import traceback
        traceback.print_exc()
        await update.message.reply_text(f"❌ Ocurrió un error al generar el PDF: {e}")
        return ConversationHandler.END

async def confirmar_envio_correo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == 'enviar_correo_si':
        correo_cliente = context.user_data.get('correo')
        nombre_cliente = context.user_data.get('nombre')
        pdf_path = context.user_data.get('pdf_path')
        
        await query.edit_message_text(f"📧 Enviando la proforma a <b>{correo_cliente}</b>...", parse_mode='HTML')
        
        try:
            from services.email_service import enviar_proforma_correo
            enviar_proforma_correo(correo_cliente, pdf_path, nombre_cliente)
            await query.edit_message_text(f"✅ ¡Correo enviado exitosamente a <b>{correo_cliente}</b>!", parse_mode='HTML')
        except Exception as email_err:
            await query.edit_message_text(f"⚠️ Hubo un error enviando el correo:\n{email_err}", parse_mode='Markdown')
            
    else:
        await query.edit_message_text("❌ Envío por correo cancelado.")
        
    return ConversationHandler.END

async def cancelar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        'Creación de proforma cancelada. Puedes iniciar de nuevo con /start',
        reply_markup=ReplyKeyboardRemove()
    )
    return ConversationHandler.END
