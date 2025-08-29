from openpyxl import Workbook

friends_data = [
    ["Sl.No", "Name", "Country", "Phone Number"],
    [1, "Batman", "India", 34882378],
    [2, "Cat", "America", 67348233],
    [3, "Dog", "America", 34562356],
    [4, "Pill", "India", 56745564]
]

workbook = Workbook()
sheet = workbook.active
sheet.title = "Friends"


for row in friends_data:
    sheet.append(row)

workbook.save('friends.xlsx')

print("Friends data added successfully")

for row in sheet.iter_rows(values_only=True):
    print(row)
