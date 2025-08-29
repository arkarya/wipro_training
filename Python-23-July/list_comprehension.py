range_nums = [x for x in range(1, 5)]
print(range_nums)

even_nums = [x for x in range(1,10) if x % 2 == 0]
print(even_nums)

names = ["Alice", "Bob", "Charlie"]
to_uppercase = [names.upper() for names in names]
print(to_uppercase)

square_nums = [x*x for x in range(1,int(input("Enter the value of n: ")))]
print(square_nums)

odd_or_even = ["even" if x % 2 ==0 else "odd" for x in range_nums]
print(odd_or_even)

matrix = [[1,2,3],[4,5,6],[7,8,9]]
flat_matrix = [num for row in matrix for num in row]
print(flat_matrix)