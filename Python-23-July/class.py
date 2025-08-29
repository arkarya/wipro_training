"""num_list = [1,2,3,4,5]

data = []

for i in num_list:
    data.append(i*i)

print(data)
"""
def simple():
    print("Happy")
    return print("Hi")

if __name__ == '__main__':
    simple()

    columns = ("Name", "Category", "Quantity", "Price")
    print(type(columns))
    for index, column in enumerate(columns):
        print(index + 1, column)