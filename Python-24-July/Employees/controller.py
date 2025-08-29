from service import Service
import re

def main():
    service = Service()
    filename = input("Enter excel filename: ")
    try:
        valid_file = re.search(r"\.xlsx", filename)
        if valid_file:
            pass
        else:
            raise Exception("Filename is invalid as it does not contain .xlsx extension")
    except FileNotFoundError:
        print("Invalid filename")
        return

    data = service.read_data(filename)
    cleaned_data = service.cleaned_data(data)
    data_added = service.add_data(cleaned_data)
    if data_added:
        print("Data has been added to database")
    else:
        print("There is an error")

if __name__ == "__main__":
    main()