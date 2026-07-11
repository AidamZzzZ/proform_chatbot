import os
import smtplib
from email.message import EmailMessage
import traceback

def enviar_proforma_correo(destinatario, pdf_path, nombre_cliente):
    """
    Envía la proforma generada por correo electrónico al cliente usando SMTP.
    """
    if not destinatario or '@' not in destinatario:
        raise ValueError(f"Dirección de correo inválida: {destinatario}")

    smtp_server = os.environ.get("SMTP_SERVER", "smtp.gmail.com")
    smtp_port = int(os.environ.get("SMTP_PORT", 587))
    smtp_user = os.environ.get("SMTP_USER")
    smtp_password = os.environ.get("SMTP_PASSWORD")

    if not smtp_user or not smtp_password:
        raise ValueError("Las credenciales SMTP (SMTP_USER y SMTP_PASSWORD) no están configuradas en el archivo .env")

    # Crear el mensaje
    msg = EmailMessage()
    msg['Subject'] = 'Proforma de Vehículo Hyundai - Auto Branmar'
    msg['From'] = smtp_user
    msg['To'] = destinatario

    # Cuerpo del mensaje
    cuerpo = (
        f"Estimado(a) {nombre_cliente},\n\n"
        f"Adjunto a este correo encontrará la proforma oficial de su vehículo Hyundai solicitada en Auto Branmar.\n\n"
        f"Quedamos a su entera disposición para cualquier duda o consulta.\n\n"
        f"Atentamente,\n"
        f"El equipo de ventas de Auto Branmar C.A."
    )
    msg.set_content(cuerpo)

    # Adjuntar el PDF
    try:
        with open(pdf_path, 'rb') as f:
            pdf_data = f.read()
            pdf_name = os.path.basename(pdf_path)
            
        msg.add_attachment(
            pdf_data, 
            maintype='application', 
            subtype='pdf', 
            filename=pdf_name
        )
    except Exception as e:
        raise ValueError(f"No se pudo adjuntar el archivo PDF: {e}")

    # Enviar el correo
    try:
        # Usamos STARTTLS por defecto para puerto 587
        with smtplib.SMTP(smtp_server, smtp_port) as server:
            server.ehlo()
            server.starttls()
            server.login(smtp_user, smtp_password)
            server.send_message(msg)
            
        return True
    except Exception as e:
        traceback.print_exc()
        raise ValueError(f"Error al enviar el correo a través de SMTP: {e}")
