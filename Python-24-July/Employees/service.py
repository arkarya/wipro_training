from dao import DAO
from openpyxl import load_workbook

class Service:
    def __init__(self):
        self.dao = DAO()

    def read_data(self, file):
        wb = load_workbook(file)
        ws = wb.active
        data = list(ws.iter_rows(values_only=True))
        return data

    def cleaned_data(self, data):
        data_rows = data[1:]
        cleaned_data = []
        for row in data_rows:
            eid, name, dept, salary = row
            if eid is None or name is None or dept is None:
                continue
            try:
                salary = float(salary)
            except (ValueError, TypeError):
                continue
            cleaned_data.append([eid, name, dept, salary])
        return cleaned_data

    def add_data(self,data):
        data_added = self.dao.add_employee(data)
        return data_added
