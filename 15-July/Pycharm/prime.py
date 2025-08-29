num = int(input("Enter the number: "))
factor = 0
for i in range(1, num + 1):
    if num % i == 0:
        factor+=1
    if factor > 2:
        print("Not a prime number")
        exit()
print("Number is prime")