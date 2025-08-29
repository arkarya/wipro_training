Input = [1,2,3,4]
output = []

for i in range(len(Input)):
    product = 1
    for j in range(len(Input)):
        if i != j:
            product = product * Input[j]
    output += [product]

print(output)

