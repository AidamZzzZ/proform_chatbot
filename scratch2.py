import openpyxl

TEMPLATE_PATH = "template/FORMATO PROFORMA MMC OFICIAL 16.01.xlsx"
wb = openpyxl.load_workbook(TEMPLATE_PATH)
ws = wb.active

cells = [
    'A20', 'D20', 'A23', 'A25', 'D25', 'A27', 'B30', 'E30', 'A30', 
    'A33', 'B33', 'E33', 'D41', 'D42', 'D43', 'D44', 'D45', 'D46', 
    'D47', 'D50', 'B55'
]

for c in cells:
    try:
        ws[c] = 'test'
        print(f"{c} ok")
    except Exception as e:
        print(f"Error on {c}: {e}")
