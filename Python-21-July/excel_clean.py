from openpyxl import load_workbook, Workbook

student_workbook = load_workbook('students.xlsx')
student_worksheet = student_workbook.active
student_worksheet.title = "End Sem"

rows = list(student_worksheet.iter_rows(values_only=True))
header = rows[0]
rows_data = rows[1:]
cleaned_student_result = [header]

for row in rows_data:
    hall_ticket, name, python, dbms, linux, total, average = row

    hall_ticket = str(hall_ticket)
    if hall_ticket is None or hall_ticket == "" or len(hall_ticket) < 5:
        continue

    python = int(str(python))
    dbms = int(str(dbms))
    linux = int(str(linux))
    if python < 0 or python > 100 or dbms < 0 or dbms > 100 or linux < 0 or linux > 100:
        continue

    if name is None or name == "":
        name = "Student"

    if total != python + dbms + linux:
        total = python + dbms + linux

    if average != total / 3:
        average = total / 3

    cleaned_student_result.append([hall_ticket, name, python, dbms, linux, total, average])

cleaned_workbook = Workbook()
cleaned_sheet = cleaned_workbook.active
cleaned_sheet.title = "End Sem"

for row in cleaned_student_result:
    cleaned_sheet.append(row)

cleaned_workbook.save('Students_result_final.xlsx')
print("ETL on students successfully done.")