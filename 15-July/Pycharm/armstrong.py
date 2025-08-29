number = int(input("Enter a number: "))
x = number
digit = 0
while x != 0:
    x = x // 10
    digit+=1
sums = 0
y = number
for i in range(1, digit + 1):
    rem = y % 10
    y = y // 10
    sums = sums + ( rem ** digit )

if number == sums:
    print(f"{number} is an armstrong number")
else:
    print(f"{number} is not an armstrong number")