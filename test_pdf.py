from services.pdf_service import generar_proforma_pdf

dummy_data = {
    'nombre': 'LILIAN YARUSKA CASTILLO',
    'ci_rif': 'V-15.913.872',
    'domicilio': 'AV. VICTOR BAPTISTA SECTOR EL PASO EDIF 2 PISO 3',
    'correo': 'lilyanbless@gmail.com',
    'telefono': '0412-2116508',
    'stock': '8252',
    'ano': '2026',
    'modelo': 'GRAND I10 SEDAN A/T',
    'color': 'GRIS',
    'serial_motor': 'G4LASM621986',
    'serial_carroceria': 'MALB341C1TM431926',
    'placa': 'AP192HB',
    'precio_vehiculo': '22199.75',
    'certificado': '404.77',
    'costo_placa': '1.06',
    'traslado': '374.00'
}

pdf_path, _ = generar_proforma_pdf(dummy_data)
print(f"Generated test pdf at: {pdf_path}")
