import openpyxl
wb = openpyxl.load_workbook("template/FORMATO PROFORMA MMC OFICIAL 16.01.xlsx", data_only=True)
ws = wb.active
for row in ws.iter_rows(min_row=17, max_row=50, min_col=1, max_col=8):
    for cell in row:
        if cell.value is not None:
            print(f"{cell.coordinate}: {repr(cell.value)}")
