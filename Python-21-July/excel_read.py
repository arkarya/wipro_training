from openpyxl import load_workbook

workbook = load_workbook("students.xlsx")
sheet = workbook.active

first_row = True
for row in sheet.iter_rows(values_only=True):
    if first_row:
        first_row = False
    print(row)