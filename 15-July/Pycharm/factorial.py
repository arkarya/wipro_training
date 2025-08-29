num = int(input("Enter the number : "))
factorial = 1
if num == 0:
    print(factorial)
else:
    for i in range(1, num + 1):
        factorial = factorial * i
    print(factorial)