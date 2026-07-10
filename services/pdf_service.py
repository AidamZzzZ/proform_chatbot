import os
import io
from datetime import datetime
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

TEMPLATE_PATH = "templates/proforma/FORMATO PROFORMA MMC OFICIAL 16.01.pdf"
OUTPUT_DIR = "templates"

def format_currency(value):
    try:
        # Formatear a formato español (ej: 22.199,75)
        return f"{float(value):,.2f}".replace(',', 'X').replace('.', ',').replace('X', '.')
    except:
        return "0,00"

def draw_centered_text(c, text, y, x_center, font_name="Helvetica-BoldOblique", font_size=11):
    if not text:
        return
    c.setFont(font_name, font_size)
    text_width = c.stringWidth(str(text), font_name, font_size)
    x = x_center - (text_width / 2.0)
    c.drawString(x, y, str(text).upper())

def draw_left_text(c, text, x, y, font_name="Helvetica-Oblique", font_size=9):
    if not text:
        return
    c.setFont(font_name, font_size)
    c.drawString(x, y, str(text).upper())

def generar_proforma_pdf(user_data):
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    # 1. Crear PDF transparente en memoria
    packet = io.BytesIO()
    # Usamos letter size (612 x 792)
    c = canvas.Canvas(packet, pagesize=letter)

    # Extracción segura
    def parse_float(val):
        try:
            return float(str(val).replace(',', '.')) if val else 0.0
        except ValueError:
            return 0.0

    precio = parse_float(user_data.get('precio_vehiculo', 0))
    certificado = parse_float(user_data.get('certificado', 0))
    placa_tramite = parse_float(user_data.get('costo_placa', 0))
    traslado = parse_float(user_data.get('traslado', 0))

    # Cálculos
    subtotal1 = precio + certificado + placa_tramite + traslado
    iva = subtotal1 * 0.16
    subtotal2 = subtotal1 + iva
    total = subtotal2  # IGTF asumido 0

    # ----- INYECTAR DATOS CON COORDENADAS -----
    # OJO: El origen (0,0) está en la esquina inferior izquierda.
    # Coordenadas aproximadas para calibrar:
    
    # DATOS DEL COMPRADOR
    draw_centered_text(c, user_data.get('nombre', ''), y=595, x_center=245, font_size=11)
    draw_centered_text(c, user_data.get('ci_rif', ''), y=595, x_center=500, font_size=11)
    
    draw_left_text(c, user_data.get('domicilio', ''), x=30, y=560, font_size=9)
    draw_left_text(c, user_data.get('correo', ''), x=45, y=528, font_size=10)
    draw_left_text(c, user_data.get('telefono', ''), x=440, y=528, font_size=10)

    # DATOS DEL VEHÍCULO
    draw_centered_text(c, user_data.get('stock', ''), y=478, x_center=100, font_size=10)
    draw_centered_text(c, "AUTOMOVIL", y=478, x_center=340, font_size=10)
    draw_centered_text(c, "VEHÍCULO", y=478, x_center=460, font_size=10)
    draw_centered_text(c, "HYUNDAI", y=478, x_center=550, font_size=10)
    
    draw_centered_text(c, user_data.get('ano', ''), y=440, x_center=100, font_size=10)
    draw_centered_text(c, user_data.get('modelo', ''), y=440, x_center=340, font_size=10)
    # Peso vehiculo en blanco
    draw_centered_text(c, user_data.get('color', ''), y=440, x_center=550, font_size=10)

    # SERIALES
    draw_centered_text(c, user_data.get('serial_motor', ''), y=400, x_center=150, font_size=10)
    draw_centered_text(c, user_data.get('serial_carroceria', ''), y=400, x_center=380, font_size=10)
    draw_centered_text(c, user_data.get('placa', ''), y=400, x_center=550, font_size=10)

    # GARANTIAS
    draw_centered_text(c, "PRIVADO", y=362, x_center=240, font_size=10)
    draw_centered_text(c, "HYUNDAI VENEZUELA", y=362, x_center=380, font_size=10)
    draw_centered_text(c, "3 AÑOS Y/O 125.000KM", y=362, x_center=540, font_size=10)

    # COSTOS (Alineados a la derecha de sus celdas, pero para simplificar los centraremos en la columna de montos)
    costos_x_center = 485
    y_start_costos = 265
    gap_y = 17 # Aproximado entre filas
    
    draw_centered_text(c, format_currency(precio), y=y_start_costos, x_center=costos_x_center, font_size=11)
    draw_centered_text(c, format_currency(certificado), y=y_start_costos - gap_y, x_center=costos_x_center, font_size=11)
    draw_centered_text(c, format_currency(placa_tramite), y=y_start_costos - (gap_y*2), x_center=costos_x_center, font_size=11)
    draw_centered_text(c, format_currency(traslado), y=y_start_costos - (gap_y*3), x_center=costos_x_center, font_size=11)
    
    # Subtotal
    draw_centered_text(c, format_currency(subtotal1), y=y_start_costos - (gap_y*4), x_center=costos_x_center, font_size=11)
    # IVA
    draw_centered_text(c, format_currency(iva), y=y_start_costos - (gap_y*5) - 1, x_center=costos_x_center, font_size=11)
    # Subtotal 2
    draw_centered_text(c, format_currency(subtotal2), y=y_start_costos - (gap_y*6) - 1, x_center=costos_x_center, font_size=11)
    # IGTF (Vacío o 0)
    
    # TOTAL
    draw_centered_text(c, format_currency(total), y=y_start_costos - (gap_y*9) + 4, x_center=costos_x_center, font_size=11)

    # FECHA
    fecha_str = datetime.now().strftime("%d/%m/%Y")
    draw_centered_text(c, fecha_str, y=95, x_center=240, font_name="Helvetica", font_size=10)

    c.save()

    packet.seek(0)
    new_pdf = PdfReader(packet)
    
    # 2. Leer la plantilla original
    try:
        existing_pdf = PdfReader(open(TEMPLATE_PATH, "rb"))
        output = PdfWriter()
        
        # 3. Fusionar
        page = existing_pdf.pages[0]
        page.merge_page(new_pdf.pages[0])
        output.add_page(page)

        # 4. Guardar
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        pdf_filename = f"Proforma_Hyundai_{timestamp}.pdf"
        pdf_path = os.path.join(OUTPUT_DIR, pdf_filename)
        
        with open(pdf_path, "wb") as outputStream:
            output.write(outputStream)
            
        return pdf_path, None
    except Exception as e:
        raise Exception(f"Error procesando la plantilla PDF: {e}")
