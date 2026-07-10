import os
import subprocess
import openpyxl
from datetime import datetime

TEMPLATE_PATH = "templates/proforma/FORMATO PROFORMA MMC OFICIAL 16.01.xlsx"
OUTPUT_DIR = "templates/generadas"

def generar_proforma_pdf(user_data):
    """
    Rellena la plantilla XLSX con los datos del usuario, calcula los totales,
    lo guarda temporalmente y lo convierte a PDF usando LibreOffice.
    Devuelve la ruta del archivo PDF generado.
    """
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    # Cargar el libro de Excel
    wb = openpyxl.load_workbook(TEMPLATE_PATH)
    ws = wb.active

    # Extraer valores numéricos de forma segura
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
    total = subtotal2  # Si hay IGTF se suma aquí, asumimos 0 por ahora

    # Inyección de datos
    # Datos del Comprador
    ws['A20'] = user_data.get('nombre', '')
    ws['D20'] = user_data.get('ci_rif', '')
    ws['A23'] = user_data.get('domicilio', '')
    ws['A24'] = f"Correo:   {user_data.get('correo', '')}"
    ws['D24'] = f"Teléfono:   {user_data.get('telefono', '')}"

    # Datos del Vehículo
    ws['A27'] = user_data.get('stock', '')
    ws['B30'] = user_data.get('modelo', '')
    ws['E30'] = user_data.get('color', '')
    ws['A30'] = user_data.get('ano', '')
    ws['A33'] = user_data.get('serial_motor', '')
    ws['B33'] = user_data.get('serial_carroceria', '')
    ws['E33'] = user_data.get('placa', '')

    # Costos
    ws['D41'] = precio
    ws['D42'] = certificado
    ws['D43'] = placa_tramite
    ws['D44'] = traslado
    ws['D45'] = subtotal1
    ws['D46'] = iva
    ws['D47'] = subtotal2
    ws['D50'] = total
    
    # Fecha actual
    ws['B54'] = datetime.now().strftime("%d/%m/%Y")

    # Configurar el área de impresión para evitar cientos de páginas vacías
    ws.print_area = 'A1:H60'

    # Guardar el Excel temporal
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    xlsx_filename = f"proforma_{timestamp}.xlsx"
    xlsx_path = os.path.join(OUTPUT_DIR, xlsx_filename)
    wb.save(xlsx_path)

    # Convertir a PDF usando libreoffice
    # Comando: libreoffice --headless --convert-to pdf {archivo} --outdir {directorio}
    subprocess.run([
        'libreoffice', '--headless', '--convert-to', 'pdf',
        xlsx_path, '--outdir', OUTPUT_DIR
    ], check=True)

    # La ruta del PDF será la misma que el XLSX pero con extensión .pdf
    pdf_filename = xlsx_filename.replace('.xlsx', '.pdf')
    pdf_path = os.path.join(OUTPUT_DIR, pdf_filename)

    return pdf_path, xlsx_path
