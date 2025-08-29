a = [1,2,3]
b = [4,5,6]
c = []

for i in range(len(a)):
    c += [a[i]]
    c += [b[i]]
print(c)