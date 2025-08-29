from openpyxl import load_workbook, Workbook

def create_excel_file(file, data):
    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = "Bank Data"

    for row in data:
        worksheet.append(row)

    workbook.save(file)
    print("Data saved successfully")

def read_excel_file(file):
    workbook = load_workbook(file)
    worksheet = workbook.active

    for rows in worksheet.iter_rows(values_only=True):
        print(rows)

def add_row(file, rdata):
    workbook = load_workbook(file)
    worksheet = workbook.active

    worksheet.append(rdata)
    workbook.save(file)
    print("Row data added successfully")

def delete_row(file, row_number):
    workbook = load_workbook(file)
    worksheet = workbook.active
    worksheet.delete_rows(row_number)
    workbook.save(file)
    print("Row deleted successfully")

def modify_row_data(file, row_number, column_number, data):
    workbook = load_workbook(file)
    worksheet = workbook.active
    worksheet.cell(row=row_number, column=column_number).value = data
    workbook.save(file)
    print("Row data modified successfully")


def main():
    bank_data = [
        ["Transaction ID", "Mode of payment", "Transaction Type", "Amount" ],
        ["T001", "Cash", "Deposit", 400000],
        ["T002", "Cheque", "Deposit", 500000],
        ["T003", "UPI", "Transfer", 600000],
        ["T004", "RTGS", "Withdrawal", 200000],
    ]

    #create_excel_file("Bank.xlsx", bank_data)

    #row_number = int(input("Enter row number to delete: "))
    #delete_row("Bank.xlsx", row_number)

    #row_data = ["T005", "DD", "Deposit", 200000]
    #add_row("Bank.xlsx", row_data)

    row_number = int(input("Enter row number to modify the cell: "))
    column_number = int(input("Enter column number to modify the cell: "))
    data = int(input("Enter data to modify the cell data: "))
    modify_row_data("Bank.xlsx", row_number, column_number, data)

    read_excel_file("Bank.xlsx")

if __name__ == '__main__':
    main()