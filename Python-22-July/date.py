import re

def validate_date(date):
    month = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
    pattern = r"\d{2}-\w{3}-\d{4}"
    split_date = re.split(r"-", date)
    if re.match(pattern, date) and 1 <= int(split_date[0]) <= 31 and split_date[1].lower() in month:
        return True
    else:
        return False


if __name__ == "__main__":
    date = input("Enter the date in DD-MMM-YYYY format: ")
    if validate_date(date):
        print("Date is valid")
    else:
        print("Date is not valid")