from openpyxl import load_workbook, Workbook

def read_excel(filename):
    workbook = load_workbook(filename)
    worksheet = workbook.active

    return list(worksheet.iter_rows(values_only=True))

def write_excel(filename):
    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = 'End Sem'

    workbook.save(filename)
    print("The file has been written successfully")


def check_hall_ticket(hall_ticket):
    return bool( hall_ticket is None or hall_ticket == "" or len(str(hall_ticket)) > 5)

def check_marks(m1, m2, m3):
    return bool( 0 <= m1 <= 100 and 0 <= m2 <= 100 and 0 <= m3 <= 100)

def check_name(name):
    if name is None or name == "":
        return "Student"
    return name

def check_total(m1, m2, m3, total):
    if total == m1 + m2 + m3:
        return total
    else:
        return m1 + m2 + m3

def check_average(total, average):
    if average == total / 3:
        return average
    return total / 3

def main():

    read_filename = input("Enter the file name to read: ")
    rows = read_excel(read_filename)
    header = rows[0]
    rows_data = rows[1:]
    cleaned_student_result = [header]

    for row in rows_data:
        hall_ticket, name, python, dbms, linux, total, average = row

        if check_hall_ticket(hall_ticket) or not(check_marks(python, dbms, linux)):
            continue

        name = check_name(name)
        total = check_total( python, dbms, linux, total)
        average = check_average(total, average)

        cleaned_student_result.append([hall_ticket, name, python, dbms, linux, total, average])

    write_filename = input("Enter the file name to save the result: ")
    write_excel(write_filename)
    read_excel(write_filename)

if __name__ == "__main__":
    main()